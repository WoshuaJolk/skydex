"""Fits a circle orbit to the ten nightly velocities of WR 142a, with the period held or free. Needs numpy. Usage: python3 reproduce.py"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "wr142a-nightly-velocities.csv"))))
t = np.array([float(r["mjd_utc"]) for r in rows]) - 57912
v = np.array([float(r["rv_km_s"]) for r in rows])


def fit(period, y):
    """semi-amplitude and the scatter left (10 velocities, 3 fitted numbers); y may hold one set per column"""
    a = np.stack([np.cos(2 * np.pi * t / period), np.sin(2 * np.pi * t / period), np.ones(len(t))], 1)
    k = np.linalg.lstsq(a, y, rcond=None)[0]
    return np.hypot(k[0], k[1]), np.sqrt(((y - a @ k) ** 2).sum(0) / (len(t) - 3))


for name, p in (("published period", 124.34), ("compromise of both", 124.82)):
    print("%-19s %.2f d: semi-amplitude %.1f km/s, scatter left %.1f km/s" % ((name, p) + fit(p, v)))
grid = np.arange(122, 128, 0.005)
left = np.array([fit(p, v)[1] for p in grid])
best = grid[left.argmin()]
print("velocities alone    %.2f d: semi-amplitude %.1f km/s, scatter left %.1f km/s" % ((best,) + fit(best, v)))
print("periods that leave 8 km/s or less: %.2f to %.2f d" % (grid[left <= 8].min(), grid[left <= 8].max()))
rng = np.random.default_rng(1)
shuffled = np.stack([rng.permutation(v) for _ in range(200000)], 1)
print("chance that shuffled nights fit as well at 124.34 d: %.4f" % (fit(124.34, shuffled)[1] <= fit(124.34, v)[1]).mean())
