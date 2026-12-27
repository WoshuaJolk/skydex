"""One more check for the seven disk stars, whose OGLE light curves are sparse: does a straight line in time fit the eclipse depths better than constant depths do?
usage: uv run --with numpy python line_test.py OGLE-GD-ECL-092760   (period from list.csv, places of the eclipses from results_new.json; downloads the light curve as depth_test.py does)
Model: the smooth light of the orbit (two waves) and two eclipses of one fixed shape (cos^2). Constant pair: the best width, centre and period (within 4e-4 of OGLE's), so that a slightly wrong period cannot pass as a change.
Line: the same with both depths multiplied by 1 + b x (years from 2018), at the best of OGLE's period and the constant pair's.
Gain = chi-square(constant) - chi-square(line), outliers damped beyond 3 errors. OGLE-IV only, so one camera."""
import csv, json, sys
import numpy as np
from depth_test import download, year
wrap = lambda x: x - np.round(x)
waves = lambda x: np.c_[np.ones(len(x)), np.cos(x), np.sin(x), np.cos(2 * x), np.sin(2 * x)]


def fit(A, y, s):
    W = 1 / s
    for _ in range(12):
        p = np.linalg.lstsq(A * W[:, None], y * W, rcond=None)[0]; r = np.abs(y - A @ p) / s; W = np.where(r > 3, np.sqrt(3 / np.maximum(r, 3)), 1) / s
    return np.where(r < 3, r * r, 6 * r - 9).sum(), p


def constant(ph, y, s0, c, sep, widths, shifts):
    """best pair with constant depths: chi-square, width, shift, design matrix, errors, numbers"""
    best = None
    for w in widths:
        for d in shifts:
            S = [np.where(np.abs(z) < w, np.cos(np.pi * z / 2 / w) ** 2, 0) for z in (wrap(ph - c - d), wrap(ph - c - d - sep))]; A = np.c_[waves(2 * np.pi * (ph - c - d)), -S[0], -S[1]]
            p = fit(A, y, np.full(len(y), s0))[1]; s = np.hypot(s0, .05 * np.abs(A[:, 5:] @ p[5:])); X, p = fit(A, y, s)
            if best is None or X < best[0]: best = (X, w, d, A, s, p)
    return best


def run(t, m, P, c, sep):
    yr = year(t); y = 10 ** (-.4 * (m - np.median(m))); ph = t / P; W = (.02, .03, .04, .05, .06, .07, .08, .09, .1, .12); SH = np.arange(-.02, .021, .005)
    far = np.minimum(np.abs(wrap(ph - c)), np.abs(wrap(ph - c - sep))) > .13; F = waves(2 * np.pi * ph[far]); r = y[far] - F @ fit(F, y[far], np.full(far.sum(), .01))[1]
    s0 = max(1.4826 * np.median(np.abs(r - np.median(r))), .004)                                   # one error for all points, from the light well outside the eclipses
    B = constant(ph, y, s0, c, sep, W, SH); w = B[1]; t0 = np.median(t); step = .25 * w * P / np.ptp(t); n = int(4e-4 / step); C = (B[0], 0.) + B[1:]
    for k in range(-n, n + 1):                                                                     # other periods, turning about the middle of the data
        z = constant(ph - (t - t0) / P * k * step, y, s0, c, sep, (w,), SH[::2])
        if z[0] < C[0]: C = (z[0], k * step) + z[1:]
    if C[1]: z = constant(ph - (t - t0) / P * C[1], y, s0, c, sep, W, SH); C = min(C, (z[0], C[1]) + z[1:], key=lambda q: q[0])
    L = []
    for X, w, d, A, s, p in (B, C[:1] + C[2:]):
        e = A[:, 5:] @ p[5:]; X1, q = fit(np.c_[A, e * (yr - 2018)], y, s); L.append((X1, X, {Y: [q[5 + j] + q[7] * p[5 + j] * (Y - 2018) for j in (0, 1)] for Y in (2013, 2024)}))
    X1, _, D = min(L, key=lambda q: q[0]); return dict(points=len(t), constant=C[0], period_shift=C[1], line=X1, gain=C[0] - X1, depth=D)


if __name__ == '__main__':
    star = sys.argv[1]; P = next(float(r['period_d']) for r in csv.DictReader(open('list.csv')) if r['star'] == star); reg, num = ('blg' if '-BLG-' in star else 'gd'), int(star[-6:])
    c = json.load(open('results_new.json'))[f'{reg}:{num}']['centre']; t, m, g = download(star); k = g == 4
    R = run(t[k], m[k], P, c[0], c[1] - c[0]); a, b = R['depth'][2013], R['depth'][2024]
    print(f"{star}: {R['points']} points, chi-square {R['constant']:.0f} with constant depths (period x {1 + R['period_shift']:.6f}), {R['line']:.0f} with a straight line, gain {R['gain']:.0f}; line from {100 * a[0]:.0f} and {100 * a[1]:.0f} % in 2013 to {100 * b[0]:.0f} and {100 * b[1]:.0f} % in 2024")
