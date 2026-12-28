#!/usr/bin/env python3
"""Circular orbit fit to the DESI velocities and minimum mass of the unseen companion. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); V = list(csv.DictReader(open(os.path.join(H, "velocities.csv"))))
for c in csv.DictReader(open(os.path.join(H, "catalog.csv"))):
    t, v, e = np.array([[float(r[k]) for k in ("mjd_mid", "velocity_km_s", "err_km_s")] for r in V if r["object"] == c["object"]]).T
    best = None
    for P in float(c["period_days"]) * np.linspace(.99, 1.01, 20001):
        x = 2 * np.pi * (t - t.mean()) / P; M = np.c_[np.cos(x), np.sin(x), np.ones(len(t))] / e[:, None]
        s = np.linalg.lstsq(M, v / e, rcond=None)[0]; chi = ((M @ s - v / e) ** 2).sum()
        if best is None or chi < best[0]: best = chi, P, s, np.linalg.inv(M.T @ M)
    chi, P, s, cov = best; K = np.hypot(s[0], s[1]); f = 1.0361e-7 * K ** 3 * P; m1 = float(c["star_mass_msun"]); lo, hi = .01, 9.
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if m ** 3 / (m1 + m) ** 2 < f else (lo, m)
    print(f"{c['object']}: {len(t)} exposures, period {P:.5f} d ({24 * P:.2f} h), K {K:.1f} +- {cov[0, 0] ** .5:.1f} km/s, chi-square {chi:.1f}, mass function {f:.3f}, companion at least {lo:.2f} solar masses for a {m1} solar mass star")
