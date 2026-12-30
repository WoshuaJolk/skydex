#!/usr/bin/env python3
"""Radio brightness of the radio source VLASS1QLCIR J055039.42-172643.0 in three public sky surveys.

Reads the survey maps as FITS HiPS tiles from the CDS server and prints, for each map, the
peak within 8 arcsec of the source and the local noise. These are peaks per beam of resampled
maps, which read somewhat below the catalogue values used in the text.
Needs numpy, astropy, astropy-healpix.
"""
import csv, io, os, urllib.request
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy_healpix import HEALPix

RA, DEC = 87.6642568, -17.4453897     # Gaia DR3 position of the object
BASE = "https://alasky.cds.unistra.fr/"
MAPS = [("NVSS 1.4 GHz (1993-1996)", "NVSS/intensity", 5),          # name, path, order
        ("RACS-low 0.8875 GHz (2019-2020)", "CASDA/CSIRO_P_RACS_low_I", 7),
        ("RACS-mid 1.3675 GHz (2020-2022)", "CASDA/CSIRO_P_RACS_mid_I", 7)]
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
for name, path, order in MAPS:
    g, r = cutout(path, order)
    rows.append([name, round(np.nanmax(g[r < 8]), 2), round(mad(g[r > 90]), 2)])
    print(f"{name:34s} peak {rows[-1][1]:6.2f}  noise {rows[-1][2]:5.2f} mJy/beam")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_values.csv")
with open(out, "w", newline="") as f:
    csv.writer(f).writerows([["survey", "peak_mJy_beam", "local_noise_mJy_beam"], *rows])
