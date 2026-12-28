#!/usr/bin/env python3
"""Third round: learn what Kepler's cosmic-ray cleaner does to one pixel from its own output (COSMIC_RAYS column).

Input to the model: seven raw readings around a bright one, in units of the noise and of the middle reading.
Output: the share of the middle reading that the cleaner took away. A quarter of the stars is kept back for testing.
Planted flares are then sent through the model before the light-curve rules are applied.
Needs numpy, scipy, astropy, scikit-learn. Usage: python3 cleaner_copy.py TARGET_PIXEL_FILES...
"""
import sys

import numpy as np
from astropy.io import fits
from scipy.ndimage import median_filter
from sklearn.ensemble import HistGradientBoostingRegressor


def inputs(window, noise):
    mid = window[:, 3]
    return np.c_[np.log(mid / noise), np.clip(window[:, [2, 4, 1, 5, 0, 6]] / mid[:, None], -2, 3)]


def bright_readings(path, most=1500):
    with fits.open(path) as h:
        d, use = h[1].data, (h[2].data.ravel() & 1) > 0
        star = h[0].header["KEPLERID"]
        flux, hit, err = (np.nan_to_num(d[c].astype(float)).reshape(len(d), -1)[:, use] for c in ("FLUX", "COSMIC_RAYS", "FLUX_ERR"))
    raw = flux + hit
    above = raw - median_filter(raw, size=(25, 1), mode="nearest")
    ok = (err > 0).any(1)
    j, k = np.where((np.where(err > 0, above / np.maximum(err, 1e-6), 0) > 5) & ok[:, None])
    inside = (j > 4) & (j < len(raw) - 5)
    j, k = j[inside], k[inside]
    if len(j) > most:
        pick = np.random.default_rng(0).choice(len(j), most, replace=False)
        j, k = j[pick], k[pick]
    full = np.stack([ok[j + i] for i in range(-3, 4)], 1).all(1)
    window = np.stack([above[j + i, k] for i in range(-3, 4)], 1)
    return inputs(window, err[j, k])[full], np.clip(hit[j, k] / above[j, k], 0, 1.3)[full], np.full(full.sum(), star)


if __name__ == "__main__":
    x, y, star = (np.concatenate(v) for v in zip(*(bright_readings(f) for f in sys.argv[1:])))
    test = np.isin(star, np.unique(star)[::4])
    model = HistGradientBoostingRegressor(max_iter=400, learning_rate=0.08, max_leaf_nodes=63).fit(x[~test], y[~test])
    p = model.predict(x[test])
    print(f"{len(y)} bright readings, {test.sum()} kept back: share removed {y[test].mean():.3f}, model {p.mean():.3f}, scatter {np.std(p - y[test]):.3f}")
