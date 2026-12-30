"""Splits raw Gaia scans into points of light: fixed places, common flux ratios, free flux and background per scan."""
import os

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
px, py = np.loadtxt(os.path.join(HERE, "profile.csv"), delimiter=",", skiprows=1).T
START = (("j0526", [(-6, 1), (-39, 125, 0.28), (217, 169, 0.1), (33, -17, 0.49)]), ("single_quasar", [(0, -4), (-19, 19, 0.18), (11, 5, 0.22)]))


def load(name):
    d = np.loadtxt(os.path.join(HERE, f"scans_{name}.csv"), delimiter=",", skiprows=1)
    return d[:, 1], np.radians(d[:, 3]), d[:, 4][:, None] + 58.93 * np.arange(12), d[:, 5:]


def residual(q, s, x, y):
    p = np.r_[q[:2], 1, q[2:]].reshape(-1, 3)
    m = sum(f * np.interp(x - (e * np.sin(s) + n * np.cos(s))[:, None], px, py, 0, 0) for e, n, f in p)
    w2 = 1 / (np.clip(y, 0, None) + 20 + (0.02 * y.max(1, keepdims=True)) ** 2)
    a = m - (w2 * m).sum(1, keepdims=True) / w2.sum(1, keepdims=True)
    v = y - (w2 * y).sum(1, keepdims=True) / w2.sum(1, keepdims=True)
    u = (w2 * a * v).sum(1) / ((w2 * a * a).sum(1) + 1e-12)
    return np.clip((v - u[:, None] * a) * np.sqrt(w2), -5, 5).ravel()


for name, points in START:
    field, s, x, y = load(name)
    for label, k in (("all scans", field >= 0), ("field 1", field == 0), ("field 2", field == 1)):
        best = None
        for n in range(1, len(points) + 1):
            q = np.r_[points[0][:2], np.ravel(points[1:n])]
            e = least_squares(residual, q, args=(s[k], x[k], y[k]), diff_step=1e-3, x_scale=np.r_[5, 5, np.tile([10, 10, 0.05], n - 1)])
            gain = "" if best is None else f", improvement {2 * (best - e.cost):.0f}"
            best = e.cost
            print(f"{name} {label}: {n} point(s), chi squared per value {2 * e.cost / y[k].size:.2f}{gain}")
        r = np.r_[e.x[:2], 1, e.x[2:]].reshape(-1, 3)
        print("   east, north (mas), relative flux:", "; ".join(f"{a:.0f}, {b:.0f}, {f:.2f}" for a, b, f in r))
