"""Optional reconstruction from public DECam archive HDUs. No automatic network access."""

from pathlib import Path
import hashlib, sys, time, requests, warnings
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates, spline_filter
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs.wcs import FITSFixedWarning
from scoring import base, read, inspect

warnings.simplefilter("ignore", FITSFixedWarning)
g = pd.read_csv(base / "stars.csv", float_precision="round_trip")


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
    q = g[g.tile.eq(r.tile)].copy()
    years = (r.mjd - 57388.5) / 365.25
    q["a"] = q.ra + q.pmra / 3.6e6 * years / np.cos(np.deg2rad(q.dec))
    q["d"] = q.dec + q.pmdec / 3.6e6 * years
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


def aperture(r, positions, controls, info):
    h, b, im = load(r)
    w = WCS(b)
    sc = np.array([np.cos(np.deg2rad(r.ptd)), 1.0]) * 3600.0
    rd = positions[:, None, :] + controls[None] / sc
    # Deliberately use the archive WCS before the local Gaia correction.
    points = w.all_world2pix(rd.reshape((-1, 2)), 0)
    flux = np.full(len(points), np.nan)
    grid = np.mgrid[-9:10, -9:10].reshape(2, -1).T[:, ::-1]
    for j in range(0, len(points), 4000):
        t = points[j : j + 4000]
        nearest = np.rint(t).astype(int)
        off = t - nearest
        mask = (nearest >= 14).all(1) & (nearest < np.array(im.shape[::-1]) - 14).all(1)
        ind = np.flatnonzero(mask)
        if not len(ind):
            continue
        a = nearest[ind, None, :] + grid
        rr = np.linalg.norm(off[ind, None, :] - grid, axis=2)
        val = im[a[:, :, 1], a[:, :, 0]].astype(float)
        wt = np.clip(0.70 / 0.263 + 0.5 - rr, 0.0, 1.0)
        sky = np.nanmedian(np.where((rr >= 5.5) & (rr < 8.5), val, np.nan), axis=1)
        ok = np.isfinite(val).all(1) & (np.max(val, axis=1) < 20000.0)
        f = ((val - sky[:, None]) * wt).sum(1)
        flux[j + ind[ok]] = f[ok]
    f = flux.reshape(rd.shape[:2])
    z = (f - np.nanmedian(f[0, 1:])) / robust(f[0, 1:])
    return z.astype("f4")


def fetch(r, f):
    assert r.src.startswith("https://astroarchive.noirlab.edu/api/retrieve/")
    with requests.get(r.src, stream=True, timeout=150) as reply:
        reply.raise_for_status()
        data = bytearray()
        for block in reply.iter_content(131072):
            data += block
            if len(data) > 39000000:
                raise ValueError("Expected one HDU, got a larger product")
    if data[:6] != b"SIMPLE":
        raise ValueError("Expected FITS")
    f.write_bytes(data)
    time.sleep(3.0)


def calibrate(s):
    ok = s.selected & np.isfinite(s.mag0)
    x = s.bp_rp.to_numpy() - 1.0
    y = s.mag0.to_numpy()
    use = ok & (x >= -0.6) & (x < 1.5)
    inter = np.median(y[ok])
    if use.sum() >= 8:
        for _ in range(4):
            if use.sum() < 6:
                break
            sl, inter = np.polyfit(x[use], y[use], 1)
            residual = y - (sl * x + inter)
            use = use & (abs(residual) < max(0.06, 3.2 * robust(residual[use])))
    return 10 ** (0.4 * (inter - 24.0))


def run(request=False):
    dest = Path("products")
    dest.mkdir(exist_ok=True)
    archive = pd.read_csv(base / "archive.csv").set_index("tile")
    queue = pd.read_csv(base / "forecast" / "queue.csv").set_index("tile", drop=False)
    done = 0
    for name in ["train", "check", "new", "repeat"]:
        if not (base / "profiles" / (name + ".csv")).exists():
            continue
        q, bank, _, _ = read(name)
        pack = {key: [] for key in ["F", "E", "A"]}
        for k, tile in enumerate(q.tile):
            r = queue.loc[tile]
            record = archive.loc[tile]
            path = cache / (tile + ".fits")
            if not path.exists() and request:
                fetch(record, path)
            if not path.exists():
                continue
            if hashlib.sha256(path.read_bytes()).hexdigest() != record.sha256:
                print(
                    tile,
                    "Transport hash differs. Continue only if the native checks reproduce.",
                )
            a, b, im = load(r)
            assert int(b["CCDNUM"]) == int(record.physical)
            assert a["FILTER"].split()[0] == r.band
            assert abs(a["MJD-OBS"] + a["EXPTIME"] / 172800 - r.mjd) < 5.0 / 86400.0
            info, catalog, psf = star_measure(r)
            m = q.iloc[k]
            assert info["n"] == m.stars and info["n"] >= 5
            np.testing.assert_allclose(
                [info["dx"], info["dy"], calibrate(catalog)],
                [m.regx, m.regy, m.weight_adu],
                rtol=1.0e-5,
                atol=1.0e-5,
            )
            pos = bank["rd"][k]
            offsets = grid()

            # Pilot positions use the nominal declination to project the shifted sky grid.
            pivot = pos[0, 1] if name != "check" else pos[1, 1]
            rd = (
                pos[:, None, :]
                + offsets[None, :, :]
                / np.array([np.cos(np.deg2rad(pivot)), 1.0])
                / 3600.0
            )
            xy = WCS(b).all_world2pix(rd.reshape((-1, 2)), 0) + [info["dx"], info["dy"]]
            values = phot(im, psf, *xy.T, info["skysig"], np.nanmedian(im[::9, ::9]))
            for key, val in zip(["F", "E"], values[:2]):
                pack[key].append(val.reshape(rd.shape[:2]).astype("f4"))
            ix = [1, 0] if name == "check" else list(range(len(pos)))
            z = aperture(r, pos[ix], offsets, info)
            pack["A"].append(z[np.argsort(ix)].astype("f4"))
            print(name, tile, "measured", flush=True)
            done += 1
        if len(pack["F"]) == len(q):
            arrays = {k: np.stack(v) for k, v in pack.items()}
            inspect(name, "offset-1.2", arrays)
            np.savez_compressed(dest / (name + ".npz"), **arrays)
    print("Raw files verified", done, "of", int((archive.status == "measured").sum()))
    if request:
        assert done == int((archive.status == "measured").sum())
    if not done:
        raise SystemExit(
            "Supply a directory of archived FITS chips, or add --fetch for serial public downloads."
        )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python raw.py <cache_directory> [--fetch]")
    cache = Path(sys.argv[1])
    cache.mkdir(parents=True, exist_ok=True)
    run("--fetch" in sys.argv)
