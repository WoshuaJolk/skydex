"""J2134-2710: two points of light in raw Gaia scans, and the redshift from emission lines in SPHEREx data."""
import os

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
px, py = np.loadtxt(os.path.join(HERE, "profile.csv"), delimiter=",", skiprows=1).T


def residual(q, s, x, y):
    m = np.interp(x - (q[0] * np.sin(s) + q[1] * np.cos(s))[:, None], px, py, 0, 0)
    if len(q) > 2:
        m = m + q[4] * np.interp(x - ((q[0] + q[2]) * np.sin(s) + (q[1] + q[3]) * np.cos(s))[:, None], px, py, 0, 0)
    w2 = 1 / (np.clip(y, 0, None) + 20 + (0.02 * y.max(1, keepdims=True)) ** 2)
    a = m - (w2 * m).sum(1, keepdims=True) / w2.sum(1, keepdims=True)
    v = y - (w2 * y).sum(1, keepdims=True) / w2.sum(1, keepdims=True)
    u = (w2 * a * v).sum(1) / ((w2 * a * a).sum(1) + 1e-12)
    return np.clip((v - u[:, None] * a) * np.sqrt(w2), -5, 5).ravel()


for name in ("j2134", "single_star"):
    d = np.loadtxt(os.path.join(HERE, f"scans_{name}.csv"), delimiter=",", skiprows=1)
    field, day, s, x, y = d[:, 1], d[:, 2], np.radians(d[:, 3]), d[:, 4][:, None] + 58.93 * np.arange(12), d[:, 5:]
    early = day < np.median(day)
    for label, k in (("all scans", field >= 0), ("field 1", field == 0), ("field 2", field == 1), ("first half", early), ("second half", ~early)):
        one = least_squares(residual, [0, 0], args=(s[k], x[k], y[k]), diff_step=1e-2, x_scale=5)
        two = min((least_squares(residual, [*(one.x - r / 2 * np.array([np.sin(h), np.cos(h)])), r * np.sin(h), r * np.cos(h), 0.8],
                                 args=(s[k], x[k], y[k]), x_scale=[5, 5, 10, 10, 0.05], diff_step=1e-3,
                                 bounds=([-900] * 4 + [0.02], [900] * 4 + [1.5])) for h in (0.3, 1.0, 1.8, 2.6) for r in (60, 130)),
                  key=lambda e: e.cost)
        q = two.x
        print(f"{name} {label}: distance {np.hypot(q[2], q[3]):.0f} mas, angle {np.degrees(np.arctan2(q[2], q[3])) % 180:.0f} deg,"
              f" flux ratio {q[4]:.2f}, improvement {2 * (one.cost - two.cost):.0f}")

wave, flux, err = np.loadtxt(os.path.join(HERE, "spherex_j2134.csv"), delimiter=",", skiprows=1).T
k = np.isfinite(flux) & (err > 5)
wave, flux, err = wave[k], flux[k], np.hypot(err[k], 0.05 * np.abs(flux[k]))
lines = np.array([0.2799, 0.4863, 0.6565, 1.0833, 1.2822, 1.8756])  # micron, at rest
knots = np.log([0.74, 1.0, 1.3, 1.75, 2.2, 2.65, 3.4, 4.0, 4.6, 5.05])
base = np.array([np.interp(np.log(wave), knots, e) for e in np.eye(knots.size)]).T
grid, chi = np.arange(0.2, 5, 0.005), []
for z in grid:
    g = np.exp(-0.5 * ((wave[:, None] / (lines * (1 + z)) - 1) / 0.013) ** 2)
    a = np.c_[base, g[:, g.max(0) > 0.3]] / err[:, None]
    chi.append((np.clip(a @ np.linalg.lstsq(a, flux / err, rcond=None)[0] - flux / err, -5, 5) ** 2).sum())
chi = np.array(chi)
best = grid[chi.argmin()]
print(f"redshift {best:.3f}, next best worse by {chi[np.abs(grid - best) > 0.1].min() - chi.min():.0f} in chi squared")
