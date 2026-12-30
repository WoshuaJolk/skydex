"""Brightness, width and position of the 144 MHz sources at both supernovae, from 150 by 150 arcsec LoTSS cutouts."""
import os
import re

import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
PIXEL = 1.5
for name in ("sn1941c_lotss_dr2", "sn1941c_lotss_dr3", "sn2006gi_lotss_dr3"):
    path = os.path.join(HERE, name + ".csv")
    with open(path) as f:
        px, py = [float(v) for v in re.findall(r"(?:column|row) ([0-9.]+)", f.readline())]
    image = np.loadtxt(path, delimiter=",")
    y, x = np.indices(image.shape)
    r = np.hypot(x - px, y - py) * PIXEL
    far = image[r > 15]
    noise = 1.4826 * np.median(abs(far - np.median(far)))
    near = r < 9

    def rest(p):
        d2 = ((x - p[1]) ** 2 + (y - p[2]) ** 2) * PIXEL**2
        return (p[0] * np.exp(-4 * np.log(2) * d2 / p[3] ** 2) + p[4] - image)[near]

    p = least_squares(rest, [image[r < 3].max(), px, py, 6, 0]).x
    print(f"{name}: {p[0]:.2f} mJy per beam, noise {noise:.2f}, width {p[3]:.1f} arcsec (beam 6), {np.hypot(p[1] - px, p[2] - py) * PIXEL:.2f} arcsec from the supernova")
