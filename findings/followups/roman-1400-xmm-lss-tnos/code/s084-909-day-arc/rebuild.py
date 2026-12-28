"""Check the DECam measurements from public image chips.

Run verify.py first for a small offline test. This slower rebuild retrieves
public instcal image HDUs from NOIRLab and recomputes every Gaia offset, PSF,
fixed forecast and all 2,776 surrounding comparison paths. The cache is reusable.
"""

from pathlib import Path
import hashlib, sys, json, time
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, spline_filter
from verify import compare, daily
import warnings
from astropy.wcs.wcs import FITSFixedWarning

warnings.simplefilter("ignore", category=FITSFixedWarning)
base = Path(__file__).resolve().parent


def rawfile(r):
    path = cache / (r.tile + ".fits")
    assert r.source.startswith("https://astroarchive.noirlab.edu/api/retrieve/")
    if not path.exists():
        with requests.get(r.source, stream=True, timeout=150) as reply:
            reply.raise_for_status()
            b = bytearray()
            for part in reply.iter_content(1048576):
                b.extend(part)
                if len(b) > 40_000_000:
                    raise IOError("Expected only two HDUs")
        if hashlib.sha256(b).hexdigest() != r.sha256:
            raise IOError("Changed archive chip " + r.tile)
        path.write_bytes(b)
        time.sleep(1.0)
    if hashlib.sha256(path.read_bytes()).hexdigest() != r.sha256:
        raise IOError("Check chip " + r.tile)
    return path


def references(r):
    t = fields.loc[fields.tile.eq(r.tile)].merge(stars, on="source_id", how="left")
    assert t.source_id.notna().all()
    dt = (r.mjd - 57388.5) / 365.25
    t["a"] = t.ra + t.pmra / 3.6e6 * dt / np.cos(np.deg2rad(t.dec))
    t["d"] = t.dec + t.pmdec / 3.6e6 * dt
    return t


def robust(v, axis=None):
    return 1.482602 * np.nanmedian(
        abs(v - np.nanmedian(v, axis=axis, keepdims=True)), axis=axis
    )


def load(r):
    path = cache / (r.tile + ".fits")
    with fits.open(path) as hd:
        a, b = hd[0].header, hd[1].header
        im = hd[1].data.astype("f4")
    return a, b, im


def star_measure(r):
    a, b, im = load(r)
    ny, nx = im.shape
    w = WCS(b)
    q = references(r)
    x, y = w.all_world2pix(q.a.values, q.d.values, 0)
    sel = (x > 20) & (x < nx - 20) & (y > 20) & (y < ny - 20)
    q = q[sel].reset_index(drop=True)
    x = x[sel]
    y = y[sel]
    x0 = np.round(x).astype(int)
    y0 = np.round(y).astype(int)
    Y, X = np.mgrid[-13:14, -13:14]
    u = np.hypot(Y, X)
    stamps = im[y0[:, None, None] + Y, x0[:, None, None] + X].astype(float)
    level = np.median(stamps[:, u > 10], axis=1)
    sky = robust(stamps[:, u > 10], axis=1)
    stamps -= level[:, None, None]
    peak = np.max(stamps[:, u < 4], axis=1)
    width = float(b.get("FWHM", 4.2)) / 2.355
    if not 0.9 < width < 4:
        width = 1.7
    center = np.tile(np.array([0.0, 0.0]), (len(q), 1))
    for it in range(4):
        du = X - center[:, 0, None, None]
        dv = Y - center[:, 1, None, None]
        wt = np.exp(-0.5 * (du**2 + dv**2) / (width * 1.14) ** 2) * stamps
        sw = wt.sum((1, 2))
        center += (
            1.7 * np.c_[(wt * du).sum((1, 2)), (wt * dv).sum((1, 2))] / sw[:, None]
        )
    dx, dy = center.T
    q["peak"] = peak
    q["sky"] = sky
    q["dx"] = x0 + dx - x
    q["dy"] = y0 + dy - y
    q["x"] = x
    q["y"] = y
    q["adu"] = stamps[:, u <= 9].sum(axis=1)
    q["mag0"] = q.phot_g_mean_mag + 2.5 * np.log10(q.adu)
    m = (
        (peak > 12 * sky)
        & (peak < 20000)
        & (np.hypot(dx, dy) < 3)
        & (q.adu > 0)
        & np.isfinite(q.mag0)
    )
    for _ in range(3):
        if not m.any():
            break
        ax = q.dx[m].median()
        ay = q.dy[m].median()
        rr = np.hypot(q.dx - ax, q.dy - ay)
        m &= rr < max(0.35, 3.5 * np.median(rr[m]))
    if m.sum() < 3:
        raise ValueError("fewer than 3 good stars")
    ss = []
    for j in np.where(m)[0]:
        stamp = map_coordinates(
            stamps[j], [Y + 13 + dy[j], X + 13 + dx[j]], order=3, mode="nearest"
        )
        ss.append(stamp / q.adu[j])
    psf = np.median(ss, axis=0)
    psf = (psf + psf[::-1, ::-1]) / 2
    psf -= np.median(psf[u > 10])
    psf[u > 9] = 0.0
    psf /= np.sum(psf)
    width_obs = 1 / (np.sqrt(np.sum(psf**2) * 4 * np.pi))
    if not (width_obs > 0.75 and width_obs < 4):
        raise ValueError("unexpected width")
    core = psf / psf.max()
    mask = u < 6
    rms = np.sqrt(np.median((psf[None, :, :] - np.array(ss))[:, mask] ** 2, axis=1))
    q.loc[m, "psferr"] = rms
    q["selected"] = m
    noise = robust(im[::6, ::6])
    a0 = a.get("MAGZERO")
    if a0 is not None:
        try:
            a0 = float(a0)
        except:
            a0 = None
    summary = dict(
        tile=r.tile,
        band=r.band,
        key=r.key,
        md5sum=r.md5sum,
        expt=r.exposure,
        n=int(m.sum()),
        dx=ax,
        dy=ay,
        astrom_sigma=robust(np.r_[q.dx[m], q.dy[m]]),
        astrom_med=np.median(rr[m]),
        fwhm=width_obs * 2.355,
        zp=a0,
        skysig=noise,
        effnoise=noise / np.sqrt(np.sum(psf**2)),
        oldfw=b.get("FWHM"),
        ext=b.get("EXTNAME"),
    )
    return summary, q, psf


def plane(half=11):
    v = np.arange(-half, half + 1, dtype=int)
    x, y = np.meshgrid(v, v)
    x = x.ravel()
    y = y.ravel()
    Q = np.linalg.qr(np.stack([np.ones(len(x)), x, y], axis=1))[0]
    return x, y, Q


def kern(psf, half=11):
    x, y, Q = plane(half)
    source = spline_filter(psf)

    def project(a, b):
        p = map_coordinates(
            source,
            [y + 13.0 - b, x + 13.0 - a],
            order=3,
            prefilter=False,
            mode="constant",
            cval=0.0,
        )
        return p - (p @ Q) @ Q.T

    nodes = np.arange(4) / 3.0
    basis = np.stack([project(a, b) for b in nodes for a in nodes])

    def weights(dx):
        u = np.ones((len(dx), 4))
        for j, node in enumerate(nodes):
            for q, f in enumerate(nodes):
                if q != j:
                    u[:, j] *= (dx - f) / (node - f)
        return u

    def co(dx, dy):
        return (weights(dx)[:, None, :] * weights(dy)[:, :, None]).reshape((-1, 16))

    a = np.linspace(0.03, 0.94, 7)
    b = (a**2 * 7) % 1.0
    exact = np.stack([project(x, y) for x, y in zip(a, b)])
    assert np.max(abs(exact - co(a, b) @ basis)) < 1.0e-10
    return x, y, co, basis, basis @ basis.T


def grid():
    t = np.arange(-60.0, 60.01, 2.0)
    x, y = np.meshgrid(t, t)
    p = np.hypot(x, y)
    ok = (p >= 8.0) & (p <= 60.0)
    return np.vstack([np.zeros((1, 2)), np.stack([x[ok], y[ok]], axis=1)])


def phot(im, psf, X, Y, sky, initial, step=3600):
    ny, nx = im.shape
    x, y, co, b, G = kern(psf)
    ok = (X > 19) & (Y > 19) & (X < nx - 20) & (Y < ny - 20)
    flux = np.full_like(X, np.nan)
    width = flux.copy()
    rms = flux.copy()
    ids = np.flatnonzero(ok)
    bf = b.astype("f4")
    for i in range(0, len(ids), step):
        ix = ids[i : i + step]
        u, v = X[ix].astype(int), Y[ix].astype(int)
        D = im[v[:, None] + y, u[:, None] + x] - initial
        clean = np.isfinite(D).all(1) & (D.min(1) > -25 * sky) & (D.max(1) < 20000.0)
        D -= D.mean(axis=1)[:, None]
        cc = co(X[ix] - u, Y[ix] - v)
        num = ((D @ bf.T) * cc).sum(1)
        den = ((cc @ G) * cc).sum(1)
        chosen = ix[clean]
        flux[chosen] = (num / den)[clean]
        width[chosen] = (sky / np.sqrt(den))[clean]
        rms[chosen] = np.sqrt((D**2).mean(1))[clean] / sky
    return flux, width, rms


def recalc(r):
    rawfile(r)
    with np.errstate(invalid="ignore", divide="ignore"):
        meta, stars0, psf = star_measure(r)
    compare("astrometry", [meta["dx"], meta["dy"]], [r.regx, r.regy], 1.0e-4)
    assert meta["n"] == r.stars
    compare("calibration", [meta["zp"], meta["skysig"]], [r.z0, r.sky], 1.0e-4)
    return meta, psf


def compare_frame(meta, psf, r):
    header, b, im = load(r)
    assert abs(header["MJD-OBS"] + header["EXPTIME"] / 172800 - r.mjd) < 5.0 / 86400.0
    assert header["FILTER"].split()[0] == r.band
    scale = np.array([3600.0 * np.cos(np.deg2rad(r.dec0)), 3600.0])
    xy = WCS(b).all_world2pix([r.rom0, r.dec0] + grid() / scale, 0) + [
        meta["dx"],
        meta["dy"],
    ]
    compare("detector zero", xy[0], [r.centerX, r.centerY], 1.0e-4)
    f, e, rm = phot(im, psf, *xy.T, meta["skysig"], np.nanmedian(im[::9, ::9]))
    x = f / e
    center = np.nanmedian(x[1:])
    scatter = max(1.0, robust(x[1:]))
    compare("local calibration", [center, scatter], [r.med, r.noise_scale], 4.0e-5)
    if np.isfinite(r.S):
        compare("calibrated signal", (x[0] - center) / scatter, r.S, 5.0e-5)
    return f.astype("f4"), e.astype("f4"), rm.astype("f4")


def run_stage(stage):
    d = base / stage
    bank = cache / ("replay-" + stage)
    bank.mkdir(exist_ok=True)
    q = pd.read_csv(d / "frames.csv")
    w = []
    z = []
    for r in q.itertuples(index=False):
        entry = manifest.loc[r.tile]
        meta, psf = recalc(entry)
        f, e, rm = compare_frame(meta, psf, r)
        np.savez_compressed(bank / (r.tile + ".npz"), flux=f, error=e, rms=rm, psf=psf)
        z.append((f / e - r.med) / r.noise_scale)
        w.append(
            10 ** (0.4 * (r.z0 - {"i": 24.0, "r": 24.5}[r.band])) / (e * r.noise_scale)
        )
        print(
            stage,
            r.tile,
            "stars",
            meta["n"],
            "finite controls",
            np.isfinite(f[1:]).sum(),
            flush=True,
        )
    s, n, days, positive, *_ = daily(q, np.stack(z)[:, None], np.stack(w)[:, None])
    p = pd.read_csv(d / "translated.csv")
    compare("control paths", s[0], p.score.to_numpy(), 2.0e-4)
    assert np.array_equal(n[0], p.n.values)
    assert np.array_equal(days[0], p.days.values)
    print(stage, "control paths reproduced", len(p) - 1, "central", s[0, 0], flush=True)


def use_cache(dest):
    global cache, stars, fields, manifest
    cache = Path(dest)
    cache.mkdir(parents=True, exist_ok=True)
    stars = pd.read_csv(base / "gaia.csv")
    fields = pd.read_csv(base / "star_fields.csv")
    fields["tile"] = fields.tile.ffill()
    manifest = pd.read_csv(base / "exposures.csv").set_index("tile", drop=False)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage: python rebuild.py CACHE_DIR [search test2024 late test2023]"
        )
    use_cache(sys.argv[1])
    stages = sys.argv[2:] or [
        k
        for k in ["search", "test2024", "late", "test2023"]
        if (base / k / "frames.csv").exists()
    ]
    for stage in stages:
        run_stage(stage)
