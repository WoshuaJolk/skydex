"""WFI17 602: depth, middle and length of the single dip of 30 Nov 2026 (Roman program 1018, F146).
Needs numpy and scipy. Usage: python3 reproduce.py"""
import csv, os
import numpy as np
from scipy.optimize import curve_fit

here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "light-curve.csv"))))
t = np.array([float(r["hours_from_start"]) for r in rows])
f = np.array([(float(r["flux_aperture"]) + float(r["flux_psf"])) / 2 for r in rows])

def dip(x, depth, middle, half, slope, level):
    return level * (1 - depth * np.clip((half - np.abs(x - middle)) / max(slope, 0.02), 0, 1))

k = np.abs(t - 18.8) < 3.5
v, cov = curve_fit(dip, t[k], f[k], p0=[0.007, 18.8, 1.0, 0.3, 1], bounds=([0, 18, 0.3, 0.02, 0.98], [0.03, 19.6, 2, 1.2, 1.02]))
print(f"{len(t)} exposures; depth {100*v[0]:.2f} +- {100*np.sqrt(cov[0, 0]):.2f} %, middle at hour {v[1]:.2f}, {2*(v[2]-v[3]/2):.2f} h long at half depth")
other = [1 - f[np.abs(t - c) < 0.7].mean() / np.median(f) for c in np.arange(1, 20.5, 0.1) if abs(c - v[1]) > 1.7 and (np.abs(t - c) < 0.7).sum() > 15]
print(f"deepest other 1.4 h window of the run: {100*max(other):.2f} %")
