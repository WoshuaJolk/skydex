"""Same phase before and after 2020 for ZTF20aawxqzw. Needs only Python."""
import csv
import math
import os
from statistics import mean, median, stdev
here = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(here, "lightcurve.csv"))) if r["fraction_of_normal"]]
P, E = 182.3, 61533.0  # days, MJD of a mid-eclipse
gaia = [float(r["fraction_of_normal"]) for r in rows if r["source"] == "Gaia"]
print(f"Gaia, October 2014 to January 2020: {len(gaia)} measurements, scatter {100 * stdev(gaia):.1f} percent")
cycles = {}
for r in rows:
    if r["filter"] != "r":
        continue
    t = float(r["mjd"])
    c = round((t - E) / P)
    if abs((t - E) / P - c) < 0.08:
        cycles.setdefault(c, []).append(float(r["fraction_of_normal"]))
old = [x for c in cycles if c < -14 for x in cycles[c]]
print(f"Same phase before 2020: {len(old)} measurements in {len([c for c in cycles if c < -14])} cycles, median {median(old):.2f}, lowest {min(old):.2f}")
for c in sorted(cycles):
    if c >= -14:
        print(f"Cycle {c} (MJD {E + c * P:.0f}): {len(cycles[c])} measurements, lowest {min(cycles[c]):.2f}")
im = list(csv.DictReader(open(os.path.join(here, "images_in_eclipse.csv"))))
w = [float(r["error"]) ** -2 for r in im]
x = sum(a * float(r["fraction_of_normal"]) for a, r in zip(w, im)) / sum(w)
print(f"{len(im)} ZTF images taken during eclipses: {100 * x:.1f} +- {100 * sum(w) ** -0.5:.1f} percent of the normal light")
