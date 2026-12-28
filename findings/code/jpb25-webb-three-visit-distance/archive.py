"""Optional independent input check from public MAST products. See README."""

import argparse, hashlib, io
import numpy as np, pandas as pd
from pathlib import Path
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, maximum_filter
from photometry import BASE, exposures, extract
from selection import Triangles


def norm(x):
    return np.linalg.norm(x, axis=-1)


def download(directory, which):
    import requests

    products = pd.read_csv(BASE / "products.csv")
    for item in products.itertuples():
        if item.filename not in which:
            continue
        path = directory / item.filename
        if not path.exists():
            tmp = path.with_suffix(".partial")
            print("Fetching", item.filename, flush=True)
            with requests.get(
                item.url,
                stream=True,
                timeout=300,
                headers={"Range": f"bytes=0-{item.n-1}"},
            ) as r:
                r.raise_for_status()
                total = 0
                with tmp.open("wb") as out:
                    for b in r.iter_content(262144):
                        b = b[: item.n - total]
                        out.write(b)
                        total += len(b)
                        if total >= item.n:
                            break
            if hashlib.sha256(tmp.read_bytes()).hexdigest() != item.sha:
                raise ValueError(
                    f"Archive version mismatch for {item.filename}. See README."
                )
            tmp.rename(path)
        with path.open("rb") as f:
            assert hashlib.sha256(f.read(item.n)).hexdigest() == item.sha, item.filename


def source(folder, r, cut=2.95):
    path = folder / (r.obs_id + "_cal.fits")
    with fits.open(path) as h:
        im = h[1].data.astype("f4")
        w = WCS(h[1].header)
        pix = float(h[1].header["PIXAR_SR"])
        t = h[0].header["EXPMID"]
    ok = np.isfinite(im)
    im[abs(im) > 400.0] = np.nan
    for j in range(0, 2048, 512):
        a = im[:, j : j + 512]
        a -= np.nan_to_num(np.nanmedian(a, 1))[:, None]
    im -= np.nan_to_num(np.nanmedian(im, 0))[None, :]
    im[~np.isfinite(im)] = 0.0
    sig = 0.89
    smooth = gaussian_filter(im, sig) - gaussian_filter(im, 4.0)
    coeff = (2 * np.pi * (0.83**2 + sig**2)) / (
        1.0 - (0.83**2 + sig**2) / (0.83**2 + 4**2)
    )
    amp = smooth * float(pix * 1.0e15 * coeff)
    s = np.percentile(amp[::3, ::5][ok[::3, ::5]], [15.865, 50, 84.135])
    err = 0.5 * (s[2] - s[0])
    sn = (amp - s[1]) / err
    y, x = np.nonzero(
        (sn >= cut)
        & (sn == maximum_filter(sn, size=5))
        & (gaussian_filter(ok.astype("f4"), sig) > 0.7)
    )
    a = (x >= 6) & (y >= 6) & (x < 2042) & (y < 2042)
    x = x[a]
    y = y[a]
    sy, sx = np.mgrid[-3:4, -3:4].reshape(2, -1)
    sel = np.hypot(sx, sy) < 2.8
    stamp = sn[y[:, None] + sy, x[:, None] + sx]
    s0 = np.median(stamp[:, ~sel], axis=1)
    damp = np.maximum(0.0, stamp - s0[:, None]) * sel
    ox = damp @ sx / np.maximum(1.0, damp.sum(1))
    oy = damp @ sy / np.maximum(1.0, damp.sum(1))
    px = x + ox
    py = y + oy
    ra, de = w.all_pix2world(px, py, 0)
    width = np.sqrt(damp @ (sx * sx + sy * sy) / np.maximum(1.0, damp.sum(1)))
    table = pd.DataFrame(
        dict(
            obs=r.obs_id,
            x=px,
            y=py,
            X=(ra - 209.35) * 3540.0,
            Y=(de + 10.9) * 3600.0,
            ra=ra,
            de=de,
            snr=sn[y, x],
            nJy=amp[y, x],
            err=err,
            width=width,
            bg=s0,
            mid=t,
        )
    )
    return table, sn, im


def cat(tag, ref=[209.33, -10.93]):
    d = catalogs[tag]
    d = d[(d.snr > 9) & (d.snr < 1900) & d.width.between(0.8, 2.2)].copy()
    d["e"] = (d.ra - ref[0]) * np.cos(np.deg2rad(ref[1])) * 3600.0
    d["n"] = (d.de - ref[1]) * 3600.0
    return d


def offset(a, b, origin, theta=0.28):
    # catalog b minus a. Locally estimate an affine transform where possible.
    x = a[["e", "n"]].values
    y = b[["e", "n"]].values
    r, j = cKDTree(y).query(x, distance_upper_bound=theta)
    ok = np.isfinite(r)
    ok &= abs(np.log(a.nJy.values / b.nJy.values[j.clip(max=len(b) - 1)])) < 0.65
    x = x[ok]
    y = y[j[ok]]
    tran = y - x
    loc = norm(x - origin)
    aff = np.column_stack([np.ones(len(x)), (x - origin) / 35])
    med = np.median(tran, axis=0)
    good = norm(tran - med) < 0.043
    assert sum(good) > 8, (len(x), sum(good))
    for _ in range(5):
        coef = np.linalg.lstsq(aff[good], tran[good], rcond=None)[0]
        res = norm(tran - aff @ coef)
        good = res < np.clip(3.0 * np.median(res[good]), 0.013, 0.03)
    sn = int(good.sum())
    err = np.sqrt(np.mean(res[good] ** 2) * 0.5)
    shift = np.median(tran[good], axis=0)
    near = np.argsort(loc + 1.0e5 * (~good))[: min(27, sn)]
    return dict(
        count=sn,
        ss=err,
        med_e=shift[0],
        med_n=shift[1],
        east=coef[0, 0],
        north=coef[0, 1],
        local_e=np.median(tran[near, 0]),
        local_n=np.median(tran[near, 1]),
        unc=err * np.sqrt(np.linalg.inv(aff[good].T @ aff[good])[0, 0]),
        close=np.min(loc[good]),
    )


def int_shift(z):
    y, x = np.mgrid[-7:8, -7:8]
    stack = np.concatenate([z["cals"][None], z["raws"]], axis=0).astype(float)
    center = (
        stack
        - np.nanmedian(stack[:, :, x * x + y * y >= 25], axis=-1)[:, :, None, None]
    )
    wgt = np.maximum(0, center) * np.exp(-0.5 * (x * x + y * y) / 2.0**2)
    uu = (wgt[..., None] * np.stack([x, y], -1)).sum((2, 3)) / wgt.sum((2, 3))[
        ..., None
    ]
    delta = uu[1:] - uu[:1]
    off = np.nanmedian(delta, axis=1) * 1.26
    return off - np.mean(off, axis=0)


catalogs = {}


def series(p, t, d):
    tags = sorted(
        k
        for k in catalogs
        if int(k[9]) == p and int(k[10:13]) == t and k.endswith("nrc" + d)
    )
    assert len(tags) == 2, tags
    return [catalogs[k].copy() for k in tags]


vis = [(2, 11, ["b1", "b2", "b3"]), (3, 6, ["b2", "b4"]), (3, 11, ["b1", "b3"])]


def calibrate(A, B, cut=0.36):
    x = A[A.snr > 12][["X", "Y"]].values
    y = B[B.snr > 12][["X", "Y"]].values
    r, i = cKDTree(y).query(x, distance_upper_bound=cut)
    ok = np.isfinite(r)
    if sum(ok) < 10:
        return np.zeros(2), 0, np.nan
    off = y[i[ok]] - x[ok]
    m = np.median(off, 0)
    for _ in range(4):
        d = norm(off - m)
        k = d < max(0.018, 2.3 * np.median(d))
        m = np.median(off[k], axis=0)
    return m, k.sum(), np.median(d[k])


def pair(a, b, p, t, d):
    L = a[["X", "Y"]].values
    R = b[["X", "Y"]].values
    dt = (b.mid.iloc[0] - a.mid.iloc[0]) * 24
    ia, ib = np.array(
        cKDTree(L)
        .sparse_distance_matrix(cKDTree(R), 0.85 * dt + 0.025, output_type="coo_matrix")
        .nonzero()
    )
    pos = (L[ia] + R[ib]) * 0.5
    dv = (R[ib] - L[ia]) / dt
    flux = (a.nJy.values[ia] + b.nJy.values[ib]) / 2.0
    score = (a.snr.values[ia] + b.snr.values[ib]) / np.sqrt(2)
    q = pd.DataFrame(
        dict(
            X=pos[:, 0],
            Y=pos[:, 1],
            ve=dv[:, 0],
            vn=dv[:, 1],
            speed=norm(dv),
            flux=flux,
            score=score,
            wa=a.width.values[ia],
            wb=b.width.values[ib],
            dflux=a.nJy.values[ia] - b.nJy.values[ib],
            ia=ia,
            ib=ib,
            phase=p,
            tile=t,
            det=d,
            mid=0.5 * (a.mid.iloc[0] + b.mid.iloc[0]),
        )
    )
    return q[
        (q.score > 5.25)
        & (q.flux < 63)
        & (abs(q.dflux) < 12)
        & (q.wa > 0.5)
        & (q.wb > 0.5)
    ]


def draw():
    groups = []
    used = []
    info = []
    for p, t, ds in vis:
        past = []
        pairs = []
        for det in ds:
            a, b = series(p, t, det)
            m, n, s = calibrate(a, b)
            b[["X", "Y"]] -= m
            pairs.append(pair(a, b, p, t, det))
            past.append(a)
            info.append((p, t, det, *m, n, s))
        groups.append(pd.concat(pairs, ignore_index=True))
        used.append(pd.concat(past, ignore_index=True))
    for j in [1, 2]:
        m, n, s = calibrate(used[0], used[j])
        print("registration", j, np.round(m, 5), n, round(s, 5))
        groups[j][["X", "Y"]] -= m
        used[j][["X", "Y"]] -= m
    for i, q in enumerate(groups):
        loc = q[["X", "Y"]].values
        k = []
        for j in range(3):
            if j == i:
                continue
            sta = groups[j].copy()
            z = sta[["X", "Y"]].values
            k.append(cKDTree(z).query(loc)[0])
        q["same"] = np.stack(k).min(0)
        print(i, len(q), sum(q.same > 0.055), q.mid.min())

    return groups


def catalogs_from_archive(folder, products):
    from types import SimpleNamespace

    for name in products.filename:
        if not name.endswith("_cal.fits"):
            continue
        tag = name[: -len("_cal.fits")]
        r = SimpleNamespace(obs_id=tag)
        table, *_ = source(folder, r)
        catalogs[tag] = pd.read_csv(
            io.StringIO(table.to_csv(index=False, float_format="%.10g"))
        )
    b = Triangles(draw())
    result = b.solve()
    print("Reconstructed selection", result)
    assert len(result) == 1 and abs(result[0]["rho"] - 44.725) < 0.002
    origin = cat(next(iter(exposures)))
    for tag, d in exposures.items():
        pos = (
            np.array([(d["ra"] - 209.33) * np.cos(np.deg2rad(-10.93)), d["de"] + 10.93])
            * 3600.0
        )
        fit = offset(origin, cat(tag), pos)
        row = pd.read_csv(BASE / "offsets.csv").set_index("tag").loc[tag]
        for k, v in fit.items():
            assert abs(row[k] - v) < 0.00001, (k, row[k], v)
    print("Registration verified")


def reductions(folder):
    offsets = pd.read_csv(BASE / "offsets.csv").set_index("tag")
    for idx, (tag, d) in enumerate(exposures.items()):
        with fits.open(folder / (tag + "_cal.fits")) as h:
            w = WCS(WCS(h[1].header).to_header(relax=True))
            for key in ["PHOTMJSR", "PIXAR_SR"]:
                assert h[1].header.get(key, h[0].header.get(key)) == d[key]
            sc = h[1].data.astype("f4")
        with fits.open(folder / (tag + "_rateints.fits"), memmap=False) as h:
            ti = h["INT_TIMES"].data["int_mid_MJD_UTC"]
            assert np.max(abs(ti - [k["mid"] for k in d["ints"]])) < 1e-9
            assert (
                np.max(
                    abs(
                        Time(ti, format="mjd", scale="utc").tdb.mjd
                        - [k["t"] for k in d["ints"]]
                    )
                )
                < 1e-8
            )
            sl = np.s_[:, d["v0"] : d["v0"] + d["ny"], d["u0"] : d["u0"] + d["nx"]]
            z = {k: np.array(h[k].data[sl]) for k in ["SCI", "ERR", "DQ"]}
            ux, uy = np.meshgrid(np.arange(-7, 8), np.arange(-7, 8))
            xy = np.array(d["fiducial_xy"])
            xx = np.rint(xy[:, 0]).astype(int)[:, None, None] + ux
            yy = np.rint(xy[:, 1]).astype(int)[:, None, None] + uy
            z.update(cals=sc[yy, xx], raws=h["SCI"].data[:, yy, xx])
            shifts = int_shift(z)
        o = offsets.loc[tag, ["east", "north"]].values.astype(float)
        pos = np.array([d["ra"], d["de"]])
        scale = np.array([1.0 / np.cos(np.deg2rad(d["de"])), 1.0]) / 3600
        at = w.all_world2pix(
            pos[None, :]
            + (np.array([[0.0, 0.0], [0.03, 0.0], [0.0, 0.03]]) + o) * scale,
            0,
        )
        for k, rec in enumerate(d["ints"]):
            base = at[0] + shifts[k] - [d["u0"], d["v0"]]
            assert np.max(abs(base - rec["base"])) < 0.00001
            assert np.max(abs((at[1:] - at[0]) / 0.03 - rec["mat"])) < 0.00001
        f = extract(d, z)
        g = pd.read_csv(BASE / f"pixels{idx}.csv")
        assert f.shape == g.shape and np.allclose(f, g, rtol=1.0e-6, atol=1.0e-8), tag
        print("Verified", tag, len(f), "calibrated samples")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("directory", type=Path)
    p.add_argument(
        "--download", action="store_true", help="Download missing public files"
    )
    p.add_argument(
        "--step", choices=["catalogs", "fields", "pixels", "all"], default="all"
    )
    opt = p.parse_args()
    products = pd.read_csv(BASE / "products.csv")
    if opt.step == "fields":
        names = {
            tag + "_cal.fits" for tag, d in exposures.items() if d["visit"] in (1, 2)
        }
    elif opt.step == "catalogs":
        names = {n for n in products.filename if n.endswith("_cal.fits")}
    elif opt.step == "pixels":
        names = {tag + x for tag in exposures for x in ["_cal.fits", "_rateints.fits"]}
    else:
        names = set(products.filename)
    if opt.download:
        opt.directory.mkdir(exist_ok=True, parents=True)
        download(opt.directory, names)
    if opt.step in ["catalogs", "all"]:
        catalogs_from_archive(opt.directory, products)
    if opt.step in ["pixels", "all"]:
        reductions(opt.directory)
    if opt.step in ["fields", "all"]:
        from render import sky

        for i in [1, 2]:
            a = sky(opt.directory, i)
            b = np.loadtxt(BASE / f"sky{i}.csv", delimiter=",")
            assert np.allclose(a, b, equal_nan=True, atol=2e-5)
            print("Verified field", i)
