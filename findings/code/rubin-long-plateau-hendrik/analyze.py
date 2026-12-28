#!/usr/bin/env python3
# Brightness in June/July compared with October to December 2026, per band. Standard library only.
import csv, os
from math import log10
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, "rubin.csv"))))
def mean(v):
    w = [1 / float(r["flux_err_njy"]) ** 2 for r in v]; return sum(a * float(r["flux_njy"]) for a, r in zip(w, v)) / sum(w), sum(w) ** -.5
for o in ("J0403", "J0401"):
    d = [r for r in R if r["object"] == o]; t = [float(r["mjd_tai"]) for r in d]
    print(f"{o}: {len(d)} measurements, MJD {min(t):.1f} to {max(t):.1f}")
    for b in "griz":
        a = [r for r in d if r["band"] == b and float(r["mjd_tai"]) < 61260]; c = [r for r in d if r["band"] == b and float(r["mjd_tai"]) > 61300]
        s = f"{o} {b}:"
        if a: f, e = mean(a); s += f" June/July {31.4 - 2.5 * log10(f):.2f} (+-{1.09 * e / f:.2f}),"
        if c: f, e = mean(c); s += f" October to December {31.4 - 2.5 * log10(f):.2f} (+-{1.09 * e / f:.2f})"
        print(s)
