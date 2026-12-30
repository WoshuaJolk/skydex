"""Download the TESS data and time the eclipses of the four stars. Writes eclipse_times.csv, location.csv
and tess_folded.csv (mean eclipse of TIC 358318526).
Three stars use the public QLP light curves (MAST); TIC 358318526 uses raw TESScut pixels, because
the QLP detrending distorts its 11-hour eclipses. Under a minute. python3 measure.py"""
import io, os, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "research-script"}
STARS = pd.read_csv(os.path.join(HERE, "orbits.csv")).set_index("tic")
# TIC: (time between dips in days, QLP sectors)
QLP = {301868495: (0.75362, [5, 9, 10, 11, 35, 36, 37, 38, 62, 63, 64, 65, 69, 89, 90]),
       14850215: (1.20203, [7, 44, 45, 46, 71, 72]),
       63049376: (1.69657, [6, 7, 33, 34, 87])}
BH, BH_SECTORS, BH_P, BH_T0 = 358318526, [15, 16, 55, 56, 75, 76, 82, 83], 8.3600, 1718.573


def get(url, **params):
    for k in range(4):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=90)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == 3:
                raise


def qlp(tic, s):
    p = f"{tic:016d}"
    uri = f"mast:HLSP/qlp/s{s:04d}/{p[:4]}/{p[4:8]}/{p[8:12]}/{p[12:]}/hlsp_qlp_tess_ffi_s{s:04d}-{p}_tess_v01_llc.fits"
    with fits.open(io.BytesIO(get("https://mast.stsci.edu/api/v0.1/Download/file", uri=uri))) as h:
        a, names = h[1].data, h[1].columns.names
        col = next(c for c in ("DET_FLUX", "SYS_RM_FLUX", "KSPSAP_FLUX") if c in names)
        t, f, q = a["TIME"].astype(float), a[col].astype(float), a["QUALITY"].astype(int)
    ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
    t, f = t[ok], f[ok]
    u, i = np.unique(np.floor(t * 48), return_inverse=True)          # 30-minute bins
    c = np.bincount(i)
    T = np.bincount(i, t) / c
    F = np.array([np.median(f[a:a + n]) for a, n in zip(np.r_[0, np.cumsum(c)[:-1]], c)])
    F = F / np.median(F) - 1
    starts = T[np.r_[True, np.diff(T) > .4]]                          # drop 0.35 d after each gap
    k = np.all([(T < s0) | (T > s0 + .35) for s0 in starts], 0)
    return T[k], F[k]


def model(p, t, P, w, a, ph2):
    t0, d1, d2, c = p
    m = np.full(len(t), float(c))
    for d, q in ((d1, 0), (d2, ph2)):
        x = (t - t0 - q * P + P / 2) % P - P / 2
        for off in (-.007, 0, .007):                                  # 30-minute smearing
            m -= d / 3 * np.exp(-np.abs((x + off) / w) ** a)
    return m


def time_qlp(tic):
    half, sectors = QLP[tic]
    with ThreadPoolExecutor(3) as ex:
        L = list(zip(sectors, ex.map(lambda s: qlp(tic, s), sectors)))
    L = [(s, t, f - np.median(f), 1.4826 * np.median(np.abs(np.diff(f))) / 1.414) for s, (t, f) in L]
    s, t, f, g = min(L, key=lambda q: q[3])
    clip = lambda r: np.clip(r, -6, 6)
    d0, best = -np.percentile(f, 1), None
    fun = lambda q: clip((model(q[:4], t, q[4], abs(q[5]) + .005, abs(q[6]), q[7]) - f) / g)
    for t0 in np.linspace(t[0], t[0] + half, 40):                     # eclipse shape from the quietest sector
        r = least_squares(lambda q: fun([*q, 2.5, .5]), [t0, d0, d0, 0, 2 * half, .05 * half ** .33],
                          x_scale=[.01, d0, d0, d0 / 10, 1e-3, .01])
        if best is None or r.cost < best.cost:
            best = r
    q = least_squares(fun, [*best.x, 2.5, .5], x_scale=[.01, d0, d0, d0 / 10, 1e-3, .01, .5, .01]).x
    P, w, a, ph2, rows = q[4], abs(q[5]) + .005, abs(q[6]), q[7], []
    for s, t, f, g in L:                                              # one time per half sector
        for part in (t < t.mean(), t >= t.mean()):
            if part.sum() < 150:
                continue
            u, v, bb = t[part], f[part], None
            for t0 in np.arange(0, P, w / 2.5):
                c = u.mean() // P * P + t0
                z = np.sum(clip((model([c, q[1], q[2], 0], u, P, w, a, ph2) - v) / g) ** 2)
                if bb is None or z < bb[0]:
                    bb = (z, c)
            r = least_squares(lambda y: clip((model(y, u, P, w, a, ph2) - v) / g), [bb[1], q[1], q[2], 0],
                              x_scale=[.005, q[1], q[1], q[1] / 10])
            C = np.linalg.pinv(r.jac.T @ r.jac) * max(1, 2 * r.cost / (part.sum() - 4))
            rows.append((tic, s, r.x[0], C[0, 0] ** .5, 100 * r.x[1], 100 * r.x[2]))
    return rows


def cube(s, n=11):
    o = STARS.loc[BH]
    z = zipfile.ZipFile(io.BytesIO(get("https://mast.stsci.edu/tesscut/api/v0.1/astrocut", ra=o.ra, dec=o.dec, y=n, x=n, sector=s)))
    best = None
    for name in z.namelist():
        with fits.open(io.BytesIO(z.read(name))) as h:
            a = h[1].data
            t, F, ok = a["TIME"].astype(float), a["FLUX"].astype(float), a["QUALITY"] == 0
            ok &= np.isfinite(t) & np.isfinite(F).all((1, 2))
            if best is None or ok.sum() > len(best[0]):
                best = t[ok], F[ok], WCS(h[2].header)
    t, F, w = best
    u, i = np.unique(np.floor(t * 48), return_inverse=True)
    c = np.bincount(i)
    G = np.zeros((len(u), n, n))
    np.add.at(G, i, F)
    G /= c[:, None, None]
    m = np.median(G, 0)
    G -= np.median(G[:, m <= np.percentile(m, 20)], 1)[:, None, None]  # local background
    return np.bincount(i, t) / c, G, w


def time_bh(s):
    T, G, w = cube(s)
    y = G[:, 4:7, 4:7].sum((1, 2))
    y /= np.median(y)
    rows, D, fold = [], [], []
    for k in range(-2, 225):
        c = BH_T0 + k * BH_P
        i = np.abs(T - c) < 1.1
        if i.sum() < 70 or ((T > c - .45) & (T < c - .05)).sum() < 12 or ((T > c + .05) & (T < c + .45)).sum() < 12:
            continue
        t, v, best = T[i], y[i], None
        fun = lambda p: (p[3] + p[4] * (t - c) + p[5] * (t - c) ** 2 - p[1] * np.exp(-np.abs((t - c - p[0]) / p[2]) ** 2.2) - v) / .0015
        for x0 in (-.25, -.1, 0, .1, .25):
            r = least_squares(fun, [x0, .04, .16, np.median(v), 0, 0], loss="soft_l1", x_scale=[.02, .01, .05, .01, .01, .01],
                              bounds=([-.45, 0, .03, 0, -1, -1], [.45, .2, .5, 3, 1, 1]))
            if best is None or r.cost < best.cost:
                best = r
        C = np.linalg.pinv(best.jac.T @ best.jac) * max(1, 2 * best.cost / (len(t) - 6))
        rows.append((BH, s, c + best.x[0], C[0, 0] ** .5, 100 * best.x[1], np.nan))
        x = T - c - best.x[0]
        near, base = np.abs(x) < 1, (np.abs(x) < 1) & (np.abs(x) > .45)
        fold.append(np.c_[24 * x[near], 100 * y[near] / np.polyval(np.polyfit(x[base], y[base], 1), x[near])])
        a, l, r_ = np.abs(x) < .15, (x > -.8) & (x < -.38), (x > .38) & (x < .8)
        if l.sum() > 1 and r_.sum() > 1:
            D.append((G[l].mean(0) + G[r_].mean(0)) / 2 - G[a].mean(0))
    D = np.mean(D, 0)                                                 # where the light is lost
    yy, xx = np.indices(D.shape)
    x0, y0 = w.all_world2pix(STARS.ra[BH], STARS.dec[BH], 0)
    use = np.hypot(xx - x0, yy - y0) < 4.6
    f = lambda p: ((p[2] * np.exp(-((xx - p[0]) ** 2 + (yy - p[1]) ** 2) / 2 / p[3] ** 2) + p[4] - D) / D.max())[use]
    r = least_squares(f, [x0, y0, D.max(), .8, 0], loss="soft_l1", f_scale=.05, x_scale=[.1, .1, D.max(), .1, D.max() / 10])
    return rows, (BH, s, len(rows), 21 * np.hypot(r.x[0] - x0, r.x[1] - y0)), np.vstack(fold)


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        a, b = [ex.submit(time_qlp, t) for t in QLP], [ex.submit(time_bh, s) for s in BH_SECTORS]
        rows = [r for u in a for r in u.result()] + [r for u in b for r in u.result()[0]]
        where = [u.result()[1] for u in b]
    x, y = np.vstack([u.result()[2] for u in b]).T
    k = np.round(x)
    pd.DataFrame([(h, y[k == h].mean(), (k == h).sum()) for h in range(-23, 24)], columns=["hours", "tess_pct", "points"]).round(3).to_csv(os.path.join(HERE, "tess_folded.csv"), index=False)
    pd.DataFrame(rows, columns="tic sector time error depth1_pct depth2_pct".split()).round(6).to_csv(os.path.join(HERE, "eclipse_times.csv"), index=False)
    L = pd.DataFrame(where, columns="tic sector eclipses offset_arcsec".split()).round(2)
    L.to_csv(os.path.join(HERE, "location.csv"), index=False)
    print(L.to_string())
