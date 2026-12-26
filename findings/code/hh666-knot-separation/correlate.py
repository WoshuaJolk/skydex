"""Template shifts from normalized correlation. The search allows both directions."""

import numpy as np
from scipy.ndimage import gaussian_filter as g, map_coordinates
from scipy.ndimage import spline_filter
from scipy.optimize import minimize
from scipy.signal import correlate2d


def filt(a, s1=1.2, s2=12):
    a = np.nan_to_num(a, nan=0.65)
    return g(a, s1) - g(a, s2)


def shift(a, b, x, y, hx, hy, limit=9):
    x, y, hx, hy = map(int, (x, y, hx, hy))
    box = a[y - hy : y + hy + 1, x - hx : x + hx + 1].copy()
    r = limit + 4
    trial = b[y - hy - r : y + hy + r + 1, x - hx - r : x + hx + r + 1]
    box -= np.mean(box)
    box /= np.linalg.norm(box)

    def cov(v):
        return correlate2d(v, np.ones_like(box), mode="valid")

    den = np.sqrt(cov(trial**2) - cov(trial) ** 2 / box.size)
    corr = correlate2d(trial, box, mode="valid") / den
    trim = corr[4:-4, 4:-4]
    iy, ix = np.unravel_index(np.argmax(trim), trim.shape)
    yy, xx = np.indices(box.shape) + r
    tf = spline_filter(trial)

    def opt(p):
        dx, dy = p
        v = map_coordinates(tf, [yy + dy, xx + dx], order=3, prefilter=False)
        v -= np.mean(v)
        return -(box * v).sum() / np.linalg.norm(v)

    res = minimize(
        opt,
        [ix - limit, iy - limit],
        method="L-BFGS-B",
        bounds=[(-limit, limit)] * 2,
        tol=1.0e-9,
    )
    return np.r_[res.x, -res.fun, corr[r, r]]
