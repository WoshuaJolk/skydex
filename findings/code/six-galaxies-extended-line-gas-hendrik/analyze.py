#!/usr/bin/env python3
"""Line excess of six galaxies in broad-band filters, and line fluxes of J0428 in its DESI spectrum. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); LAM = dict(g=482, r=642, i=781, z=917)
for r in csv.DictReader(open(os.path.join(H, "catalog.csv"))):
    b = r["line_filter"]; a, c = {"r": "gi", "i": "rz"}[b]; w = (LAM[b] - LAM[a]) / (LAM[c] - LAM[a])
    F = lambda q: (float(r[q]), float(r["e_" + q]))
    m = F(a)[0] * (1 - w) + F(c)[0] * w; em = np.hypot(F(a)[1] * (1 - w), F(c)[1] * w); x = F(b)[0] - m; e = np.hypot(F(b)[1], em)
    print(f"{r['name']} | {b} | {F(b)[0]:.1f} | {m:.1f} | {x / m:.2f} | {x / e:.0f} | {r['length_arcsec']}")
S = list(csv.DictReader(open(os.path.join(H, "spectrum_j0428.csv")))); Z = 1.349
for n, l, arm in (("[O II] 3727", 3728.8, "B"), ("H-beta", 4862.7, "R"), ("[O III] 4959", 4960.3, "R"), ("[O III] 5007", 5008.2, "R"), ("H-alpha and [N II]", 6564.6, "Z")):
    x, f, i = np.array([[float(s[k]) for k in ("wavelength_a", "flux", "ivar")] for s in S if s["arm"] == arm]).T
    d = abs(x - l * Z); q = (d < 14) & (i > 0); c = (d > 25) & (d < 80) & (i > 0); m = np.median(f[c]); g = np.gradient(x)
    print(f"J0428 {n}: {((f - m) * g)[q].sum():.0f} +- {np.sqrt((g[q] ** 2 / i[q]).sum()):.0f} e-17 erg/s/cm2, rest equivalent width {((f - m) * g)[q].sum() / m / Z:.0f} A")
