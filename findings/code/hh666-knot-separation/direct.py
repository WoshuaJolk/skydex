"""Independent robust translation + gain + offset fit on unregistered ACS cutouts."""

import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates, spline_filter
from scipy.optimize import least_squares


def fit(ref, target, x, y, hx, hy, s=1.0, expand=0):
    hx += expand
    hy += expand

    def image(a):
        return gaussian_filter(a[y - 65 : y + 66, x - 65 : x + 66].astype(float), s)

    a = image(ref)
    b = spline_filter(image(target))
    yy, xx = np.mgrid[-hy : hy + 1, -hx : hx + 1] + 65
    data = a[yy, xx]

    def residual(p):
        dx, dy, amp, offset = p
        return (
            amp * map_coordinates(b, [yy + dy, xx + dx], order=3, prefilter=False)
            + offset
            - data
        ).ravel()

    sol = least_squares(
        residual,
        [0.0, 0.0, 1.0, 0.0],
        bounds=([-12.0, -12.0, 0.3, -3.0], [12.0, 12.0, 2.0, 3.0]),
        loss="soft_l1",
        f_scale=0.02,
    )
    return sol.x
