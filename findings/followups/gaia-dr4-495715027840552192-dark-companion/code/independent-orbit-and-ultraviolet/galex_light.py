"""Ultraviolet light at the star: GALEX counts of 2006 January 2 (tile AIS_50_sg35) around Gaia DR4 495715027840552192.

galex_counts.csv holds the photon counts of 31 x 31 pixels (1.5 arcsec) in the near-UV (114 s at the star) and far-UV (133 s); dx, dy are
arcsec from the star's Gaia place in 2006.9 along the image axes, after a shift of 0.2 and 0.3 arcsec from 31 bright field stars.
Fits a flat sky and point sources to the counts by maximum likelihood.  Needs numpy, scipy and pandas; takes seconds.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
EXPOSURE, ZERO, FWHM = dict(near=114.0, far=133.0), dict(near=20.08, far=18.82), dict(near=5.5, far=4.9)
# far-UV counts for each near-UV count of a hot companion behind the star's dust: black body, Fitzpatrick (1999) dust with E(B-V) 0.36 to 0.49, GALEX response
FAR_PER_NEAR = {20000: (.24, .23), 30000: (.38, .37), 50000: (.53, .51), 100000: (.65, .64)}
d = pd.read_csv(HERE / "galex_counts.csv")


def fitter(band, reach=19.5):
    q = d[(d.band == band) & (np.hypot(d.dx_arcsec, d.dy_arcsec) < reach)]; x, y, c = (q[k].to_numpy(float) for k in ("dx_arcsec", "dy_arcsec", "counts")); s = FWHM[band] / 2.355

    def stat(sky, sources):                                       # Cash statistic of a sky level and (counts, dx, dy) sources
        m = np.full(len(c), max(sky, 1e-6))
        for n, a, b in sources:
            m = m + n * 2.25 / (2 * np.pi * s * s) * np.exp(-((x - a) ** 2 + (y - b) ** 2) / 2 / s ** 2)
        return 2 * np.sum(m - c * np.log(m))
    return stat, c.mean()


def best(f, starts):
    return min((minimize(f, s, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-4, fatol=1e-5)) for s in starts), key=lambda r: r.fun)


def upper(stat, sky, level):                                      # counts at the star below which that share of the likelihood lies
    n = np.arange(0, 45, .25); c = np.array([min(stat(k * sky, [(v, 0, 0)]) for k in np.linspace(.6, 1.4, 41)) for v in n]); p = np.exp(-(c - c.min()) / 2); return np.interp(level, np.cumsum(p) / p.sum(), n)


if __name__ == "__main__":
    for band in ("near", "far"):
        stat, sky = fitter(band); mag = lambda n: ZERO[band] - 2.5 * np.log10(n / EXPOSURE[band]); s0 = best(lambda q: stat(abs(q[0]), []), [[sky]]).fun
        a = best(lambda q: stat(abs(q[0]), [(max(q[1], 0), 0, 0)]), [[sky, 3], [sky, 12]]); u = upper(stat, sky, .95)
        print("%s-UV, source at the star's place: %.1f counts, better than none by %.1f; below %.1f counts (95%%), fainter than AB %.1f" % (band, max(a.x[1], 0), s0 - a.fun, u, mag(u)))
        if band == "near":
            b = best(lambda q: stat(abs(q[0]), [(max(q[1], 0), q[2], q[3])]) if np.hypot(q[2], q[3]) < 9 else 1e9, [[sky, 15, r * np.cos(t), r * np.sin(t)] for r in (1, 4) for t in np.arange(0, 6.2, .8)])
            print("near-UV, source with its place free: %.1f counts, %.1f arcsec from the star, better than none by %.1f" % (b.x[1], np.hypot(*b.x[2:]), s0 - b.fun)); near = a.x[1]
        else:
            for T, r in FAR_PER_NEAR.items():
                print("a companion of %6d K giving all the near-UV light would give %.1f to %.1f far-UV counts" % (T, near * min(r), near * max(r)))
