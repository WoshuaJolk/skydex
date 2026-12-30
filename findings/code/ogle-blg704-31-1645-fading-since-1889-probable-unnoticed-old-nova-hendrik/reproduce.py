"""Compares OGLE BLG704.31.1645 with two constant neighbors on ten Harvard plates and fits the light curve."""
import csv
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
y, x = np.mgrid[-40:41, -40:41] * 1.4


def flux(d, east, north):
    r = np.hypot(x + east, y - north)
    return (d[r < 6] - np.percentile(d[(r > 16) & (r < 28)], 40)).sum()


for name in sorted(glob.glob(os.path.join(HERE, "1*.csv"))):
    d = np.loadtxt(name, delimiter=",")
    near = (flux(d, 33.4, -25.9) + flux(d, 41.7, -44.6)) / 2
    print(f"{os.path.basename(name)[:-4]}: star has {flux(d, 0, 0) / near:.2f} times the signal of two neighbors of magnitude 14.5 and 14.8")
with open(os.path.join(HERE, "light_curve.csv")) as f:
    rows = [(float(r["date"][:4]), float(r["blue_magnitude"])) for r in csv.DictReader(f) if r["blue_magnitude"]]
t, m = np.array(rows).T
for a, b in ((1889, 1900), (1900, 1915), (1920, 1935), (1935, 1950)):
    k = (t >= a) & (t < b)
    print(f"{a} to {b - 1}: median magnitude {np.median(m[k]):.2f} on {k.sum()} plates")
