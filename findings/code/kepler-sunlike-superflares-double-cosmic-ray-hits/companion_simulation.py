#!/usr/bin/env python3
"""Third round: how many small companions of our stars would Gaia DR4 leave unnoticed?

Draws one companion per star with the usual statistics of Sun-like stars (log-normal periods, flat mass ratio from 0.1,
Raghavan et al. 2010), places it on the sky and lets gaiamock (El-Badry et al. 2024, called as a library) predict what Gaia sees.
Needs numpy, pandas, gaiamock. Usage: python3 companion_simulation.py STARS.csv OUT.csv
STARS.csv has the columns ra, dec, parallax (mas), g_mag. A companion counts as marked when RUWE is above 1.4 or two peaks
show in at least 5% of the passages. third_round.json holds the shares found for 23,978 systems.
"""
import sys

import gaiamock.gaiamock as gm
import numpy as np
import pandas as pd

MASS = [0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1]
ABS_G = [17, 14.9, 13.2, 12.2, 11.0, 10.1, 9.2, 8.1, 7.1, 6.1, 5.35, 4.65, 4.2]


def one(ra, dec, parallax, g_mag, seed, library):
    r = np.random.default_rng(seed)
    np.random.seed(seed)
    m1, m2 = 1.0, r.uniform(0.1, 1.0)
    log_p = r.normal(5.03, 2.28)
    while not 0.5 < log_p < 9.5:
        log_p = r.normal(5.03, 2.28)
    period = 10**log_p
    ecc = 0 if period < 12 else r.uniform(0, 0.9)
    inc = np.arccos(r.uniform(-1, 1))
    node, peri = r.uniform(0, 2 * np.pi, 2)
    mean = r.uniform(0, 2 * np.pi)
    e = mean
    for _ in range(60):
        e -= (e - ecc * np.sin(e) - mean) / (1 - ecc * np.cos(e))
    au = ((period / 365.25) ** 2 * (m1 + m2)) ** (1 / 3)
    true = 2 * np.arctan2(np.sqrt(1 + ecc) * np.sin(e / 2), np.sqrt(1 - ecc) * np.cos(e / 2))
    sep = au * (1 - ecc * np.cos(e)) * np.sqrt(1 - (np.sin(true + peri) * np.sin(inc)) ** 2) * parallax / 1e3
    fainter = np.interp(m2, MASS, ABS_G) - np.interp(m1, MASS, ABS_G)
    ruwe, peaks = 1.0, 0.0
    if sep < 1.2:
        scan = np.array(gm.get_gost_one_position(ra, dec, "dr4")["scanAngle[rad]"])
        along = np.abs(sep * np.cos(scan - r.uniform(0, 2 * np.pi)))
        peaks = 100 * np.mean((along > 0.1) & (along < 0.53) & (fainter < 1 + 8.75 * (along - 0.1)))
        track = gm.predict_astrometry_luminous_binary(ra, dec, parallax, 0, 0, m1, m2, period, r.uniform(0, period), ecc, node, inc, peri, g_mag, 10 ** (-0.4 * fainter), "dr4", library, do_blending_noise=(sep > 0.12) & (peaks > 5))
        ruwe = gm.check_ruwe(*track)[0]
    return m2, sep, fainter, ruwe, peaks


if __name__ == "__main__":
    stars, lib = pd.read_csv(sys.argv[1]), gm.read_in_C_functions()
    out = pd.DataFrame([one(*s, 1000 + i, lib) for i, s in enumerate(stars[["ra", "dec", "parallax", "g_mag"]].values.tolist())], columns=["mass", "separation", "fainter_by", "ruwe", "two_peaks_percent"])
    out["marked"] = (out.ruwe > 1.4) | (out.two_peaks_percent >= 5) | out.ruwe.isna()
    out.to_csv(sys.argv[2], index=False)
    small = out.mass.between(0.3, 0.75) & (out.separation < 0.6)
    print(f"{len(out)} systems: {(small & ~out.marked).mean():.3f} hidden and {(small & out.marked).mean():.3f} marked companions of 0.3 to 0.75 solar masses inside 0.6 arcsec")
