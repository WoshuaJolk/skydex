#!/usr/bin/env python3
"""Measure the crater site in every high-Sun LROC photo that can be lined up.

Run from the root of https://github.com/Clawdrave/space after `pip install -e ".[moon]"`.
For each photo it prints how much brighter the centre is than the ring 3 to 7 m out, as a
percent of the ground's brightness, at the best place within 6 m of the site. The last two
columns give the same search at other places in the 100 m patch: the typical value, and the
share of them that do as well as the site.
"""

import sys

import cv2
import numpy as np

sys.path.insert(0, ".")
from space import moon

FINE = 0.5  # metres per pixel after enlarging


def brightness(patch):
    n = round(len(patch) * moon.STEP / FINE)
    a = cv2.resize(patch, (n, n), interpolation=cv2.INTER_LINEAR)
    ground = cv2.medianBlur(a, 101).astype(np.float32) + 1
    y, x = np.mgrid[-14:15, -14:15] * FINE
    r = np.hypot(x, y)
    centre, ring = ((m / m.sum()).astype(np.float32) for m in (r < 1.6, (r >= 3) & (r < 7)))
    a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1)
    return 100 * (cv2.filter2D(a, -1, centre) - cv2.filter2D(a, -1, ring)) / ground


def main():
    print("date,photo,sun_from_overhead_deg,crater_site,typical_nearby,nearby_as_bright_percent")
    for shot, _, patch in moon.follow(18.4645, 297.4990, "M1132248123RC"):
        s = brightness(patch)
        y, x = np.mgrid[: len(s), : len(s)] - len(s) // 2
        r = np.hypot(x, y) * FINE
        reach = (np.hypot(*np.mgrid[-12:13, -12:13]) <= 12).astype(np.uint8)
        edge = len(s) // 2 - 28
        others = cv2.dilate(s, reach)[(r > 20) & (abs(x) < edge) & (abs(y) < edge)]
        here = s[r <= 6].max()
        row = shot["sun"], here, np.median(others), 100 * (others >= here).mean()
        print(shot["date"], shot["name"], *(f"{v:.1f}" for v in row), sep=",", flush=True)


if __name__ == "__main__":
    main()
