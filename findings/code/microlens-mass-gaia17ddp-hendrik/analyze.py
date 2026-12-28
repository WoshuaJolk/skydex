#!/usr/bin/env python3
# Gaia17ddp: light curve fit with parallax, then a test of the shift on the sky for several models of the extra light. Needs numpy and scipy.
import csv, os
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
RA, DE, REF = np.radians(293.58518), np.radians(28.20140), 2458095.
def sun(jd):
    # position of the Sun seen from Gaia in au, low precision almanac formula
    n = jd - 2451545.; g = np.radians(357.528 + .9856003 * n); L = np.radians(280.460 + .9856474 * n + 1.915 * np.sin(g) + .02 * np.sin(2 * g)); e = np.radians(23.4393)
    r = 1.01 * (1.00014 - .01671 * np.cos(g) - .00014 * np.cos(2 * g)); return np.c_[r * np.cos(L), r * np.sin(L) * np.cos(e), r * np.sin(L) * np.sin(e)]
def offsets(jd):
    p = lambda x: np.c_[sun(x) @ [-np.sin(DE) * np.cos(RA), -np.sin(DE) * np.sin(RA), np.cos(DE)], sun(x) @ [-np.sin(RA), np.cos(RA), 0]]
    v = (p(np.array([REF + 1.])) - p(np.array([REF - 1.]))) / 2; return (p(jd) - p(np.array([REF])) - v * (jd - REF)[:, None]).T
P = R("gaia_photometry.csv"); t = np.array([float(r["jd"]) for r in P]); F = 10 ** (-.4 * (np.array([float(r["g_mag"]) for r in P]) - 17.125)); e = np.hypot(F / np.array([float(r["flux_over_error"]) for r in P]), .002 * F)
A = R("gaia_astrometry.csv"); T, ps, pf, y, er = (np.array([float(r[k]) for r in A]) for k in ("jd", "scan_angle_rad", "parallax_factor_al", "centroid_al_mas", "err_mas")); er = np.hypot(er, .1)
OP, OA = offsets(t), offsets(T); amp = lambda u2: (u2 + 2) / np.sqrt(u2 * (u2 + 4)); sn, cs, yr = np.sin(ps), np.cos(ps), (T - REF) / 365.25
def track(p, x, o): return (x - p[0]) / np.exp(p[1]) + p[3] * o[0] + p[4] * o[1], p[2] - p[3] * o[1] + p[4] * o[0]
def light(p):
    a, b = track(p, t, OP); X = np.c_[amp(a * a + b * b) - 1, np.ones(len(t))] / e[:, None]; c = np.linalg.lstsq(X, F / e, rcond=None)[0]; return X @ c - F / e, c[0] / c[1]
def shift(p, fs, model, dt=0):
    a, b = track(p, T - dt, offsets(T - dt) if dt else OA); q = np.hypot(p[3], p[4]); n, m = (a * p[3] + b * p[4]) / q, (a * p[4] - b * p[3]) / q; u2 = a * a + b * b; w = fs * amp(u2) / (fs * amp(u2) + 1 - fs); al = lambda i, j: i * cs + j * sn
    if model == "extra light at the source": return [al(-n / (u2 + 2) * w, -m / (u2 + 2) * w)]
    if model == "extra light at the lens": return [al(*(-v / (u2 + 2) * w + (1 - w) * v - (1 - fs) * v for v in (n, m)))]
    return [(w - fs) * sn, (w - fs) * cs]
def fit(cols):
    M = np.column_stack([sn, cs, yr * sn, yr * cs, pf] + cols) / er[:, None]; x = np.linalg.lstsq(M, y / er, rcond=None)[0]; return x, ((M @ x - y / er) ** 2).sum(), np.linalg.inv(M.T @ M)
for sign in (1, -1):
    r = min((least_squares(lambda p: light(p)[0], [REF, np.log(te), sign * .11, 0, .15], x_scale=[1, .05, .01, .1, .1]) for te in (70, 95)), key=lambda r: r.cost); p = r.x; fs = min(light(p)[1], 1); s = np.linalg.inv(r.jac.T @ r.jac); q = np.hypot(p[3], p[4]); sq = (p[3:] @ s[3:, 3:] @ p[3:]) ** .5 / q
    print(f"u0 {'positive' if sign > 0 else 'negative'}: Einstein time {np.exp(p[1]):.0f} +- {np.exp(p[1]) * s[1, 1] ** .5:.0f} days, parallax {q:.3f} +- {sq:.3f}, lensed star gives {100 * fs:.0f} percent of the light, light curve chi2 {2 * r.cost:.0f} for {len(t)} points")
    print(f"  star without lens: chi2 {fit([])[1]:.0f} for {len(y)} transits")
    for m in ("extra light at the source", "extra light at the lens"):
        x, c, V = fit(shift(p, fs, m)); print(f"  lens, {m}: chi2 {c:.0f}, Einstein radius {x[5]:.1f} +- {V[5, 5] ** .5:.1f} mas, mass {x[5] / 8.144 / q:.1f} solar masses")
    print(f"  no lens shift, only a fixed offset between star and extra light: chi2 {fit(shift(p, fs, 'offset'))[1]:.0f}; with lens and offset {fit(shift(p, fs, 'extra light at the source') + shift(p, fs, 'offset'))[1]:.0f}")
    print("  gain in chi2 if the lens pattern is moved in time: " + ", ".join(f"{d:+d} d {fit([])[1] - fit(shift(p, fs, 'extra light at the source', d))[1]:.0f}" for d in (-600, -300, 0, 300, 500, 900)))
