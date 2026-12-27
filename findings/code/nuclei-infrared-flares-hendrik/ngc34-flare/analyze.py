#!/usr/bin/env python3
# Infrared flux of the nucleus of NGC 34 in NEOWISE and SPHEREx. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
n = rd("neowise.csv"); t = np.array([float(x["mjd"]) for x in n]); new = t > 60400
for k, z, l in (("w1_mag", 309540, "3.4"), ("w2_mag", 171787, "4.6")):
    f = z * 10 ** (-0.4 * np.array([float(x[k]) for x in n])); e = np.floor((t - 56600) / 182.6)
    q = np.array([np.median(f[e == i]) for i in np.unique(e[~new])])
    print(f"NEOWISE {l} micron: {q.mean():.1f} mJy in {len(q)} visits from 2013 to 2023, scatter {100 * q.std() / q.mean():.1f} percent; June 2024: {np.median(f[new]):.1f} mJy, lowest {f[new].min():.1f}, highest {f[new].max():.1f} (n={int(new.sum())}), ratio {np.median(f[new]) / q.mean():.2f}")
    if k == "w2_mag": base = q.mean()
s = rd("spherex_photometry.csv")
for o in ("target", "control_1"):
    r = []
    for a, b in ((60830, 60880), (61000, 61040)):
        v = np.array([float(x["flux_mjy"]) for x in s if x["object"] == o and a < float(x["mjd"]) < b and 4.3 < float(x["wavelength_um"]) < 4.9])
        r.append(f"{np.median(v):.1f} +- {1.25 * v.std() / len(v) ** 0.5:.1f} mJy (n={len(v)})"); m = np.median(v)
    print(f"SPHEREx 4.3 to 4.9 micron, {o}: {r[0]} in mid 2025, {r[1]} in December 2025")
    if o == "target": last = m
d = 84e6 * 3.086e18
for l, x in (("June 2024", np.median(f[new]) - base), ("December 2025", last - base)): print(f"Added light at 4.6 micron, {l}: {4 * np.pi * d ** 2 * x * 1e-26 * 2.998e14 / 4.6:.1e} erg/s at 84 Mpc")
