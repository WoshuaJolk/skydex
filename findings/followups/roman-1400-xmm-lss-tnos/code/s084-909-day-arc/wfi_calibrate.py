"""Empirical aperture corrections using stars in the same WFI detector rows.

Access the same ASDF flux rows and the individual STScI L2 source catalog.
Save only calibration-star candidates, including those that fail the fixed cut.
"""

import wfi_source as w
from wfi_source import *
from wfi_transform import mapper
import fcntl, os
from pathlib import Path

parent = out
import io
from scipy.spatial import cKDTree
from astropy.io import fits
from astropy.io.votable import parse_single_table

stars = parent / "stars"


def strip(file, desc, y, h):
    lo, hi, dt, nx, ny = desc
    lim, sizes, slack, used, total, md = probe(file, lo, hi, "data")
    assert total == nx * ny * dt.itemsize
    row = nx * dt.itemsize
    j = (y - h) * row // lim[0]
    k = min(len(lim), ((y + h + 1) * row + lim[0] - 1) // lim[0])
    assert k - j >= 1
    maxstart = int(sizes[:j].sum())
    minstart = max(0, maxstart - slack)
    maxstop = min(used, int(sizes[:k].sum()))
    assert maxstart - minstart < min(lim[:-1]) * 0.4 and maxstop - minstart < 21e6
    b, _ = fetch(file, lo + 54 + minstart, lo + 54 + maxstop)
    pattern = struct.pack("<I", lim[j])
    solutions = []
    for m in re.finditer(re.escape(pattern), b[: maxstart - minstart + 8]):
        i = m.start() - 4
        if i < 0 or i > maxstart - minstart:
            continue
        if j == 0 and i != 0:
            continue
        try:
            c, stop = chunks(b, lim[j:k], start=i)
            if k == len(lim) and minstart + stop != used:
                continue
            if stop - minstop(sizes, slack, minstart, k) < -1:
                continue
            solutions.append(c)
        except (AssertionError, struct.error):
            continue
    assert len(solutions) == 1, (
        file,
        "data",
        len(solutions),
        minstart,
        maxstart,
        maxstop,
    )
    raw = solutions[0]
    start = (j * lim[0] + row - 1) // row
    end = (j * lim[0] + len(raw)) // row
    a = np.frombuffer(
        raw, dt, count=(end - start) * nx, offset=start * row - j * lim[0]
    ).reshape(end - start, nx)
    return a, start


def source_catalog(key):
    file = key + "_cat.parquet"
    resp = requests.get(mast, params={"product_name": file}, timeout=65)
    resp.raise_for_status()
    assert len(resp.content) < 3.0e7
    columns = "label x_psf y_psf ra_psf dec_psf psf_flux psf_flux_err det_significance is_extended nn_distance psf_flags psf_gof warning_flags image_flags image_flags2 sharpness".split()
    return (
        pd.read_parquet(io.BytesIO(resp.content)),
        hashlib.sha256(resp.content).hexdigest(),
    )


def prepare(r):
    key = r.exposure
    file = key + "_cal.asdf"
    folder = stars
    folder.mkdir(exist_ok=True)
    fin = folder / (key + "-cal.csv")
    if fin.exists():
        return
    z = np.load(parent / (r.id + "-" + r.exposure + ".npz"))
    x, y, h = int(z["x"]), int(z["y"]), int(z["h"])
    info, header = metadata(file)
    cache = folder / (key + "-sources.csv")
    if cache.exists():
        q = pd.read_csv(cache)
        digest = (folder / (key + "-catalog.txt")).read_text()
    else:
        cat, digest = source_catalog(key)
        if r.visit == 73:
            for suffix in ["", "_centroid", "_centroid_win", "_psf"]:
                dr = (cat["ra" + suffix] - r.ra_deg) * np.cos(np.deg2rad(r.dec_deg))
                sep = 3600.0 * np.hypot(dr, cat["dec" + suffix] - r.dec_deg)
                print(key, suffix, "nearest (arcsec)", sep.min(), flush=True)
        good = (
            np.isfinite(cat.x_psf)
            & np.isfinite(cat.y_psf)
            & (cat.psf_flux > 5.0 * cat.psf_flux_err)
            & (cat.psf_flux_err > 0.0)
        )
        q = cat.loc[good & (np.abs(cat.y_psf - y) < 400.0)].copy()
        q.to_csv(cache, index=False)
        (folder / (key + "-catalog.txt")).write_text(digest)
    assert digest == r.catalog_sha256, key
    w.receipts = []
    full, start = strip(file, info["data"], y, h)
    cropped = full[y - h - start : y + h - start + 1, x - h : x + h + 1]
    assert np.array_equal(cropped, z["data"], equal_nan=True)
    inside = (
        (q.x_psf >= 9)
        & (q.x_psf < full.shape[1] - 9)
        & (q.y_psf >= start + 9)
        & (q.y_psf < start + full.shape[0] - 9)
    )
    q = q[inside].copy().reset_index(drop=True)
    q["sep_px"] = np.hypot(q.x_psf - x, q.y_psf - y)
    q["exposure"] = key
    q["detector"] = key.split("_")[2]
    q["band"] = key.split("_")[-1].upper()
    q["flux_sn"] = q.psf_flux / q.psf_flux_err
    coords = q[["x_psf", "y_psf"]].to_numpy(float)
    fn = mapper(parent / (file + ".MAST"))

    def sky(p):
        return np.stack(fn(p[..., 0], p[..., 1]), axis=-1)

    delta = sky(coords[:, None, :] + np.eye(2)) - sky(coords[:, None, :] - np.eye(2))
    delta[:, :, 0] *= np.cos(np.deg2rad(q.dec_psf.to_numpy()))[:, None]
    q["area_sr"] = abs(np.linalg.det(delta * (0.5 * np.pi / 180.0)))
    conv = float(z["photmjsr"]) * q.area_sr.values * 1e15
    yy, xx = np.mgrid[-8:9, -8:9].reshape(2, -1)
    near = np.rint(coords).astype(int)
    X = near[:, 0, None] + xx
    Y = near[:, 1, None] + yy
    data = full[Y - start, X].astype(float)
    rr = np.hypot(X - coords[:, 0, None], Y - coords[:, 1, None])
    ann = np.isfinite(data) & (rr >= 5.0) & (rr < 8.0)
    b = np.nanmedian(np.where(ann, data, np.nan), axis=1)
    q["sky"] = b
    q["finite"] = np.isfinite(data).all(1)
    for rad in [1.6, 2.4, 3.5]:
        tag = str(round(rad * 10))
        ap = np.clip(rad + 0.50 - rr, 0.0, 1.0)
        flux = ((data - b[:, None]) * ap).sum(1) * conv
        q["nJy" + tag] = flux
        q["C" + tag] = q.psf_flux / flux
    q["clean"] = (
        q.finite
        & (q.sep_px > 25.0)
        & ~q.is_extended
        & (q.flux_sn >= 20.0)
        & (q.psf_flags == 0)
        & (q.nn_distance >= 0.88)
        & ((q.image_flags.astype(np.uint64) & 1) == 0)
    )
    e = q[q.clean]
    print(
        gettag(),
        key,
        len(q),
        len(e),
        np.round(e[["C16", "C24", "C35"]].median().values, 3),
        flush=True,
    )
    (folder / (key + "-receipt.json")).write_text(
        json.dumps(
            dict(product=key + "_cat.parquet", sha256=digest, strip=w.receipts),
            indent=2,
        )
    )
    q.to_csv(fin, index=False)


folder = stars


def read():
    d = pd.concat(
        [pd.read_csv(f) for f in sorted(folder.glob("*-cal.csv"))], ignore_index=True
    )
    g = pd.read_csv(source / "starcheck.csv")
    g = g[np.isfinite(g.pmra) & np.isfinite(g.pmdec)]
    x = (
        g.ra.values + g.pmra.values / 3.6e6 * 11.0 / np.cos(np.deg2rad(g.dec.values))
    ) * np.cos(np.deg2rad(6.0))
    y = g.dec.values + g.pmdec.values / 3.6e6 * 11.0
    kd = cKDTree(np.c_[x, y])
    dd, ii = kd.query(
        np.c_[d.ra_psf.values * np.cos(np.deg2rad(6.0)), d.dec_psf.values]
    )
    d["gaia_sep"] = dd * 3600
    d["gaia"] = d.gaia_sep < 0.12
    d["clean"] = (
        d.finite
        & (d.sep_px > 25.0)
        & ~d.is_extended
        & (d.flux_sn >= 20.0)
        & (d.psf_flags == 0)
        & (d.nn_distance >= 0.88)
        & ((d.image_flags.astype(np.uint64) & 1) == 0)
    )
    return d


root = out


def mad(a):
    a = np.asarray(a)
    return 1.482602218 * np.nanmedian(abs(a - np.nanmedian(a)))


def calibration():
    x = read()
    keep = x[x.clean].copy()
    keep["use"] = keep.psf_gof < 2.0
    keys = "exposure detector band label sep_px nn_distance psf_gof flux_sn psf_flags psf_flux C16 C24 C35 gaia_sep gaia use".split()
    keep[keys].to_csv(root / "S084-zeropoints.csv", index=False)
    rows = []
    for b, u in keep.groupby("band"):
        ps = u[u.use]
        q = ps.C24.median()
        qdet = ps.groupby("detector").C24.median()
        m = ps.groupby("exposure").C24.median()
        qloose = u[u.psf_gof < 4].C24.median()
        qgaia = u[u.gaia].C24.median()
        err = np.max([0.02 * q, abs(qloose - q), abs(qgaia - q), mad(m), mad(qdet)])
        rows.append(
            dict(
                band=b,
                n=len(ps),
                detectors=len(qdet),
                cal_16=ps.C16.median(),
                cal_24=q,
                cal_35=ps.C35.median(),
                aperture_sd=err,
                robust_scatter=mad(ps.C24),
                exp_scatter=mad(m),
                det_scatter=mad(qdet),
                cal_24_relaxed=qloose,
                cal_24_gaia=qgaia,
                gaia_n=int(u.gaia.sum()),
            )
        )
    z = pd.DataFrame(rows)
    z.to_csv(root / "S084-corrections.csv", index=False)
    return z


def solar():
    info = pd.read_csv(source / "solar.csv")
    archive = root
    refs = {}
    (root / "filter").mkdir(exist_ok=True)
    (root / "ref").mkdir(exist_ok=True)

    def fetch_file(url, path, expected):
        if not path.exists():
            req = requests.get(url, timeout=65)
            req.raise_for_status()
            assert hashlib.sha256(req.content).hexdigest() == expected
            path.write_bytes(req.content)
            time.sleep(1.0)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected

    for tag, key in [("solar", "reference"), ("e490-spectrum", "model")]:
        r = info.iloc[0]
        refs[tag] = dict(url=r[key + "_url"], sha256=r[key + "_sha"])
        fetch_file(r[key + "_url"], root / "ref" / tag, r[key + "_sha"])
    for r in info.itertuples(index=False):
        path = root / "filter" / (r.band + ".xml")
        fetch_file(r.curve, path, r.curve_sha)
        path.with_name(path.name + ".json").write_text(
            json.dumps(dict(url=r.curve, sha256=r.curve_sha))
        )
    bands = ["F087", "F106", "F129", "F146", "F213"]
    rows = []
    for b in bands:
        path = root / "filter" / (b + ".xml")
        receipt = json.loads(path.with_name(path.name + ".json").read_bytes())
        assert receipt["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
        v = parse_single_table(path).to_table()
        assert str(v["Wavelength"].unit) == "Angstrom"
        lam = np.asarray(v["Wavelength"], float)
        response = np.asarray(v["Transmission"], float)
        assert np.all(np.diff(lam) > 0.0)
        piv = np.sqrt(
            np.trapezoid(lam * response, lam) / np.trapezoid(response / lam, lam)
        )
        info = dict(
            band=b,
            pivot_um=piv * 1.0e-4,
            curve=receipt["url"],
            curve_sha=receipt["sha256"],
        )
        for tag, r in refs.items():
            file = archive / "ref" / tag
            assert hashlib.sha256(file.read_bytes()).hexdigest() == r["sha256"]
            with fits.open(file) as hd:
                y = hd[1].data
                a = y["WAVELENGTH"].astype(float)
                f = y["FLUX"].astype(float)
                assert a.min() <= lam.min() and a.max() >= lam.max()
                u = np.unique(np.r_[a[(a >= lam.min()) & (a <= lam.max())], lam])
                z = np.interp(u, a, f)
                t = np.interp(u, lam, response)
                # photon counting, c in Angstrom / second, cgs Fnu to Jy
                mean = (
                    np.trapezoid(z * t * u, u)
                    / np.trapezoid(t / u, u)
                    * 1.0e23
                    / 2.99792458e18
                )
                name = {"solar": "reference", "e490-spectrum": "model"}[tag]
                info[name + "_jy"] = mean
                info[name + "_sha"] = r["sha256"]
                info[name + "_url"] = r["url"]
        rows.append(info)
    v = pd.DataFrame(rows)
    v.to_csv(root / "solar.csv", index=False)
    return v


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("wfi_calibrate.py CACHE")
    d = manifest()
    for r in d[d.on].itertuples(index=False):
        verify(r)
        prepare(r)
    a = calibration()
    b = pd.read_csv(source / "S084-corrections.csv")
    np.testing.assert_allclose(a.cal_24, b.cal_24, rtol=2.0e-6)
    solar()
