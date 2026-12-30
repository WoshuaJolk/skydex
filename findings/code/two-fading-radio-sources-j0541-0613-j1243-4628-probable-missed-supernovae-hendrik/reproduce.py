"""Measures the 3 GHz peak of J0541+0613 and J1243+4628 and the noise in the VLASS cutouts."""
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
for name in sorted(glob.glob(os.path.join(HERE, "j*.csv"))):
    d = np.loadtxt(name, delimiter=",")
    noise = 1.4826 * np.median(abs(d - np.median(d)))
    peak = d[23:28, 23:28].max()
    print(f"{os.path.basename(name)[:-4]}: peak {peak:.2f} mJy, noise {noise:.2f} mJy, {peak / noise:.0f} sigma")
