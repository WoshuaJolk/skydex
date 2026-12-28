"""Light curves, eclipse times and depths from the TESS cutouts.

Usage: python 2_measure.py [WORK_FOLDER]
Writes data/lightcurve_images.csv, data/lightcurve_30min.csv and data/eclipses.csv
"""
import csv, os
import numpy as np
from astropy.time import Time
from scipy.optimize import curve_fit
from common import BTJD0, DATA, geometry, load_sector, sectors

APERTURES = (1.1, 1.8, 2.5)                # radii in pixels; 1.8 is the adopted one
ECLIPSES = (("primary", 97, 3943.121), ("secondary", 97, 3949.096), ("primary", 97, 3960.193),
            ("secondary", 97, 3966.119), ("primary", 97, 3977.323), ("secondary", 97, 3983.139),
            ("primary", 105, 4216.214), ("secondary", 105, 4222.078))


def dip(t, t0, depth, width, b, c):
    return (b + c * (t - t0)) * (1 - depth * np.exp(-np.abs((t - t0) / width) ** 2.5))


def fit(t, flux, t0):
    """Fit one eclipse; errors come from 60 bootstrap resamplings of the images."""
    f = lambda i, p0, n: curve_fit(lambda x, a, *p: dip(x, t0 + a, *p), t[i], flux[i], p0=p0, maxfev=n)[0]
    every = np.arange(len(t))
    p = f(every, (0, .1, .08, 1, 0), 20000)
    rng, boot = np.random.default_rng(1), []
    for _ in range(60):
        try:
            boot.append(f(rng.integers(0, len(t), len(t)), p, 4000))
        except RuntimeError:
            pass
    e = np.std(boot, 0)
    return t0 + p[0], e[0] * 1440, p[1] * 100, e[1] * 100, abs(p[2]) * 2 * 24 * 1.36


def half_hours(t, cube):
    """Average the images into 30-minute bins, dropping bins that straddle a gap."""
    n = max(1, int(round((1 / 48) / np.median(np.diff(t)))))
    k = len(t) // n * n
    tt = t[:k].reshape(-1, n)
    good = (tt[:, -1] - tt[:, 0]) < 1.6 / 48
    return tt.mean(1)[good], cube[:k].reshape(-1, n, *cube.shape[1:]).mean(1)[good]


def flatten(t, flux):
    """Divide by a two-day running median that ignores points more than 1% low."""
    base = np.array([np.median(flux[np.abs(t - u) < 1]) for u in t])
    up = flux >= base * .99
    out = np.full(len(t), np.nan)
    for i, u in enumerate(t):
        m = (np.abs(t - u) < 1) & up
        if m.sum() > 8:
            out[i] = np.median(flux[m])
    return flux / out


def main():
    images, bins, found = [], [], []
    for s, path in sectors().items():
        t, cube, x, y = load_sector(path)
        r, sky = geometry(cube, x, y)
        bg = np.median(cube[:, sky], 1)
        clean = cube - bg[:, None, None]
        ap = r <= 1.8
        flux = {a: clean[:, r <= a].sum(1) for a in APERTURES}
        ratio = bg * ap.sum() / np.median(flux[1.8])        # stray light / star light in the aperture
        for i in range(len(t)):
            images.append([s, f"{t[i]:.6f}"] + [f"{flux[a][i]:.3f}" for a in APERTURES] + [f"{ratio[i]:.3f}"])

        for kind, sec, t0 in ECLIPSES:
            if sec != s:
                continue
            w = np.abs(t - t0) < .7
            res = [fit(t[w], flux[a][w] / np.median(flux[a][w]), t0) for a in APERTURES]
            mid = res[1]
            found.append([kind, s, Time(mid[0] + BTJD0, format="jd").iso[:10], f"{mid[0]:.4f}", f"{mid[1]:.1f}",
                          f"{mid[2]:.1f}", f"{mid[3]:.1f}", f"{mid[4]:.1f}"]
                         + [v for q in (res[0], res[2]) for v in (f"{q[0]:.4f}", f"{q[2]:.1f}")])

        tb, cb = half_hours(t, cube)
        r, sky = geometry(cb, x, y)
        g = cb - np.median(cb[:, sky], 1)[:, None, None]
        rel = flatten(tb, g[:, r <= 1.8].sum(1))
        rb = np.interp(tb, t, ratio)
        for i in range(len(tb)):
            bins.append([s, f"{tb[i]:.6f}", f"{rel[i]:.5f}", f"{rb[i]:.3f}"])
        print(f"sector {s}: {len(t)} images, {len(tb)} half-hour bins, "
              f"{Time(t.min() + BTJD0, format='jd').iso[:10]} to {Time(t.max() + BTJD0, format='jd').iso[:10]}")

    for name, head, rows in (
            ("lightcurve_images.csv", ["sector", "btjd", "flux_r1.1px", "flux_r1.8px", "flux_r2.5px", "stray_to_star"], images),
            ("lightcurve_30min.csv", ["sector", "btjd", "relative_flux", "stray_to_star"], bins),
            ("eclipses.csv", ["eclipse", "sector", "date", "mid_btjd", "mid_error_min", "depth_pct", "depth_error_pct",
                              "full_width_h", "mid_btjd_r1.1px", "depth_pct_r1.1px", "mid_btjd_r2.5px", "depth_pct_r2.5px"], found)):
        with open(os.path.join(DATA, name), "w", newline="") as f:
            csv.writer(f).writerows([head] + rows)
    for row in found:
        print("  ", *row)


if __name__ == "__main__":
    main()
