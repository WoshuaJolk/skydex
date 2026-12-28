"""Measure radial velocities on SDSS exposure wavelengths without adopting an Ylgr redshift."""

from pathlib import Path
from astropy.io import fits
import numpy as np, pandas as pd
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import argparse, hashlib, json

ROOT = Path(__file__).resolve().parent
root = None
C = 299792.458


def stars():
    return {k: root / ("sd10_" + k) for k in ["A", "C", "R", "C2", "A2"]}


def control_paths():
    return {p.stem.split("_")[-1]: p for p in sorted(root.glob("ctrl2859_*.fits"))}


def header(path):
    with fits.open(path) as f:
        h = f[2].data[0]
        v = f[1].data
        row = {
            k: float(h[k])
            for k in [
                "PLUG_RA",
                "PLUG_DEC",
                "SN_MEDIAN_ALL",
                "Z",
                "Z_ERR",
                "ELODIE_Z",
                "ELODIE_Z_ERR",
                "ELODIE_FEH",
                "ELODIE_TEFF",
                "ELODIE_LOGG",
            ]
        }
        row.update(
            plate=f[0].header["PLATEID"],
            mjd=f[0].header["MJD"],
            fiber=f[0].header["FIBERID"],
        )
        row["v_z"] = row["Z"] * C
        row["e_z"] = row["Z_ERR"] * C
        row["v_e"] = row["ELODIE_Z"] * C + 7.3
        row["e_e"] = row["ELODIE_Z_ERR"] * C
        return row


def spectrum(path):
    out = []
    with fits.open(path) as f:
        for h in f[4:]:
            d = h.data
            x = d["loglam"].astype(float) * np.log(10) * C
            y = d["flux"].astype(float)
            w = d["ivar"].astype(float)
            valid = (w > 0) & (d["mask"] == 0) & np.isfinite(y + x + w)
            out.append(
                (
                    h.name[0],
                    h.header["MJD"],
                    h.header["EXPOSURE"],
                    h.header["HELIO_RV"],
                    x[valid],
                    y[valid],
                    w[valid],
                )
            )
    return out


def project(x, y, w, order=1):
    """Orthogonal projection off a local polynomial after inverse-error weighting."""
    m = (x - x.mean()) / (x.max() - x.min())
    q = np.sqrt(w)
    a = q[:, None] * np.vander(m, order + 1, increasing=True)
    b = np.linalg.qr(a, mode="reduced")[0]
    d = y * q
    return q, b, d - b @ (b.T @ d)


def line_profile(x, y, w, vel, w0, width, s1, s2):
    """Each exposure has its own continuum, core strength and wing strength."""
    dz = x - C * np.log(w0)
    ok = abs(dz - vel.mean()) < width
    if ok.sum() < 12:
        return None
    x, y, w = dz[ok], y[ok], w[ok]
    q, proj, flux = project(x, y, w, 1)
    bow = (x[:, None] - vel[None, :]) ** 2
    a = q[:, None] * np.exp(-0.5 * bow / (s1 * s1))
    a -= proj @ (proj.T @ a)
    aa = (a * a).sum(0)
    af = flux @ a
    if s2 is None:
        return -(af * af) / aa
    b = q[:, None] * np.exp(-0.5 * bow / (s2 * s2))
    b -= proj @ (proj.T @ b)
    bb = (b * b).sum(0)
    ab = (a * b).sum(0)
    bf = flux @ b
    return -(af * af * bb - 2 * af * bf * ab + bf * bf * aa) / (aa * bb - ab * ab)


def lines(spectra, vel):
    # Stellar hydrogen lines and a separate stress test including blended metal features.
    group = []
    for arm, mjd, exp, hel, x, y, w in spectra:
        centers = [
            (4102.89, 1150.0, 95.0, 300.0, "H_delta"),
            (4341.68, 1150.0, 95.0, 300.0, "H_gamma"),
            (4862.68, 1150.0, 95.0, 300.0, "H_beta"),
            (6564.61, 1150.0, 95.0, 300.0, "H_alpha"),
        ]
        centers += [
            (3934.777, 850.0, 80.0, 215.0, "Ca_K"),
            (8500.36, 700.0, 80.0, None, "Ca_1"),
            (8544.44, 700.0, 80.0, None, "Ca_2"),
            (8664.52, 700.0, 80.0, None, "Ca_3"),
        ]
        for w0, width, s1, s2, tag in centers:
            p = line_profile(x, y, w, vel, w0, width, s1, s2)
            if p is None:
                continue
            group.append(
                dict(arm=arm, mjd=mjd, exp=exp, hel=hel, tag=tag, p=p - p.min())
            )
    return pd.DataFrame(group)


def fit(vel, p):
    i = int(np.argmin(p))
    n = len(p)
    k = min(i, n - i - 1, 2)
    if k < 1:
        return vel[i], np.nan
    w = np.polyfit(vel[i - k : i + k + 1] - vel[i], p[i - k : i + k + 1], 2)
    return vel[i] - 0.5 * w[1] / w[0], np.sqrt(1.0 / w[0]) if w[0] > 0 else np.nan


def combined(g, vel):
    out = []
    for label, mask in [
        ("H", g.tag.str.startswith("H_")),
        ("Ca", g.tag.str.startswith("Ca_")),
        ("All", g.mjd > 0),
        ("Blue", g.arm == "B"),
        ("Red", g.arm == "R"),
    ]:
        d = g[mask]
        for key, f in [(0, d)] + list(d.groupby("mjd")):
            if len(f) == 0:
                continue
            p = np.stack(f.p).sum(0)
            v, e = fit(vel, p)
            out.append(
                dict(
                    method=label,
                    mjd=int(key),
                    v=v,
                    e=e,
                    n=f.exp.nunique(),
                    heli=f.hel.mean(),
                )
            )
    return pd.DataFrame(out)


def compiler():
    grid = np.arange(np.log(3820.0) * C, np.log(9100.0) * C, 18.0)
    models = []
    keys = []
    for key, p in control_paths().items():
        f = fits.getdata(p, 1)
        h = header(p)
        x = np.log(10.0) * C * f["loglam"].astype(float) - np.log1p(h["Z"]) * C
        y = f["model"].astype(float)
        z = y / gaussian_filter1d(y, 43, mode="nearest")
        good = np.isfinite(x + z) & (z > 0.03) & (z < 2.0)
        val = CubicSpline(x[good], z[good], extrapolate=False)(grid)
        models.append(val)
        keys.append(key)
    return grid, np.array(models), np.array(keys)


def template(data, key):
    grid, models, keys = data
    vec = np.nanmedian(models[keys != key], axis=0)
    ok = np.isfinite(vec)
    return CubicSpline(grid[ok], vec[ok], extrapolate=False)


def line_score(x, y, w, vel, t, segments):
    v = C * np.log1p(vel / C)
    rows = np.zeros_like(v)
    for start, end in segments:
        sel = (x > C * np.log(start)) & (x < C * np.log(end))
        if sum(sel) < 16:
            continue
        X = x[sel]
        q, p, d = project(X, y[sel], w[sel], 2)
        t0 = t(X[:, None] - v[None, :])
        a = q[:, None] * t0
        a -= p @ (p.T @ a)
        aa = (a * a).sum(0)
        af = d @ a
        rows -= np.maximum(0.0, af) ** 2 / np.maximum(aa, 1.0e-20)
    return rows - rows.min()


def windows(spec, vel, t):
    blue = [
        (3860.0, 3990.0),
        (3990.0, 4180.0),
        (4180.0, 4450.0),
        (4450.0, 4750.0),
        (4750.0, 5020.0),
        (5020.0, 5380.0),
    ]
    red = [(6110.0, 6440.0), (6440.0, 6710.0), (8420.0, 8730.0)]
    rows = []
    for arm, mjd, exp, hel, x, y, w in spec:
        segs = blue if arm == "B" else red
        p = line_score(x, y, w, vel, t, segs)
        rows.append(dict(arm=arm, mjd=mjd, exp=exp, hel=hel, tag="spectrum", p=p))
    return pd.DataFrame(rows)


def matched(n=28):
    t = fits.getdata(root / "SDSSssppDR9_rerun122.fit.gz", 1)
    a = pd.DataFrame(
        {
            k: t[k].astype(float)
            for k in "ra dec plate mjd fiber SNR Teff logg FeH radVel radVelErr".split()
        }
    )
    h = a[
        (a.plate == 2859)
        & (a.mjd == 54570)
        & ~a.fiber.isin([166, 229, 238])
        & (a.SNR > 14)
        & (a.SNR < 70)
        & (a.radVelErr < 14)
    ].copy()
    h["d"] = (
        ((h.Teff - 5800) / 480) ** 2
        + ((h.logg - 3.7) / 0.8) ** 2
        + ((h.FeH + 1.75) / 0.75) ** 2
        + ((np.log(h.SNR / 24.0)) / 0.5) ** 2
    )
    return h[h.fiber <= 320].nsmallest(n, "d")


def prepare(download):
    files = json.loads((ROOT / "sources.json").read_text())["sloan_and_sky"]
    if download:
        import requests

        root.mkdir(parents=True, exist_ok=True)
    for t in files:
        f = root / t["name"]
        if not f.exists() and download:
            r = requests.get(t["url"], timeout=120)
            r.raise_for_status()
            if hashlib.sha256(r.content).hexdigest() != t["sha256"]:
                raise ValueError(f"Check changed archive file {f.name}")
            f.write_bytes(r.content)
        assert hashlib.sha256(f.read_bytes()).hexdigest() == t["sha256"], f.name
    if (root / "SDSSssppDR9_rerun122.fit.gz").is_file():
        assert set(map(int, control_paths())) == set(matched(24).fiber.astype(int))
        print("Plate control selection agrees with archived SSPP data")


def measurement():
    data = compiler()
    rows = []
    for key, p in {**stars(), **control_paths()}.items():
        h = header(p)
        v0 = 300 if key in stars() else int(np.round(h["v_z"] / 50) * 50)
        vel = v0 + np.arange(-210, 212, 2)
        spec = spectrum(p)
        for model, q in [
            ("profiles", lines(spec, vel)),
            ("templates", windows(spec, vel, template(data, key))),
        ]:
            d = combined(q, vel)
            d["star"] = key
            d["model"] = model
            d["v_e"] = h["v_e"]
            d["e_e"] = h["e_e"]
            d["v_z"] = h["v_z"]
            rows.append(d)
    return pd.concat(rows, ignore_index=True)


def show(q):
    core = q[q.star.isin(["A", "C"])]
    u = core.pivot(index=["mjd", "method"], columns="star", values="v")
    v = core.pivot(index=["mjd", "method"], columns="star", values="e")
    u["C - A"] = u.C - u.A
    u["error"] = np.hypot(v.C, v.A)
    print(u.round(1).to_string())
    mask = (q.mjd == 0) & (~q.star.isin(stars()))
    print("Controls relative to ELODIE plus 7.3 km/s")
    print(
        q.assign(offset=q.v - q.v_e)
        .loc[mask]
        .groupby("method")
        .offset.agg(["size", "median", "std"])
        .round(2)
        .to_string()
    )


def check():
    t = measurement()
    reference = pd.read_csv(ROOT / "sloan_pixels.csv", dtype={"star": str})
    keys = ["star", "model", "mjd", "method"]
    cols = ["v", "e", "n", "heli", "v_e", "e_e", "v_z"]
    pd.testing.assert_frame_equal(
        t.sort_values(keys)[keys + cols].reset_index(drop=True),
        reference.sort_values(keys)[keys + cols].reset_index(drop=True),
        rtol=1.0e-6,
        atol=0.0001,
    )
    for mod, d in t.groupby("model"):
        print(mod)
        show(d)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path)
    ap.add_argument("--download", action="store_true")
    args = ap.parse_args()
    root = args.directory
    prepare(args.download)
    check()
