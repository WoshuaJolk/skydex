"""Do the eclipse times of BLG-ECL-315905 swing with a period of their own, if the search is not told what Gaia found?
usage: uv run --with numpy,scipy python blind_period.py   (downloads the light curve as depth_test.py does; about a minute)
Written separately from third_star.py. Each eclipse: a bell shape with its own width, clock and depth in every year. Then every period from 60 to 3,500 days is tried: a sine and a cosine of the time shift, the same for both eclipses, all other numbers left free (linear step, outliers damped beyond 3 errors).
Shuffles: the leftovers are dealt out again at random within each eclipse, 300 times."""
import numpy as np
from scipy.optimize import least_squares
from depth_test import download
P, CENTRES = 7.5075879, (.73125, .24375)
w = lambda x: x - np.round(x)
t, m, c = download('OGLE-BLG-ECL-315905'); yr = np.floor((t - 1544.5) / 365.25)
near = [np.abs(w(t / P - k)) < .03 for k in CENTRES]; out = ~(near[0] | near[1]); f = np.full(len(t), np.nan); e = f.copy()
for y in np.unique(yr):
    for k in (2, 3, 4):
        i = (yr == y) & (c == k); j = i & out
        if j.sum() > 8: f[i] = 10 ** (-.4 * (m[i] - np.median(m[j]))); e[i] = max(1.4826 * np.median(np.abs(f[j] - 1)), .004)
D = []
for k, n in zip(CENTRES, near): i = n & np.isfinite(f); D.append((t[i], f[i], e[i], np.unique(yr[i], return_inverse=True)[1], k))


def model(p, d, shift=0):
    x = w((d[0] - p[2] - p[3] * (d[0] - 6500) / 3650 - shift) / P - d[4]) * P; return 1 - p[4:][d[3]] * np.exp(-np.abs(x / np.abs(p[0])) ** (2 + abs(p[1])))


A, R = [], []
for d in D:
    r = lambda p: (d[1] - model(p, d)) / np.hypot(d[2], .03 * (1 - model(p, d)))
    s = min((least_squares(r, np.r_[wd, 1, 0, 0, np.full(d[3].max() + 1, .1)], loss='huber', f_scale=3, x_scale='jac') for wd in (.04, .07, .11)), key=lambda q: q.cost).x
    mod = model(s, d); sg = np.hypot(d[2], .03 * (1 - mod)); q = (d[1] - mod) / sg; W = np.where(np.abs(q) > 3, np.sqrt(3 / np.maximum(np.abs(q), 3)), 1); I = np.eye(len(s)) * 1e-5
    A.append((np.array([(model(s + h, d) - model(s - h, d)) / 2e-5 / sg * W for h in I]).T, (model(s, d, 1e-4) - model(s, d, -1e-4)) / 2e-4 / sg * W, d[0])); R.append(q * W)
Q = [np.linalg.qr(a[0])[0] for a in A]


def gain(per, R):
    B, Y = [], []
    for a, q, r in zip(A, Q, R): X = np.c_[a[1] * np.cos(2 * np.pi * a[2] / per), a[1] * np.sin(2 * np.pi * a[2] / per)]; B.append(X - q @ (q.T @ X)); Y.append(r - q @ (q.T @ r))
    B, Y = np.vstack(B), np.concatenate(Y); z = np.linalg.lstsq(B, Y, rcond=None)[0]; return (Y ** 2).sum() - ((Y - B @ z) ** 2).sum(), np.hypot(*z) * 86400


periods = 1 / np.arange(1 / 3500, 1 / 60, 1 / 60000); G = np.array([gain(p, R)[0] for p in periods]); top = []
for i in np.argsort(-G):
    if all(abs(1 / periods[i] - 1 / x[0]) > 1 / 9000 for x in top): top.append((periods[i], G[i]))
    if len(top) == 4: break
print('best periods, days (gain in chi-square):', ', '.join(f'{a:.0f} ({b:.1f})' for a, b in top), f'; half-swing at the best {gain(top[0][0], R)[1]:.0f} s')
print(f'the second is the first seen through the yearly gaps: 1 / (1/{top[0][0]:.0f} + 1/365.25) = {1 / (1 / top[0][0] + 1 / 365.25):.0f} days')
rng = np.random.default_rng(3); mx = [max(gain(p, S)[0] for p in periods[::3]) for S in ([rng.permutation(r) * rng.choice([-1, 1], len(r)) for r in R] for _ in range(300))]
print(f'300 shuffles: 95 % stay below {np.percentile(mx, 95):.1f}, the highest reaches {max(mx):.1f}')
