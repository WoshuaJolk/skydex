#!/usr/bin/env python3
# Median brightness of both stars before, during and after the 2026 changes. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
Z = R("ztf.csv")
def show(star, spans):
    print(star)
    for name, a, b in spans:
        for band in "gri":
            q = [r for r in Z if r["star"] == star and r["band"] == band and a <= float(r["mjd"]) < b]
            m = [float(r["mag"]) if r["mag"] else 99 for r in q]
            if not m: continue
            v = median(m); print(f"  {name}, {band}: {len(m)} points, median {'not detected' if v > 22 else f'{v:.2f}'}, brightest {min(m):.2f}")
show("ZTF18acrvqud", (("quiet, until January 2026", 58000, 61070), ("outburst, February and March 2026", 61085, 61140), ("late September and October 2026", 61300, 61345), ("December 2026", 61375, 61410)))
show("ZTF19abzzdpy", (("2021 to 2025", 59300, 61030), ("since 28 December 2025", 61030, 61250)))
G = [float(r["g_mag"]) for r in R("gaia.csv")]
print(f"Gaia G of ZTF19abzzdpy: median {median(G):.2f}, last five {median(G[-5:]):.2f}")
S = R("spherex.csv"); f = lambda a, b, lo, hi: median(float(r["flux_mjy"]) for r in S if a <= float(r["mjd"]) < b and lo <= float(r["wavelength_um"]) < hi)
for lo, hi in ((.75, 1.1), (1.6, 2.4), (3.8, 5.0)):
    p, q = f(60900, 61050, lo, hi), f(61050, 61200, lo, hi); print(f"SPHEREx ZTF18acrvqud {lo}-{hi} um: autumn 2025 {p:.2f} mJy, late March 2026 {q:.2f} mJy, ratio {q / p:.1f}")
