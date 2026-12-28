"""Rebuild the three independent period searches and the comparison figure."""
from pathlib import Path
import numpy as np
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent


def box_search(t, mag, error):
    """64-bin circular dimming boxes. Process small blocks to limit memory."""
    w = 1 / (np.minimum(error, .15)**2 + .05**2)
    w /= w.sum()
    wy = w * (mag - w @ mag)
    best = (-1., None)
    for start in range(40000, 2880000, 4096):
        freq = np.arange(start, min(start + 4096, 2880000)) / 10000.
        bins = (freq[:, None] * t * 64).astype(np.int64) % 64
        bins += 64 * np.arange(len(freq))[:, None]

        def sums(values):
            h = np.bincount(bins.ravel(), np.tile(values, len(freq)),
                            minlength=len(freq)*64).reshape(-1, 64)
            return np.cumsum(np.column_stack((np.zeros(len(freq)), h, h[:, :7])), axis=1)

        totals = [sums(v) for v in (w, wy, np.ones_like(t))]
        for width in range(2, 9):
            r, s, n = (h[:, width:width+64] - h[:, :64] for h in totals)
            score = np.where((n >= 3) & (s > 0) & (r > 1e-6) & (r < .45),
                             s*s / np.maximum(r*(1-r), 1e-12), 0.)
            j = score.argmax()
            if score.flat[j] > best[0]:
                best = score.flat[j], freq[j // 64]
    return best[1]


def search(t, y):
    ls = LombScargle(t, y)
    freq, power = ls.autopower(minimum_frequency=.04, maximum_frequency=288,
                               samples_per_peak=6, method="fast")
    v = freq[power.argmax()]
    return minimize_scalar(lambda x: -ls.power(x, method="cython"),
                           bounds=(v-.0002, v+.0002), method="bounded",
                           options={"xatol": 1e-10}).x


def load():
    g = np.loadtxt(HERE / "gaia.csv", delimiter=",", skiprows=1).T
    z = np.genfromtxt(HERE / "ztf.csv", delimiter=",", names=True,
                      encoding="utf-8", dtype=None)
    return g, z


def main():
    (t, m, e), z = load()
    print("Gaia G, minutes", 1440 / box_search(t, m, e), flush=True)
    y = z["mag"].copy()
    for band in ("zg", "zr"):
        mask = z["filtercode"] == band
        y[mask] -= np.median(y[mask])
        print(band, sum(mask), 1440 / search(z["hjd"][mask], y[mask]), flush=True)
    f = search(z["hjd"], y)
    print("ZTF pooled, minutes", 1440 / f, flush=True)
    from plot import draw
    draw((t, m), z, f)


if __name__ == "__main__":
    main()
