"""RLMCV 08-006039: depth and time of the two deeper dips of 9-10 Nov 2026 (Roman program 1006, F146).
Ephemeris and dip shape come from program 1018 only; depth, time shift and level are fitted to each dip.
Needs numpy and scipy. Usage: python3 reproduce.py"""
import csv, os
import numpy as np
from scipy.optimize import curve_fit

here = os.path.dirname(os.path.abspath(__file__))
P, T0 = 0.496555, 2461374.7819          # days; HJD (UTC) of the deeper dip, from program 1018
HALF, INGRESS = 24.0, 13.0               # minutes; trapezoid fitted to the deeper dip in program 1018

rows = [r for r in csv.DictReader(open(os.path.join(here, "program-1006.csv"))) if r["filter"] == "F146"]
t = np.array([float(r["HJD_UTC"]) for r in rows])
cycle = np.round((t - T0) / P)
minutes = ((t - T0) / P - cycle) * P * 1440

def dip(x, depth, shift, level):
    return level * (1 - depth * np.clip((HALF - np.abs(x - shift)) / INGRESS, 0, 1))

for column in ("flux_star_shape", "flux_aperture"):
    f = np.array([float(r[column]) for r in rows])
    for c in sorted(set(cycle)):
        k = cycle == c
        v, cov = curve_fit(dip, minutes[k], f[k], p0=[0.08, 0, 1])
        e = np.sqrt(np.diag(cov))
        print(f"{column:16s} cycle {c:+.0f}: {k.sum()} images, depth {100*v[0]:.1f} +- {100*e[0]:.1f} %, "
              f"{v[1]:+.1f} +- {e[1]:.1f} min from the prediction")
