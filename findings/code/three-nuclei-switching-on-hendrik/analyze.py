#!/usr/bin/env python3
"""Broad H-alpha flux per epoch, infrared rise and Euclid line significance. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); c = 299792
S = {}
for r in rd("halpha_spectra.csv"): S.setdefault((r["object"], r["year"], r["survey"], float(r["redshift"])), []).append([float(r[k]) for k in ("wavelength_A", "flux", "ivar")])
for (o, y, s, z), v in S.items():
    x, f, iv = np.array(v).T; x = x / (1 + z); u = (x / 6564.6 - 1) * c
    q = (abs(u) < 6000) & (iv > 0); k = (abs(u) > 7000) & (abs(u) < 10500) & (iv > 0)
    for a in (0, -673, 943): q &= abs(u - a) > 450   # skip narrow H-alpha and [N II]
    m = f - np.polyval(np.polyfit(u[k], f[k], 1), u); d = np.gradient(x)
    print(f"{o} {y} {s}: broad H-alpha {(m * d)[q].sum():.0f} +- {np.sqrt((d[q] ** 2 / iv[q]).sum()):.0f} (1e-17 erg/s/cm2)")
W = rd("wise_at2024wyz.csv")
for b in ("W1", "W2"):
    y, f, e = np.array([[float(r[k]) for k in ("year", "flux_ujy", "err_ujy")] for r in W if r["band"] == b]).T
    q = y < 2017.8; p = y > 2023.8; m0, m1 = np.average(f[q], weights=e[q] ** -2.), np.average(f[p], weights=e[p] ** -2.)
    print(f"AT 2024wyz {b}: {m0:.0f} microjansky in 2010 to 2017, {m1:.0f} in 2024, factor {m1 / m0:.1f}")
w, f, v = np.array([[float(r[k]) for k in ("wavelength_micron", "flux", "variance")] for r in rd("euclid_spectrum_at2024wyz.csv")]).T
for n, l in (("O I 0.845", .8446), ("Pa 9 0.923", .9229), ("Pa delta 1.005", 1.0049), ("He I 1.083", 1.0833)):
    l *= 1.706; t = abs(w - l) < .05; g = l * 4500 / c / 2.355; u = (w[t] - l) / .05
    M = np.c_[np.exp(-.5 * ((w[t] - l) / g) ** 2), np.ones(t.sum()), u, u * u] / v[t][:, None] ** .5; y = f[t] / v[t] ** .5
    p, *_ = np.linalg.lstsq(M, y, rcond=None); r = max(1, ((y - M @ p) ** 2).sum() / (t.sum() - 4)); print(f"AT 2024wyz {n} micron at z = 0.706: {p[0] / (np.linalg.inv(M.T @ M)[0, 0] * r) ** .5:.1f} sigma")
r = rd("ztf_alerts_j1434.csv"); m = [float(x["mjd"]) for x in r]; print(f"J1434+4634: {len(r)} ZTF alerts from {2000 + (min(m) - 51544.5) / 365.25:.1f} to {2000 + (max(m) - 51544.5) / 365.25:.1f}")
