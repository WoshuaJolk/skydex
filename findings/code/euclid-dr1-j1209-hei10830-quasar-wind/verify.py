#!/usr/bin/env python3
"""Recompute the numbers quoted for J1209+6924 from the CSV files in this folder.

Run:  python3 verify.py        (needs numpy only)
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C = 299792.458          # km/s
LINE = 10833.3          # He I* triplet, vacuum, Angstrom
TROUGH = (-4300.0, -600.0)   # km/s, window for the direct equivalent widths


def read(name):
    with open(HERE / name, newline="") as fh:
        return list(csv.DictReader(fh))


def num(rows, key):
    return np.array([float(r[key]) if r[key] != "" else np.nan for r in rows])


# 1. Each exposure on its own ------------------------------------------------
rows = read("spectrum_exposures.csv")
width = LINE * (TROUGH[1] - TROUGH[0]) / C
print("1. Equivalent width in each exposure (rest frame, -4,300 to -600 km/s)")
for n in "1234":
    r = [x for x in rows if x["exposure"] == n]
    v, y, e = num(r, "velocity_kms"), num(r, "flux_norm"), num(r, "flux_norm_err")
    inside = (v > TROUGH[0]) & (v < TROUGH[1])
    m = inside & (num(r, "good") == 1)
    ew, err = np.mean(1 - y[m]) * width, np.sqrt(np.sum(e[m] ** 2)) / m.sum() * width
    print(f"   exposure {n}  {r[0]['grism']}  tilt {r[0]['tilt_deg']:>2}  "
          f"{m.sum():2d}/{inside.sum()} pixels  EW = {ew:.1f} +- {err:.1f} A")

# 2. Average of the four exposures -------------------------------------------
r = read("spectrum_combined.csv")
w, v, y, e = (num(r, k) for k in ("wavelength_rest_A", "velocity_kms", "all", "all_err"))
side = ((w > 10200) & (w < 10440)) | ((w > 11060) & (w < 11400))
line = np.polyfit(w[side] - LINE, y[side], 1, w=1 / e[side])
norm = y / np.polyval(line, w - LINE)
m = (v > TROUGH[0]) & (v < TROUGH[1])
depth = 1 - norm
print("\n2. Average of all four exposures, straight-line continuum")
print(f"   EW = {depth[m].mean() * width:.1f} A,  deepest point {depth[m].max():.2f} "
      f"at {v[m][np.argmax(depth[m])]:.0f} km/s")
edge = np.flatnonzero(m & (depth > 0.10))
print(f"   more than 10% deep from {v[edge[0]]:.0f} to {v[edge[-1]]:.0f} km/s")
for a in ("RGS000", "RGS180"):
    q = num(r, a) / np.polyval(line, w - LINE)
    print(f"   {a} alone: EW = {np.nanmean(1 - q[m]) * width:.1f} A, deepest {np.nanmax(1 - q[m]):.2f}")

# 3. The same detector wavelengths in other objects --------------------------
r = read("control_window.csv")
obj, d = num(r, "object").astype(int), num(r, "deficit")
q, c = d[obj == 0], d[obj > 0]
o = obj[obj > 0]
repeat = [c[o == k].min() for k in np.unique(o) if (o == k).sum() >= 2]
print("\n3. Missing light at 15,720-15,910 A observed")
print("   J1209+6924:", ", ".join(f"{100 * x:.1f}%" for x in q))
err = num(r, "deficit_err")[obj > 0]
wt = 1 / (err ** 2 + 0.02 ** 2)
print(f"   controls: {len(c)} exposures of {len(np.unique(o))} objects; "
      f"weighted mean {100 * np.sum(wt * c) / wt.sum():.1f}%, median {100 * np.median(c):.1f}%, "
      f"99th percentile {100 * np.percentile(c, 99):.1f}%")
print(f"   single control exposures at least as deep as the quasar's shallowest: {(c >= q.min()).sum()}")
for k in np.unique(o[c >= q.min()]):
    print("      object", k, "all its exposures:", ", ".join(f"{100 * x:.1f}%" for x in c[o == k]))
print(f"   weakest exposure per object, {len(repeat)} objects seen at least twice: "
      f"largest {100 * max(repeat):.1f}%  (quasar {100 * q.min():.1f}%)")
same = np.array([x["detector"] == "22" for x in r]) & (obj > 0)
print(f"   same detector: {same.sum()} exposures, mean {100 * d[same].mean():.1f}%, largest {100 * d[same].max():.1f}%")
