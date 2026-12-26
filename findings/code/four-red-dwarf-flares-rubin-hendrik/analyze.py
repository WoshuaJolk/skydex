#!/usr/bin/env python3
# Flare amplitudes of four red dwarfs in Rubin alerts. Standard library only.
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "flares.csv"))))
for n in ("L1", "L2", "L3", "L4"):
    r = [x for x in R if x["star"] == n]; t0 = float(r[0]["mjd_tai"])
    for x in r:
        m = 31.4 - 2.5 * math.log10(float(x["flux_njy"])); d = float(x["quiet_mag"]) - m
        print(f"{n} +{(float(x['mjd_tai']) - t0) * 1440:.1f} min {x['band']} = {m:.2f}, quiet {float(x['quiet_mag']):.2f}, brighter by {d:.1f} mag, factor {10 ** (0.4 * d):.0f}")
