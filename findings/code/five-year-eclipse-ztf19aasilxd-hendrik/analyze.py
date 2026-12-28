#!/usr/bin/env python3
# Median brightness in each phase of the eclipse. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
Z = [(r["band"], float(r["mjd"]), float(r["mag"])) for r in R("ztf.csv")]; G = [(float(r["mjd"]), float(r["g_mag"])) for r in R("gaia.csv")]
for name, a, b in (("before, 2018", 58100, 58480), ("fall, April to October 2019", 58570, 58790), ("dark, 2020 to August 2021", 58850, 59460), ("bright phase, September and October 2021", 59460, 59500), ("dark, 2022 and 2023", 59580, 60240), ("since April 2024", 60400, 61600)):
    print(name + ": " + ", ".join(f"{k} {median(v):.2f} ({len(v)})" for k in "ri" for v in [[m for f, t, m in Z if f == k and a <= t < b]] if v))
print(f"Gaia G until the end of 2018: {median(m for t, m in G if t < 58480):.2f}, last six points in 2019 {median(m for t, m in G[-6:]):.2f}")
q = [(t, m) for f, t, m in Z if f == "r" and 59440 < t < 59500]; lit = [t for t, m in q if m < 19.4]
print(f"bright phase seen from MJD {min(lit):.0f} to {max(lit):.0f}, brightest r {min(m for t, m in q):.2f}")
