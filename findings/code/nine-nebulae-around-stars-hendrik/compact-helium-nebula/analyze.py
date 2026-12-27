#!/usr/bin/env python3
# Strength of the helium line at 1.083 microns against its surroundings, for each SPHEREx pass. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); S = list(csv.DictReader(open(os.path.join(H, "spherex.csv"))))
for o in ("target", "comparison1", "comparison2"):
    for name, a, b in (("first pass", 0, 60950), ("second pass", 60950, 70000)):
        q = [(float(r["wavelength_um"]), float(r["flux_mjy"]), float(r["err_mjy"])) for r in S if r["object"] == o and a <= float(r["mjd"]) < b]
        on = [r for r in q if 1.070 < r[0] < 1.096]; off = [r[1] for r in q if .98 < r[0] < 1.05 or 1.12 < r[0] < 1.2]
        if not on or not off: continue
        p = max(on); p = max(on, key=lambda r: r[1])
        print(f"{o}, {name}: strongest point at helium {p[1]:.2f} +- {p[2]:.2f} mJy, median beside it {median(off):.2f} mJy ({len(on)} and {len(off)} points)")
t = [(float(r["wavelength_um"]), float(r["flux_mjy"])) for r in S if r["object"] == "target"]
m = lambda a, b: median(f for w, f in t if a < w < b)
print(f"target continuum: {m(.98, 1.05):.2f} mJy at 1.0, {m(2.2, 2.4):.2f} at 2.3, {m(3.7, 3.95):.2f} at 3.8, {m(4.6, 5):.2f} at 4.8 microns; dust band at 3.3 microns {m(3.25, 3.34):.2f} mJy")
