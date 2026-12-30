#!/usr/bin/env python3
"""Do the 19 stars vary the same way in images the search did not use? Recomputes repeat_corr of objects.csv. Needs numpy."""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
curves = defaultdict(list)
for r in csv.DictReader(open(HERE / "lightcurves.csv")):
    curves[r["id"], r["images"]].append((float(r["mjd_utc"]), float(r["flux_ujy"])))

low = 1.0
for o in csv.DictReader(open(HERE / "objects.csv")):
    t, f = np.array(sorted(curves[o["id"], "searched"])).T
    u, g = np.array(sorted(curves[o["id"], "unused"])).T
    near = np.abs(t[:, None] - u).min(0) < 10 / 1440  # within 10 minutes of a searched image
    c = np.corrcoef(np.interp(u[near], t, f), g[near])[0, 1]
    assert abs(c - float(o["repeat_corr"])) < 0.005, (o["id"], c)
    low = min(low, c)
    print(f"{o['id']}  {near.sum():3d} unused images  correlation {c:.2f}")
print(f"lowest: {low:.2f}. Of 5,233 ordinary stars of the same images, 0.5% reach 0.80")
