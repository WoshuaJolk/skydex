"""Brightness and width of the point of 5 September 1983, compared with stars on the same plate and with the empty plates."""
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
stars = np.loadtxt(os.path.join(HERE, "comparison_stars.csv"), delimiter=",", skiprows=1)
curve = np.polyfit(np.log10(stars[:, 1]), stars[:, 0], 2)
for date in ("1952-08-19", "1983-09-05", "1995-08-02"):
    path = os.path.join(HERE, f"plate_{date}.csv")
    with open(path) as f:
        head = f.readline()
    px, py, pixel = [float(v) for v in re.findall(r"(?:column|row|pixel) ([0-9.]+)", head)]
    d = np.loadtxt(path, delimiter=",")
    y, x = np.indices(d.shape)
    r = np.hypot(x - px, y - py) * pixel
    near = np.where(r < 3.5, d, -1)
    i, j = np.unravel_index(near.argmax(), d.shape)
    sky = np.median(d[(r > 9) & (r < 14)])
    noise = np.std(d[(r > 9) & (r < 14)])
    q = np.hypot(x - j, y - i) * pixel
    v = np.clip(d - sky, 0, None)
    k = q < 6
    total = v[k].sum()
    line = f"{date}: peak {(d[i, j] - sky) / noise:.1f} times the scatter around it"
    if date.startswith("1983"):
        width = 2.355 * np.sqrt((v[k] * q[k] ** 2).sum() / total / 2)
        line += f", V = {np.polyval(curve, np.log10(total)):.2f}, width {width:.1f} arcsec (stars of this brightness {stars[2:6, 2].mean():.1f})"
    print(line)
with open(os.path.join(HERE, "harvard_light_curve.csv")) as f:
    for line in f.read().splitlines()[1:]:
        when, n, flux, err = line.split(",")
        print(f"Harvard {when}: {n} plates, flux {float(flux):.2f} +- {float(err):.2f}, {float(flux) / float(err):.1f} sigma")
