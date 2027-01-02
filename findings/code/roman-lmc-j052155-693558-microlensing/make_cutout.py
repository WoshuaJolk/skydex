#!/usr/bin/env python3
"""Draw the picture on the page from l2_cutouts_f146.csv and nothing else.

    python3 -I make_cutout.py [output.webp]

One Program 1006 F146 exposure (MJD 61353.94, 2026-11-09), north up, east left, 6 arcsec wide, centered on the
target, bilinear interpolation, arcsinh stretch, no marks. Needs numpy, scipy and Pillow.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

HERE = Path(__file__).resolve().parent
NAME = "roman-lmc-j052155-693558-microlensing.webp"
SIZE, FOV, PIXEL = 512, 6.0, 0.11      # output pixels, arcsec, arcsec per table pixel


def main():
    image = np.full((101, 101), np.nan)
    with open(HERE / "l2_cutouts_f146.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            image[int(r["y_px"]), int(r["x_px"])] = float(r["pid1006"])
    assert np.isfinite(image).all()
    # table: x grows to the west, y grows to the north, target at (50, 50)
    row, col = np.mgrid[:SIZE, :SIZE]
    west, north = (col - (SIZE - 1) / 2) * FOV / SIZE, ((SIZE - 1) / 2 - row) * FOV / SIZE
    im = map_coordinates(image, [50 + north / PIXEL, 50 + west / PIXEL], order=1)
    low, high = np.percentile(im, 20), np.percentile(im, 99.7)
    shown = np.arcsinh(15 * np.clip((im - low) / (high - low), 0, 1)) / np.arcsinh(15)
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
    else:                              # inside the repository the picture lives under findings/assets/<id>/
        assets = HERE.parents[1] / "assets" / HERE.name
        out = (assets if assets.is_dir() else HERE) / NAME
    Image.fromarray((255 * shown).round().astype(np.uint8)).convert("RGB").save(out, "WEBP", quality=82, method=6)
    size = out.stat().st_size
    assert size < 100_000
    print(f"{out.name}: {SIZE} x {SIZE} pixels, {FOV} arcsec wide, {size} bytes")


if __name__ == "__main__":
    main()
