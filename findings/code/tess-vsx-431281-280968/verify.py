"""Recheck both candidate periods from the accompanying TESS measurements.

Use Python 3 with NumPy and SciPy. Run from any directory. No network needed.
These tests start from reduced data. They do not fit pixel positions anew.
"""

import csv
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize_scalar

ROOT = Path(__file__).resolve().parent


def read(filename):
    with (ROOT / filename).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def eclipse_shape(hours, duration, fraction, cadence):
    """Average a unit-depth symmetric trapezoid over the exposure."""
    ramp = duration * fraction

    def integral(x):
        u = np.clip(x + duration / 2, 0, duration)
        z = np.minimum(u, duration - u)
        edge = np.where(z < ramp, z**2 / (2 * ramp), z - ramp / 2)
        return np.where(u < duration / 2, edge, duration - ramp - edge)

    return (integral(hours + cadence / 2) - integral(hours - cadence / 2)) / cadence


def eclipses():
    samples = np.genfromtxt(ROOT / "windows.csv", delimiter=",", skip_header=1)
    events = read("events.csv")
    blocks = []
    for event in events:
        data = samples[samples[:, 0] == int(event["event"])]
        h = int(event["minimum"] == "secondary")
        blocks.append((int(event["cycle"]), h, float(event["cadence_h"]),
                       float(event["scale_e_s"]), data[:, 1], data[:, 2]))

    def residuals(par):
        result = []
        for cycle, h, dt, sigma, t, y in blocks:
            hours = 24 * (t - par[h + 1] - par[0] * cycle)
            shape = eclipse_shape(hours, par[h + 3], par[h + 5], dt)
            a = np.column_stack((np.ones(len(t)), t - t.mean(), -shape))
            c = np.linalg.lstsq(a, y, rcond=None)[0]
            result.append((y - a @ c) / sigma)
        return np.concatenate(result)

    fit = least_squares(
        residuals, [21.199, 3053.993, 3059.59, 8, 6, .28, .33],
        bounds=([21.195, 3053.825, 3059.38, 1, 1, .03, .03],
                [21.204, 3054.15, 3059.79, 16, 16, .499, .499]),
        loss="soft_l1", f_scale=2, x_scale="jac", max_nfev=100)
    if not fit.success:
        raise RuntimeError(fit.message)
    p, a, b, w1, w2, *_ = fit.x
    print("TIC 463343422", len(events), "eclipses,", len(samples), "cadences in fit")
    print(f"P = {p:.8f} d, primary BJD TDB = {a + 2457000:.6f}")
    print(f"Phase II = {(b-a)/p:.6f}, widths {w1:.2f}, {w2:.2f} h")
    np.testing.assert_allclose([p, a, b], [21.199533, 3053.943811, 3059.544116],
                               rtol=0, atol=.00001)
    # The regression below uses the individual fitted centers, not pixel data.
    design = [[n, 1-h, h] for n, h, *_ in blocks]
    centers = [float(row["local_bjd_tdb"]) - 2457000 for row in events]
    check = np.linalg.lstsq(design, centers, rcond=None)[0]
    print(f"Unweighted timing fit {check[0]:.8f} d")
    ground = read("ground.csv")
    for band in ["V", "r", "i", "z"]:
        obs = [row for row in ground if row["band"] == band]
        t = np.array([float(row["bjd_tdb"]) - 2457000 for row in obs])
        dm = np.array([float(row["delta_mag"]) for row in obs])
        hours = np.abs((t[:, None] - [a, b] + p/2) % p - p/2) * 24
        inside = hours < np.array([w1, w2])/2
        print(band, "in eclipse", inside.sum(axis=0),
              "fainter than baseline", inside[dm > 0].sum(axis=0))
        if band in ("r", "i"):
            k = 5 if band == "r" else 6
            print("  faintest", k, "inside", inside[np.argsort(dm)[-k:]].any(axis=1).sum())


def harmonic(t, y, period, test=None):
    phase = 2 * np.pi * (t - t.mean()) / period
    design = np.column_stack((np.ones(len(t)), np.sin(phase), np.cos(phase)))
    if test is None:
        train = test = np.arange(len(t))
    else:
        train = np.ones(len(t), dtype=bool)
        train[test] = False
    c = np.linalg.lstsq(design[train], y[train], rcond=None)[0]
    return np.mean((y[test] - design[test] @ c)**2)


def rotation():
    # Independent check with 30-minute median bins, not the native-cadence scores.
    obs = np.genfromtxt(ROOT / "rotation.csv", delimiter=",", skip_header=1)
    print("TIC 138798618", int(obs[:, 3].sum()), "frames,", len(obs), "bins")
    for sector in np.unique(obs[:, 0]):
        _, t, y, _ = obs[obs[:, 0] == sector].T
        grid = np.arange(.07, 3.5, .001)
        score = lambda f: harmonic(t, y, 1 / f)
        peak = grid[np.argmin([score(f) for f in grid])]
        result = minimize_scalar(score, bounds=(max(.07, peak-.001), min(3.5, peak+.001)),
                                 method="bounded")
        r2 = [1 - harmonic(t, y, p) / np.var(y) for p in [2.773, .7337]]
        wins = sum(harmonic(t, y, 2.773, i) < harmonic(t, y, .7337, i)
                   for i in np.array_split(np.arange(len(t)), 5))
        print(f"S{sector:.0f}  {1/result.x:.5f} d  R2 {r2[0]:.5f}, {r2[1]:.5f}"
              f"  blocks won {wins}/5")
        if not (r2[0] > r2[1] and wins == 5 and 2.72 < 1/result.x < 2.82):
            raise ValueError("Recheck binned period comparison")
    ztf = [r for r in read("seasons.csv") if r["survey"] == "ztf"]
    wins = sum(float(r["r2_long"]) > float(r["r2_short"]) for r in ztf)
    print("Unbinned ZTF seasons favoring 2.773 days", wins, "of", len(ztf))


if __name__ == "__main__":
    eclipses()
    rotation()
