#!/usr/bin/env python3
# Outburst in Gaia and SkyMapper. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n)))); yr = lambda m: 2000 + (float(m) - 51544.5) / 365.25
G, K = R("gaia.csv"), R("skymapper.csv")
for c in ("g_mag", "bp_mag", "rp_mag"):
    v = [(yr(r["mjd"]), float(r[c])) for r in G if r[c]]; f = lambda a, b: median(m for y, m in v if a <= y < b)
    print(f"Gaia {c[:-4]}: {f(2014, 2018.7):.2f} before September 2018, {f(2018.7, 2018.9):.2f} in October 2018, {f(2019, 2019.4):.2f} in early 2019, {f(2019.5, 2020.1):.2f} in late 2019")
for b in "uvgriz":
    v = [(yr(r["mjd"]), float(r["flux"])) for r in K if r["band"] == b]; q = [x for y, x in v if y < 2018.7]
    unit = "April 2019 = 1" if b in "uv" else "before = 1"
    print(f"SkyMapper {b} ({unit}): before {median(q):.2f} ({len(q)} images); after: " + ", ".join(f"{y:.2f}: {x:.2f}" for y, x in v if y > 2018.7))
