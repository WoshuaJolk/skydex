"""Where is the WISE W2 glow? Fits unWISE pixels (unwise.csv, 2.75 arcsec each) near the dot. Needs numpy and scipy.
One shifted source and two fixed sources describe the picture about equally well, so this cannot tell them apart."""
import csv, pathlib
import numpy as np
from scipy.optimize import least_squares
rows = np.array([[float(v) for v in r.values()] for r in csv.DictReader(open(pathlib.Path(__file__).parent / "unwise.csv"))])
width = 6.25 / 2.3548 * 1.05                                  # blur of the WISE pictures, arcsec (sigma)
b = rows[rows[:, 0] == 2]; north, east, f = b[:, 1] * 2.75, -b[:, 2] * 2.75, b[:, 3]
noise = 1.48 * np.median(abs(f - np.median(f))); m = np.hypot(north, east) < 11
spot = lambda e, n: np.exp(-((east - e) ** 2 + (north - n) ** 2) / (2 * width ** 2))
r = least_squares(lambda p: ((f - p[0] * spot(p[1], p[2]) - p[3])[m] / noise), [10 * noise, 0, 0, 0])
err = np.sqrt(np.diag(np.linalg.inv(r.jac.T @ r.jac)) * max(1, 2 * r.cost / (m.sum() - 4)))
print("W2, %d pixels. One source, free position: %.1f +/- %.1f arcsec east, %.1f +/- %.1f north, chi2 %.0f" % (m.sum(), r.x[1], err[1], r.x[2], err[2], 2 * r.cost))
for name, place in (("One source, fixed on the dot", [(0, 0)]), ("Two sources, fixed on the dot and 4 arcsec south", [(0, 0), (0, -4)])):
    a = np.array([spot(*q)[m] for q in place] + [np.ones(m.sum())]).T; p = np.linalg.lstsq(a, f[m], rcond=None)[0]
    print("   ", name, "chi2 %.0f" % (((f[m] - a @ p) / noise) ** 2).sum())
