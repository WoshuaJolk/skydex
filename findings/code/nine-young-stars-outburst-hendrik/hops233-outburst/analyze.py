#!/usr/bin/env python3
# Infrared rise of HOPS 233 in NEOWISE and SPHEREx, with three neighbors as controls. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
n = rd("neowise.csv"); t = np.array([float(x["mjd"]) for x in n]); f = 171787 * 10 ** (-0.4 * np.array([float(x["w2_mag"]) for x in n]))
e = np.floor((t - 56650) / 182.6); q = [(t[e == i].mean(), np.median(f[e == i]), int((e == i).sum())) for i in np.unique(e)]
old = np.array([x[1] for x in q if x[0] < 59900])
print(f"NEOWISE 4.6 micron, 2014 to 2022: {len(old)} visits, {old.min():.2f} to {old.max():.2f} mJy, mean {old.mean():.2f}")
for x in q:
    if x[0] >= 59900: print(f"NEOWISE 4.6 micron, {2000 + (x[0] - 51544.5) / 365.25:.1f}: {x[1]:.2f} mJy (n={x[2]})")
s = rd("spherex_photometry.csv")
def g(o, a, b, l, h):
    v = np.array([float(x["flux_mjy"]) for x in s if x["object"] == o and a < float(x["mjd"]) < b and l < float(x["wavelength_um"]) < h])
    return (np.median(v), 1.25 * v.std() / len(v) ** 0.5, len(v)) if len(v) else None
for o in ("target", "bright_neighbor", "control_1", "control_2"):
    for l, h in ((1.6, 1.8), (2.05, 2.3), (4.3, 4.9)):
        a, b = g(o, 60920, 60965, l, h), g(o, 61095, 61125, l, h)
        if a and b: print(f"SPHEREx {l} to {h} micron, {o}: {a[0]:.2f} +- {a[1]:.2f} mJy in September and October 2025 (n={a[2]}), {b[0]:.2f} +- {b[1]:.2f} mJy in March 2026 (n={b[2]}), ratio {b[0] / a[0]:.2f}")
b = g("target", 61095, 61125, 4.3, 4.9); print(f"March 2026 against the 2014 to 2022 mean at 4.6 micron: factor {b[0] / old.mean():.0f}")
