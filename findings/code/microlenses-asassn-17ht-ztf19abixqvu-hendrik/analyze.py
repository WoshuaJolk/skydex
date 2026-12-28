#!/usr/bin/env python3
# ASASSN-17ht: single lens fit to Gaia. ZTF19abixqvu: size of the two jumps and color. Needs numpy and scipy.
import csv, os
import numpy as np
from scipy.optimize import least_squares
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
P = R("asassn-17ht_gaia.csv"); t = np.array([float(r["jd"]) for r in P]); g = np.array([float(r["g_mag"]) for r in P]); b = np.median(g[g > 16.9]); F = 10 ** (-.4 * (g - b)); e = np.hypot(F / np.array([float(r["flux_over_error"]) for r in P]), .01 * F)
A = lambda p: (lambda u2: (u2 + 2) / np.sqrt(u2 * (u2 + 4)))(np.exp(2 * p[1]) + ((t - p[0]) / np.exp(p[2])) ** 2)
r = min((least_squares(lambda p: (A(p) - F) / e, [t[F.argmax()] + d, np.log(.05), np.log(30)]) for d in (-3, 0, 3)), key=lambda r: r.cost); c = np.array([float(q["bp_mag"]) - float(q["rp_mag"]) if q["bp_mag"] and q["rp_mag"] else np.nan for q in P]); hi = g < b - .4
print(f"ASASSN-17ht: quiet G {b:.2f}, brightest {g.min():.2f} ({F.max():.0f} times brighter), single lens chi2 {2 * r.cost:.0f} for {len(t)} points, constant star {(((F - 1) / e) ** 2).sum():.0f}, Einstein time {np.exp(r.x[2]):.0f} days; color {np.nanmedian(c[hi]):.2f} while bright, {np.nanmedian(c[~hi]):.2f} otherwise")
Z = [(q["band"], float(q["mjd"]), float(q["mag"])) for q in R("ztf19abixqvu_ztf.csv")]; m = lambda f, a, z: np.median([v for k, x, v in Z if k == f and a <= x < z]); n = lambda f, a: m(f, a, a + 1)
print(f"ZTF19abixqvu: quiet r {m('r', 58800, 62000):.2f}; night before first jump r {n('r', 58710):.2f}, next night {n('r', 58711):.2f}; trough r {m('r', 58724, 58728):.2f}; night before the drop {n('r', 58732):.2f}, next night {n('r', 58733):.2f}")
print(f"  g-r: quiet {m('g', 58800, 62000) - m('r', 58800, 62000):.2f}, between the jumps {m('g', 58714, 58728) - m('r', 58714, 58728):.2f}")
