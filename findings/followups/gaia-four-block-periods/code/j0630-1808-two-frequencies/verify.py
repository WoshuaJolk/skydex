"""Blind period search, with no Gaia or ZTF prior in peak selection."""
from pathlib import Path

import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parent
F = np.array([71.1443725, 74.789145])  # For comparison and phase plots only.


def get(k, column=1):
    data = np.loadtxt(ROOT / f"s{k}.csv", delimiter=",", skiprows=1)
    return data[:, 0] - 2000, data[:, column]


def X(t):
    return np.column_stack([np.ones_like(t)] + [
        func(t * 2 * np.pi * u) for u in F for func in (np.cos, np.sin)])


def coeff(t, y):
    return np.linalg.lstsq(X(t), y, rcond=None)[0]


def peak(t, y):
    ls = LombScargle(t, y)
    f, power = ls.autopower(minimum_frequency=3, maximum_frequency=200,
                            samples_per_peak=10, method="fast")
    v = f[power.argmax()]
    d = 0.3 / np.ptp(t)
    fit = minimize_scalar(lambda x: -ls.power(x, method="cython"),
                          bounds=(v - d, v + d), method="bounded",
                          options={"xatol": 1e-11})
    return fit.x, y - ls.model(t, fit.x)


def main():
    print("Sectors       radius    N     first (min)    second (min)")
    for sectors in [(71,), (72,), (71, 72), (43, 44, 45), (1751,)]:
        for col, radius in enumerate((0.78, 1.0, 1.5), 1):
            t, y = np.hstack([get(k, col) for k in sectors])
            a, residual = peak(t, y)
            b, _ = peak(t, residual)
            print(f"{str(sectors):14} {radius:4.2f} {len(t):6} {1440/a:13.6f} {1440/b:14.6f}")
    print("External periods for comparison (min)", 1440 / F)
    print((ROOT / "pixels.csv").read_text())


if __name__ == "__main__":
    main()
