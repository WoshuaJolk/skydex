#!/usr/bin/env python3
"""Outburst size from NEOWISE and SPHEREx, with three constant control stars. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
n = rd("neowise.csv"); t = np.array([float(x["mjd"]) for x in n]); f = 171787 * 10 ** (-0.4 * np.array([float(x["w2_mag"]) for x in n]))
yr = 2014 + (t - 56658) / 365.25
q = np.median(f[yr < 2017]); last = np.median(f[yr > 2024.4])
print(f"NEOWISE 4.6 micron: {q:.1f} mJy in 2014 to 2016 (n={int((yr < 2017).sum())}), {last:.1f} mJy in July 2024 (n={int((yr > 2024.4).sum())}), ratio {last / q:.1f}")
s = rd("spherex_photometry.csv"); W2 = {x["object"]: 171787 * 10 ** (-0.4 * float(x["allwise_w2_mag"])) for x in rd("controls.csv")}
for o in ("target", "control_1", "control_2", "control_3"):
    r = []
    for a, b in ((60870, 60900), (61070, 61130)):
        v = np.array([float(x["flux_mjy"]) for x in s if x["object"] == o and a < float(x["mjd"]) < b and 4.3 < float(x["wavelength_um"]) < 4.9])
        r.append((np.median(v), 1.25 * 1.48 * np.median(abs(v - np.median(v))) / len(v) ** 0.5, len(v)))
    ref = f"NEOWISE 2014 to 2016 {q:.1f} mJy, ratios {r[0][0] / q:.0f} and {r[1][0] / q:.0f}" if o == "target" else f"AllWISE 2010 {W2[o]:.0f} mJy"
    print(f"SPHEREx 4.3 to 4.9 micron, {o}: {r[0][0]:.0f} +- {r[0][1]:.0f} mJy in July and August 2025 (n={r[0][2]}), {r[1][0]:.0f} +- {r[1][1]:.0f} mJy in February 2026 (n={r[1][2]}); {ref}")
v = np.array([float(x["flux_mjy"]) for x in s if x["object"] == "target" and float(x["mjd"]) > 61070 and 2.05 < float(x["wavelength_um"]) < 2.3])
print(f"SPHEREx 2.05 to 2.3 micron, February 2026: {np.median(v):.0f} mJy (n={len(v)}), VVV Ks = 13.84 is {666.7e3 * 10 ** (-0.4 * 13.837):.2f} mJy, ratio {np.median(v) / (666.7e3 * 10 ** (-0.4 * 13.837)):.0f}")
