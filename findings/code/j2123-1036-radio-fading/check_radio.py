#!/usr/bin/env python3
"""Radio brightness of the galaxy WISEA J212307.25-103648.9 (RBS 1742) in three public sky surveys.

Reads the survey maps as FITS HiPS tiles from the CDS server. For each map it prints the
peak at the galaxy and the local noise, and for the sharp RACS maps also the brightness
at the galaxy after blurring them to the 45-arcsec beam of NVSS.
Needs numpy, scipy, astropy, astropy-healpix.
"""
import csv, io, os, urllib.request
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy_healpix import HEALPix
from scipy.ndimage import gaussian_filter

RA, DEC = 320.7802083, -10.6136111      # position of the galaxy (CRATES, VLA)
BASE = "https://alasky.cds.unistra.fr/"
MAPS = [("NVSS 1.4 GHz (1993-1996)", "NVSS/intensity", 5, 45.0),          # name, path, order, beam (arcsec)
        ("RACS-low 0.8875 GHz (2019-2020)", "CASDA/CSIRO_P_RACS_low_I", 7, 25.0),
        ("RACS-mid 1.3675 GHz (2020-2022)", "CASDA/CSIRO_P_RACS_mid_I", 7, 9.5)]
STEP, HALF = 1.5, 240.0                # resampling grid, arcsec

def tile(path, order, npix):
    url = f"{BASE}{path}/Norder{order}/Dir{npix // 10000 * 10000}/Npix{npix}.fits"
    with urllib.request.urlopen(url, timeout=90) as r:
        return fits.open(io.BytesIO(r.read()), ignore_missing_end=True)[0].data.astype(float)

def bits(p, shift):
    return sum(((p >> (2 * b + shift)) & 1) << b for b in range(9))

def cutout(path, order):
    x = np.arange(-HALF, HALF + STEP / 2, STEP)
    X, Y = np.meshgrid(-x, x)
    c = SkyCoord(RA * u.deg, DEC * u.deg).spherical_offsets_by(X.ravel() * u.arcsec, Y.ravel() * u.arcsec)
    p = HEALPix(2 ** (order + 9), order="nested").lonlat_to_healpix(c.ra, c.dec)
    out = np.full(p.size, np.nan)
    for t in np.unique(p >> 18):
        m = (p >> 18) == t
        q = p[m] & (2 ** 18 - 1)
        out[m] = tile(path, order, int(t))[511 - bits(q, 0), bits(q, 1)]
    return out.reshape(X.shape) * 1e3, np.hypot(X, Y)

mad = lambda v: 1.4826 * np.nanmedian(np.abs(v - np.nanmedian(v)))
rows = []
for name, path, order, beam in MAPS:
    g, r = cutout(path, order)
    row = [name, round(np.nanmax(g[r < 8]), 2), round(mad(g[r > 90]), 2), "", ""]
    if beam < 45:
        s = gaussian_filter(np.nan_to_num(g), np.sqrt(45**2 - beam**2) / 2.3548 / STEP) * 45**2 / beam**2
        row[3:] = [round(s[r.argmin() // r.shape[1], r.argmin() % r.shape[1]], 2), round(mad(s[r > 90]), 2)]
    rows.append(row)
    print(f"{name:34s} peak {row[1]:6.2f}  noise {row[2]:5.2f}  at 45 arcsec: {row[3]} +- {row[4]}")
n, m = rows[0], rows[2]
print(f"Drop at the NVSS resolution: {n[1]/m[3]:.0f}; 3-sigma lower limit {(n[1]-3*n[2])/(m[3]+3*m[4]):.0f}")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_values.csv")
with open(out, "w", newline="") as f:
    csv.writer(f).writerows([["survey", "peak_mJy_beam", "local_noise", "at_45arcsec_mJy_beam", "noise_45arcsec"], *rows])
