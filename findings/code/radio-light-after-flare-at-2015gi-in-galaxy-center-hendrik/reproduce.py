"""Measures the 3 GHz peak at AT 2015gi and the noise in four VLASS cutouts."""
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for name in sorted(glob.glob(os.path.join(HERE, "vlass_*.csv"))):
    d = np.loadtxt(name, delimiter=",")
    noise = 1.4826 * np.median(abs(d - np.median(d)))
    peak = d[28:33, 28:33].max()
    print(f"{os.path.basename(name)[6:16]}: peak {peak:.2f} mJy, noise {noise:.2f} mJy, {peak / noise:.1f} sigma")
