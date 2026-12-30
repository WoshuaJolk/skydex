"""Peak radio brightness at four places in every pass of VLASS, from 45 by 45 arcsec cutouts in mJy per beam."""
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
y, x = np.indices((45, 45)) - 22
r = np.hypot(x, y)
for name in ("at2021mhn", "sn2019wqq", "sn2018hon", "at2022cxi"):
    print(name)
    for path in sorted(glob.glob(os.path.join(HERE, name + "_20*.csv"))):
        image = np.loadtxt(path, delimiter=",")
        ring = image[r > 8]
        noise = 1.4826 * np.median(abs(ring - np.median(ring)))
        print(f"  {path[-14:-4]}: {image[r < 2.5].max():.2f} +- {noise:.2f} mJy per beam, strongest noise peak around {ring.max():.2f}")
