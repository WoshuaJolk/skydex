"""Brightness of the star per NEOWISE visit from the single exposures within 25 arcsec."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
d = np.genfromtxt(os.path.join(HERE, "neowise.csv"), delimiter=",", skip_header=1)
visit = np.round((d[:, 0] - d[:, 0].min()) / 182.6)
for v in np.unique(visit):
    k = visit == v
    s = k & (np.hypot(d[:, 1], d[:, 2]) < 2)
    seen, taken = len(np.unique(d[s, 0])), len(np.unique(d[k, 0]))
    year = 2000 + (d[k, 0].mean() - 51544.5) / 365.25
    text = f"W1 = {np.nanmedian(d[s, 3]):.2f}, W2 = {np.nanmedian(d[s, 4]):.2f}" if seen else "not detected"
    print(f"{year:.1f}: star in {seen} of {taken} exposures, {text}")
