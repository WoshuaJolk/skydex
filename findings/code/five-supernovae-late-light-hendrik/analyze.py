#!/usr/bin/env python3
"""Outbursts in the ZTF alerts, infrared rise and late H-alpha lines. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
A = rd("ztf_alerts.csv")
for name, split in (("SN 2024ugv", 60850), ("SN 2021aghp", 59900), ("SN 2023alo", 60600)):
    for part, lo, hi in (("first outburst", 0, split), ("second outburst", split, 99999)):
        for b in "gr":
            v = [(float(r["mag"]), float(r["err"]), float(r["mjd"])) for r in A if r["name"] == name and r["band"] == b and lo < float(r["mjd"]) <= hi]
            if v: m = min(v); print(f"{name} {part} {b}: {len(v)} detections, MJD {min(x[2] for x in v):.0f} to {max(x[2] for x in v):.0f}, brightest {m[0]:.2f} +- {m[1]:.2f} on MJD {m[2]:.0f}")
w = rd("neowise_sn2021aghp.csv")
for b, l in (("w1", "3.4"), ("w2", "4.6")):
    q = np.mean([float(r[b + "_relative"]) for r in w if float(r["year"]) < 2022.5]); print(f"SN 2021aghp {l} micron: {float(w[-1][b + '_relative']) / q:.2f} times the level before 2022.5 in {float(w[-1]['year']):.1f}")
Z = {r["name"]: float(r["redshift"]) for r in rd("catalog.csv")}
for name in ("AT 2019lkw", "SN 2019wky"):
    x, f, iv = np.array([[float(r[k]) for k in ("wavelength_A", "flux", "ivar")] for r in rd("halpha.csv") if r["name"] == name]).T
    v = (x / (6564.6 * (1 + Z[name])) - 1) * 299792.458; c = (abs(v) > 8500) & (iv > 0); q = (abs(v) < 7000) & (iv > 0)
    m = f - np.polyval(np.polyfit(v[c], f[c], 1), v); d = np.gradient(x); F = (m * d)[q].sum(); e = np.sqrt((d[q] ** 2 / iv[q]).sum())
    s = np.convolve(m, np.ones(9) / 9, "same"); h = v[(abs(v) < 7000) & (s > np.percentile(s[q], 95) / 2)]
    print(f"{name} H-alpha: flux {F:.0f} +- {e:.0f} (1e-17 erg/s/cm2), above half maximum from {h.min():.0f} to {h.max():.0f} km/s")
