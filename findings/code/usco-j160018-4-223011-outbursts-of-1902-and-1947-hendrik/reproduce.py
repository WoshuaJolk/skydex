"""Signal at USco J160018.4-223011 on seven Harvard plates, from cutouts centered on the star."""
import glob
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
y, x = np.indices((61, 61)) - 30
r = np.hypot(x, y)
for path in sorted(glob.glob(os.path.join(HERE, "19*.csv"))):
    image = np.loadtxt(path, delimiter=",")
    ring = image[(r > 9) & (r < 16)]
    noise = 1.4826 * np.median(abs(ring - np.median(ring)))
    signal = (image[r < 5] - np.median(ring)).sum() / (1.5 * noise * np.sqrt((r < 5).sum()))
    print(f"{os.path.basename(path)[:-4]}: signal {signal:.1f} times the noise")
