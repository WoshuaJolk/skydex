"""Plants flares of one known shape, whatever their width, into real light curves and measures them.
Checks that the baseline step does what flare_law.Pipeline says, and that it does not invent a trend with width.

Usage: python3 plant_flares.py [POWER] [N_LIGHT_CURVES]   (needs light_curves.csv; about a minute for 300)"""

import io
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from astropy.io import fits
from flare_law import MID, Pipeline, curve
from measure_flares import address, shape
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
POWER, COUNT = float(sys.argv[1]) if len(sys.argv) > 1 else 1.75, int(sys.argv[2]) if len(sys.argv) > 2 else 300
REAL = pd.read_csv(HERE / "flares.csv").query("set == 'train'")


def plant(a):
    seed, name = a
    rng = np.random.default_rng(seed)
    try:
        h = fits.open(io.BytesIO(requests.get(address(name), timeout=40).content), memmap=False)[1].data
    except Exception:
        return []
    g = np.isfinite(h["TIME"]) & np.isfinite(h["PDCSAP_FLUX"]) & ((h["QUALITY"] & 47295) == 0)
    t, y = h["TIME"][g].astype(float) * 1440, h["PDCSAP_FLUX"][g].astype(float)
    y /= np.median(y)
    s = 1.4826 * np.median(abs(np.diff(y))) / 2**0.5
    out = []
    for _ in range(15):
        q = REAL.iloc[rng.integers(len(REAL))]
        w, A, t0 = q.fwhm_min, max(q.peak_height, 40 * s), rng.uniform(t[0] + 700, t[-1] - 700)
        x = (t[:, None] + np.array([-6, -2, 2, 6]) / 60 - t0) / w
        j = (x[:, 0] > -3) & (x[:, 0] < 60)
        z = y.copy()
        z[j] += A * np.where(x[j] >= 0, curve(POWER)(np.maximum(x[j], 0)), np.exp(-0.5 * (np.minimum(x[j], 0) / 0.18) ** 2)).mean(1)
        i = np.searchsorted(t, t0)
        if not 50 < i < len(t) - 50:
            continue
        p = i - 5 + np.argmax(z[i - 5 : i + 6])
        lo, up = np.searchsorted(t, [t[p] - max(20 * w, 120), t[p] + max(40 * w, 240)])
        f = shape(t[lo:up] - t[p], z[lo:up], w, A, s, "tess")
        if f:
            out.append(f)
    return out


if __name__ == "__main__":
    L = pd.read_csv(HERE / "light_curves.csv").query("set == 'H1'").sample(COUNT, random_state=1)
    with ProcessPoolExecutor(8) as ex:
        R = np.array(sum(ex.map(plant, enumerate(L.file)), []), float)
    w, Y = R[:, 0], R[:, 3:]
    print(len(w), "planted flares measured, true power", POWER)
    for lo, hi in ((0, 40), (0, 4.5), (4.5, 8), (8, 40)):
        k = (w >= lo) & (w < hi)
        y = np.nanmedian(Y[k], 0)
        e = np.hypot(1.2533 * 1.4826 * np.nanmedian(abs(Y[k] - y), 0) / k.sum() ** 0.5, 0.002)
        ways = {"with the baseline step": Pipeline(np.percentile(w[k], [17, 50, 83])), "ignoring it": lambda f: f(MID)}
        print(f"widths {lo}-{hi} min, {k.sum()} flares:", {n: round(least_squares(lambda q: (q[0] * p(lambda x: (1 + x / q[2]) ** -q[1]) - y) / e, [1, 1.75, 1.667], bounds=([0.5, 0.3, 0.2], [2, 15, 30])).x[1], 2) for n, p in ways.items()})
