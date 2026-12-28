#!/usr/bin/env python3
# Line fits to the SPHEREx spectrum of WISEA J111552.58+525311.8. Needs numpy and scipy.
import csv, os
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import quad
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, "spherex_spectrum.csv"))))
x, y, s, t = np.array([[float(r[k]) for k in ("wavelength_um", "flux_mjy", "err_mjy", "mjd")] for r in R]).T
power = lambda l: 41 if l < 2.42 else 35 if l < 3.82 else 110 if l < 4.42 else 130   # SPHEREx resolving power
def fit(z, lines, keep=slice(None), width=6000):
    m = np.zeros(len(x), bool); m[keep] = True; m &= x > 2; X, Y, e = x[m], y[m], np.hypot(np.maximum(s[m], 0.02), 0.04 * y[m])
    k = np.linspace(np.log(2), np.log(5.02), 8); k = np.r_[[k[0]] * 3, k, [k[-1]] * 3]; M = [np.nan_to_num(BSpline(k, np.eye(len(k) - 4)[i], 3, extrapolate=False)(np.log(X))) for i in range(len(k) - 4)]
    for group in lines:
        q = 0
        for w, a in group:
            o = w * (1 + z); g = np.hypot(o / power(o), o * width / 3e5) / 2.355; q = q + a * np.exp(-0.5 * ((X - o) / g) ** 2)
        M.append(q)
    M = np.array(M).T / e[:, None]; p = np.linalg.lstsq(M, Y / e, rcond=None)[0]; c = ((Y / e - M @ p) ** 2).sum(); n = len(lines); sc = max(c / (len(Y) - M.shape[1]), 1)
    return c, p[-n:], np.sqrt(np.abs(np.diag(np.linalg.pinv(M.T @ M))[-n:]) * sc), len(Y)
HI = [[(0.6563, 1)], [(0.8446, 1), (0.8542, 0.6), (0.8662, 0.4)], [(1.0049, 1)]]; LO = [[(1.8751, 1)], [(1.2818, 1)], [(2.1655, 1)]]
for name, lines, grid, labels in (("H alpha", HI, np.arange(3.7, 3.9, 0.005), ("H alpha", "O I + Ca II", "Pa delta")), ("Pa alpha", LO, np.arange(0.64, 0.73, 0.002), ("Pa alpha", "Pa beta", "Br gamma"))):
    c = [fit(z, lines)[0] for z in grid]; z = grid[int(np.argmin(c))]; c, p, e, n = fit(z, lines)
    print(f"Strong line = {name}: z = {z:.3f}, chi2 = {c:.0f} for {n} points; " + ", ".join(f"{l} {a:.2f} +- {b:.2f} mJy" for l, a, b in zip(labels, p, e)))
gap = 60984.4
for n, m in (("April and May 2025", t < gap), ("since November 2025", t > gap)):
    c, p, e, _ = fit(3.812, HI[:1], m); print(f"H alpha peak, {n}: {p[0]:.2f} +- {e[0]:.2f} mJy")
best = []
for w in np.arange(2.2, 4.97, 0.01):
    if abs(w - 3.16) > 0.15:
        c, p, e, _ = fit(0, [[(3.159, 1)], [(w, 1)]]); best.append((p[1] / e[1], w))
b = max(best); print(f"Free search for a second line: strongest at {b[1]:.2f} micron with {b[0]:.1f} sigma; O I 8446 at z = 3.812 is expected at {0.8446 * 4.812:.2f}")
f22 = 8.363 * 10 ** (-0.4 * 5.444) * 1e-23
for z in (3.812, 0.685):
    d = 2.998e5 / 67.7 * quad(lambda q: 1 / np.sqrt(0.31 * (1 + q) ** 3 + 0.69), 0, z)[0] * (1 + z) * 3.0857e24; print(f"z = {z}: nu L_nu at 22 micron observed = {4 * np.pi * d * d * f22 * 1.357e13:.1e} erg/s")
