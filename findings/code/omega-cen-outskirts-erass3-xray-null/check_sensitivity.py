#!/usr/bin/env python3
"""Sensitivity of eRASS:3 around omega Centauri, for each ring of the search. Python alone; no network.

Reads xray_sources.csv: distance from the cluster centre and five columns of the eRASS:3 main catalogue.
For a typical background of about 3 counts, chance gives 10 or more counts about once in 400 to 700 tries
(3 sigma is once in 740), so a source needs 10 counts in the aperture. The aperture holds 75 percent of a source's light, so the limit is divided by 0.75.
"""
import csv, math, os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
R = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(HERE, "xray_sources.csv"), encoding="utf-8"))]
SPHERE = 4 * math.pi * (5490 * 3.0857e18) ** 2                  # cm2, for 5.49 kpc
FLUX = median(r["ml_flux_erg_s_cm2"] / r["ml_rate_ct_s"] for r in R)     # flux of one count per second
INSIDE, n = 0.75, 10


def chance(n, b):                     # probability of n or more counts from a background of b
    return sum(math.exp(-b) * b ** k / math.factorial(k) for k in range(n, n + 60))


print("ring (arcmin), background counts, counts needed (chance), limit in the aperture, limit for the whole source, faintest source listed, sources below the limit")
for lo, hi in ((0, 10), (10, 20), (20, 35), (35, 48), (48, 90), (10, 48)):
    ring = [r for r in R if lo <= r["radius_arcmin"] < hi]
    b, t = median(r["ape_bkg_ct"] for r in ring), median(r["ape_exp_s"] for r in ring)
    part = SPHERE * FLUX * (n - b) / t; lx = [SPHERE * r["ml_flux_erg_s_cm2"] for r in ring]
    print(f"{lo}-{hi}: {b:.2f}, {n} ({100 * chance(n, b):.2f}%), {part:.2e}, {part / INSIDE:.2e}, {min(lx):.2e}, {sum(x < part / INSIDE for x in lx)} of {len(lx)}")
bright = [r for r in R if r["ml_rate_ct_s"] * r["ape_exp_s"] > 50]
print(f"check of the aperture: {median((r['ape_cts'] - r['ape_bkg_ct']) / r['ape_exp_s'] / r['ml_rate_ct_s'] for r in bright):.2f} of the light of {len(bright)} bright sources is inside it")
