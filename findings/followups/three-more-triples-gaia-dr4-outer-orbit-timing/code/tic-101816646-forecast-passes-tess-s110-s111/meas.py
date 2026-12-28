"""Primary-eclipse times of TIC 101816646 in TESS sectors 99, 110, 111 from TESScut cutouts.
Each eclipse: fit a Gaussian dip + local line within +/-0.15 d of the linear-ephemeris time.
Sector 99 is compared with the archived times (doi:10.5281/zenodo.25415148) to check the method."""
import glob, json, os, sys, numpy as np, pandas as pd
from astropy.io import fits
from scipy.optimize import curve_fit
H = os.path.dirname(os.path.abspath(__file__))
fit = json.load(open(sys.argv[1]))['101816646']           # zen_pred/fit.json
T0, P = fit['q0']                                          # linear (no third star) ephemeris, BTJD
def lc(f):
    h = fits.open(f); d = h[1].data; t = d['TIME']; fl = d['FLUX']; q = d['QUALITY']
    ny, nx = fl.shape[1:]; cy, cx = ny // 2, nx // 2
    yy, xx = np.mgrid[:ny, :nx]; r = np.hypot(yy - cy, xx - cx)
    bg = np.nanmedian(fl[:, r > 4], axis=1)
    ap = np.nansum(fl[:, r <= 1.5] - bg[:, None], axis=1)
    m = np.isfinite(t) & np.isfinite(ap) & (q == 0) & (ap > 0)
    return t[m], ap[m] / np.nanmedian(ap[m])
def g(t, a, b, d, tc, w): return a + b * (t - tc) - d * np.exp(-0.5 * ((t - tc) / w) ** 2)
rows = []
for s in (90, 99, 110, 111):
    t, y = lc(glob.glob(os.path.join(H, 'lc', f's{s}', '*.fits'))[0])
    for E in range(int(np.ceil((t.min() - T0) / P)), int((t.max() - T0) / P) + 1):
        tp = T0 + P * E; m = np.abs(t - tp) < 0.15
        if m.sum() < 60 or np.abs(t[m] - tp).min() > 0.01 or (t[m] < tp).sum() < 25 or (t[m] > tp).sum() < 25: continue
        try:
            p, c = curve_fit(g, t[m], y[m], p0=[1, 0, 0.05, tp, 0.03], maxfev=20000)
        except Exception: continue
        res = y[m] - g(t[m], *p); sig = np.std(res)
        p, c = curve_fit(g, t[m], y[m], p0=p, sigma=np.full(m.sum(), sig), absolute_sigma=True, maxfev=20000)
        if not (0.005 < p[2] < 0.5 and 0.005 < abs(p[4]) < 0.1): continue
        rows.append(dict(sector=s, E=E, time_btjd=p[3], err_min=np.sqrt(c[3, 3]) * 1440, depth=p[2], oc_lin_min=(p[3] - tp) * 1440))
d = pd.DataFrame(rows); d.to_csv(os.path.join(H, 'times_new.csv'), index=False)
print(d.groupby('sector').agg(n=('E', 'size'), oc=('oc_lin_min', 'median'), err=('err_min', 'median'), depth=('depth', 'median')))
