#!/usr/bin/env python3
"""Blind period search for total eclipses, with random night shifts as a test. Needs numpy. Takes a few minutes."""
import csv, math, os
import numpy as np
r = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photometry.csv"))))
t, F, S = (np.array([float(x[k]) for x in r]) for k in ("bjd_tdb_minus_2400000_5", "relative_flux", "relative_err"))
g = S < 0.35; t, F, S = t[g], F[g], np.hypot(S[g], 0.04)
N = lambda m: np.exp(-0.5 * ((F - m) / S) ** 2) / S / math.sqrt(2 * math.pi)
U = np.where((F > -0.6) & (F < 1.6), 1 / 2.2, 0.02)
P01 = np.array([0.5 * (math.erf(a / s / 1.4142) - math.erf((a - 1) / s / 1.4142)) for a, s in zip(F, S)])
# log likelihood ratio per point: eclipsed (allowing partial phases) against normal, both with outliers
D = np.log((0.75 * N(0) + 0.23 * P01 + 0.02 * U) / (0.985 * N(1) + 0.004 * N(0) + 0.011 * U))
PG = 1 / np.arange(1 / 0.35, 1 / 0.035, 0.00012)
def best(tt):
    m = (0, 0)
    for P in PG:
        nb = max(4, int(P / (80 / 86400) * 4)); a = np.bincount((((tt / P) % 1) * nb).astype(int) % nb, D, nb)
        a = np.concatenate([a, a[:3]]); s = (a[:-3] + a[1:-2] + a[2:-1] + a[3:]).max()
        if s > m[0]: m = (s, P)
    return m
s, P = best(t)
print(f"best period {P * 1440:.2f} minutes, score {s:.1f} ({len(t)} measurements, {len(PG)} trial periods)")
n = np.floor(t); un = np.unique(n); q = []
for k in range(24):
    g = np.random.default_rng(k); sh = {x: g.uniform(0, 0.35) for x in un}; q.append(best(t + np.array([sh[x] for x in n]))[0])
print(f"24 tests with randomly shifted nights: median score {np.median(q):.1f}, highest {max(q):.1f}")
ph = ((t - 61090.21712) / P + 0.5) % 1 - 0.5; m = ph * P * 86400; f = t < 61200
for a, c in ((0, 35), (35, 65), (65, 95), (95, 300)):
    v = f & (abs(m) >= a) & (abs(m) < c); w = 1 / S[v] ** 2
    print(f"{a} to {c} seconds from mid-eclipse: relative flux {(F[v] * w).sum() / w.sum():.2f} +- {w.sum() ** -0.5:.2f} (n={int(v.sum())})")
