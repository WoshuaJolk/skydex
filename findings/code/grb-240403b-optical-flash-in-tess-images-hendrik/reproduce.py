"""Flux at the position of the transient in 15 TESS frames around GRB 240403B, and the decay slope."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rows = np.genfromtxt(os.path.join(HERE, "cutouts.csv"), delimiter=",", comments="#")
start = rows[::31, 1]
cube = rows[:, 3:].reshape(-1, 31, 31)
reference = cube[2:5].mean(0)  # three frames before the burst


def flux(image, col, row):
    """3x3 pixel sum minus the median of the surrounding ring."""
    box = image[row - 4:row + 5, col - 4:col + 5]
    ring = np.ones((9, 9), bool)
    ring[2:7, 2:7] = False
    return box[3:6, 3:6].sum() - 9 * np.median(box[ring])


mid, light = [], []
for t0, frame in zip(start, cube):
    diff = frame - reference
    value = flux(diff, 15, 15)
    empty = [flux(diff, c, r) for c in range(5, 27, 3) for r in range(5, 27, 3) if np.hypot(c - 15, r - 15) > 5]
    noise = 1.4826 * np.median(np.abs(np.array(empty) - np.median(empty)))
    print(f"{t0:7.2f} to {t0 + 3.33:6.2f} min  flux {value:7.0f} +- {noise:4.0f} e/s")
    if 1 < t0 < 11:
        mid.append(t0 + 1.67)
        light.append(value)
slope = np.diff(np.log(light)) / np.diff(np.log(mid))
print("decay slope between the frames after the burst:", np.round(slope, 2))
