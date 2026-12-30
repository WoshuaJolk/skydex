"""Offline orbit replay. Python 3.10+, NumPy, pandas, SciPy, Astropy (built-in planet positions).
Fits one Sun + planets orbit to astrometry-3-nights.csv (Roman-centred geometry, light time included)
and repeats the prediction test: 8 + 15 December only, compared with 7 December."""
from pathlib import Path
import numpy as np, pandas as pd
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
x = pd.read_csv(Path(__file__).resolve().parent / 'astrometry-3-nights.csv')
K2, C, TT = 0.01720209895**2, 173.1446327, 69.184 / 86400
MASS = dict(mercury=6023600, venus=408523.71, earth=332946.05, moon=27068703, mars=3098708,
            jupiter=1047.3486, saturn=3497.898, uranus=22902.98, neptune=19412.24)
g = np.arange(61370, 61400, .5); T = Time(g, format='mjd', scale='tdb')
sun = get_body_barycentric('sun', T).xyz.to_value('au').T
SP = {b: CubicSpline(g, get_body_barycentric(b, T).xyz.to_value('au').T - sun) for b in MASS}
OBS = x[['ox', 'oy', 'oz']].to_numpy()          # Roman, heliocentric ICRS axes, au
REF = x.index[x.mjd > 61382][0]                 # first 8 December frame
T0 = x.mjd[REF] + TT - 2.9 / C
ERR = np.where(x.mjd < 61382, .040, np.where(x.mjd < 61383, .0125, .020))  # arcsec, per night

def acc(t, y):
    r = y[:3]; a = -K2 * r / np.linalg.norm(r)**3
    for b, m in MASS.items():
        q = SP[b](t); d = q - r
        a = a + K2 / m * (d / np.linalg.norm(d)**3 - q / np.linalg.norm(q)**3)
    return np.r_[y[3:], a]

def state(p):
    a, d = np.radians([x.ra[REF] + p[0] / 3600, x.dec[REF] + p[1] / 3600])
    u = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    e = np.array([-np.sin(a), np.cos(a), 0]); n = np.cross(u, e)
    vobs = np.array([-0.01727540394, 0.00393251157, 0.00171171263])   # Roman, au/day, 8 December
    return np.r_[OBS[REF] + p[4] * u, vobs + p[5] * u + p[4] * np.radians(np.array(p[2:4]) / 150) @ np.array([e, n])]

def predict(p, idx):
    y = state(p); t = x.mjd.to_numpy()[idx] + TT
    fwd = solve_ivp(acc, (T0, 61395), y, rtol=1e-11, atol=1e-13, dense_output=True).sol
    bwd = solve_ivp(acc, (T0, 61375), y, rtol=1e-11, atol=1e-13, dense_output=True).sol
    out = []
    for tt, o in zip(t, OBS[idx]):
        lt = p[4] / C
        for _ in range(4):
            s = tt - lt; v = (fwd if s >= T0 else bwd)(s)[:3] - o; lt = np.linalg.norm(v) / C
        out.append((np.degrees(np.arctan2(v[1], v[0])) % 360, np.degrees(np.arctan2(v[2], np.hypot(v[0], v[1])))))
    return np.array(out)

def resid(p, idx):
    z = predict(p, idx); s = x.iloc[idx]
    return np.array([(s.ra - z[:, 0]) * np.cos(np.radians(s.dec)), s.dec - z[:, 1]]) * 3600

def fit(idx):
    f = lambda p: (resid(p, idx) / ERR[idx]).ravel()
    return least_squares(f, [0, 0, 10.98, -7.04, 2.9, -.014], x_scale=[.01, .01, .05, .05, .1, .001], diff_step=1e-4)

def elements(p):
    s = state(p); c, q = np.cos(np.radians(23.4392911)), np.sin(np.radians(23.4392911))
    R = np.array([[1, 0, 0], [0, c, q], [0, -q, c]]); r, v = R @ s[:3], R @ s[3:]; h = np.cross(r, v)
    e = np.cross(v, h) / K2 - r / np.linalg.norm(r); a = 1 / (2 / np.linalg.norm(r) - v @ v / K2)
    return a, np.linalg.norm(e), np.degrees(np.arccos(h[2] / np.linalg.norm(h))), np.degrees(np.arctan2(h[0], -h[1])) % 360, np.linalg.norm(r)

every = np.arange(len(x)); old = every[x.mjd < 61382]; late = every[x.mjd > 61382]
f = fit(late); r = resid(f.x, old)
print('Prediction test, 7 December positions minus the 8+15 December orbit (arcsec): east %.3f north %.3f' % tuple(r.mean(1)))
b = fit(every); r = resid(b.x, every)
print('All %d positions: chi2 %.1f for %d degrees of freedom, radial rms %.1f mas' % (len(x), 2 * b.cost, 2 * len(x) - 6, 1000 * np.sqrt((r**2).sum() / len(x))))
cov = np.linalg.inv(b.jac.T @ b.jac)
L = np.array([elements(p) for p in np.random.default_rng(1).multivariate_normal(b.x, cov, 3000)])
print('distance from Roman on 8 December %.4f +/- %.4f au' % (b.x[4], cov[4, 4]**.5))
for n, v, q in zip(['a (au)', 'e', 'i (deg)', 'node (deg)', 'distance from Sun (au)'], elements(b.x), np.quantile(L, [.16, .84], axis=0).T):
    print('%-23s %.3f  (68%%: %.3f to %.3f)' % (n, v, *q))
