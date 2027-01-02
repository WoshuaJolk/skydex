#!/usr/bin/env python3
"""Draw the cutout on the page from the four exposures in l2_pixels.csv and l2_frames.csv, and nothing else.

    python3 -I findings/code/roman-lmc-wfi02-58777-double-mode-dsct/make_cutout.py [output.webp]

Median of the four exposures, north up, east left, 4.4 arcsec wide, asinh stretch. Needs numpy, scipy and Pillow.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
NAME = HERE.name
FOV, SIZE = 4.4, 512


def rows(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    pixels, layers = rows("l2_pixels.csv"), []
    frames = rows("l2_frames.csv")
    assert len(frames) == 4
    r, c = np.mgrid[:SIZE, :SIZE]
    north, east = (((SIZE - 1) / 2 - v) * FOV / SIZE for v in (r, c))
    for f in frames:
        p = [q for q in pixels if q["frame"] == f["frame"]]
        x, y = (np.array([int(q[k]) for q in p]) for k in ("x", "y"))
        image = np.zeros((np.ptp(y) + 1, np.ptp(x) + 1))
        image[y - y.min(), x - x.min()] = [float(q["flux"]) for q in p]
        v = {k: float(f[k]) for k in ("x_target", "y_target", "dx_n", "dy_n", "dx_e", "dy_e")}
        yi = v["y_target"] - y.min() + north * v["dy_n"] + east * v["dy_e"]
        xi = v["x_target"] - x.min() + north * v["dx_n"] + east * v["dx_e"]
        assert yi.min() >= 0 and xi.min() >= 0 and yi.max() <= image.shape[0] - 1 and xi.max() <= image.shape[1] - 1
        layers.append(map_coordinates(image, [yi, xi], order=1))
    im = np.median(layers, axis=0)
    low, high = np.percentile(im, [10, 99.5])
    shown = np.clip(np.arcsinh(20 * np.clip((im - low) / (high - low), 0, 1)) / np.arcsinh(20), 0, 1)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[1] / "assets" / NAME / "cutout.webp"
    Image.fromarray((255 * shown).round().astype(np.uint8)).convert("RGB").save(out, "WEBP", quality=82, method=6)
    print(f"{out.name}: median of {len(layers)} exposures, {FOV} arcsec wide, {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
