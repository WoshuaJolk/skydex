#!/usr/bin/env python3
"""Brightening limit and fit of the emission line. Needs numpy and scipy."""
import csv, os
import numpy as np
from scipy.optimize import curve_fit
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
p = {r["image"]: (float(r["flux_uJy"]), float(r["err_uJy"])) for r in rd("photometry.csv")}
lim = max(p["DES r"][0], 0) + 3 * p["DES r"][1]
print(f"DES r below {lim:.2f} uJy (3 sigma), Euclid VIS {p['Euclid VIS'][0]:.1f} uJy: at least {p['Euclid VIS'][0] / lim:.0f} times brighter, {2.5 * np.log10(p['Euclid VIS'][0] / lim):.1f} mag")
w, f, v = np.array([[float(r[k]) for k in ("wavelength_A", "flux_1e-16", "variance")] for r in rd("spectrum.csv")]).T
q = (w > 14300) & (w < 16200); x = (w[q] - 15150) / 1000
g = lambda x, a, m, s, c0, c1, c2: a * np.exp(-0.5 * ((x - m) / s) ** 2) + c0 + c1 * x + c2 * x * x
b, c = curve_fit(g, x, f[q], p0=[np.ptp(f[q]) / 3, 0, 0.1, np.median(f[q]), 0, 0], sigma=np.sqrt(v[q])); e = np.sqrt(np.diag(c))
m, s = 15150 + 1000 * b[1], 1000 * abs(b[2]); fw = 2.3548 * s; con = g(b[1], 0, *b[1:])
print(f"line at {m:.0f} +- {1000 * e[1]:.0f} A, height {b[0] / e[0]:.1f} sigma, FWHM {fw:.0f} A = {fw / m * 299792:.0f} km/s, observed equivalent width {b[0] * s * 2.5066 / con:.0f} A")
for n, l in (("H-alpha", 6564.6), ("H-beta", 4862.7), ("Paschen-beta", 12821.6), ("He I 10833", 10833)): print(f"if {n}: z = {m / l - 1:.3f}")
