#!/usr/bin/env python3
"""Radio brightness of the galaxy WISEA J041116.24-014148.2 in three public sky surveys.

Reads the survey maps as FITS HiPS tiles from the CDS server and prints the peak
within a few pixels of the galaxy, and the local noise.
Tiles are resampled, so peaks in the sharp RACS maps come out 5-20% below the
catalogue values quoted in the entry. Needs numpy, astropy, astropy-healpix.
"""
import csv, io, os, urllib.request
import numpy as np
import astropy.units as u
from astropy.io import fits
from astropy_healpix import HEALPix

RA, DEC = 62.8176996, -1.6967484       # the galaxy in AllWISE
BASE = "https://alasky.cds.unistra.fr/"
MAPS = [("NVSS 1.4 GHz (1993-1996)", "NVSS/intensity", 5),
        ("RACS-low 0.8875 GHz (2019-2020)", "CASDA/CSIRO_P_RACS_low_I", 7),
        ("RACS-mid 1.3675 GHz (2020-2022)", "CASDA/CSIRO_P_RACS_mid_I", 7)]

def bits(p, shift):
    return sum(((p >> (2 * b + shift)) & 1) << b for b in range(9))

rows = []
for name, path, order in MAPS:
    npix = int(HEALPix(2**order, order="nested").lonlat_to_healpix(RA * u.deg, DEC * u.deg))
    url = f"{BASE}{path}/Norder{order}/Dir{npix // 10000 * 10000}/Npix{npix}.fits"
    with urllib.request.urlopen(url, timeout=90) as r:
        d = fits.open(io.BytesIO(r.read()), ignore_missing_end=True)[0].data.astype(float)
    p = int(HEALPix(2**order * 512, order="nested").lonlat_to_healpix(RA * u.deg, DEC * u.deg)) - npix * 4**9
    i, j = 511 - bits(p, 0), bits(p, 1)
    peak = np.nanmax(d[max(i - 2, 0):i + 3, max(j - 2, 0):j + 3])
    w = d[max(i - 40, 0):i + 41, max(j - 40, 0):j + 41]
    noise = 1.4826 * np.nanmedian(np.abs(w - np.nanmedian(w)))
    rows.append([name, round(peak * 1e3, 2), round(noise * 1e3, 2)])
    print(f"{name:34s} peak {peak*1e3:6.2f} mJy/beam   local noise {noise*1e3:5.2f}")
ceiling = max(rows[0][1], 0) + 3 * rows[0][2]
print(f"RACS-mid map peak / NVSS 3-sigma ceiling ({ceiling:.2f} mJy/beam): > {rows[2][1] / ceiling:.1f}")
print(f"RACS-mid catalogue peak (14.06) / NVSS ceiling: > {14.06 / ceiling:.1f}")
print(f"RACS-mid catalogue peak (14.06) / NVSS catalogue (2.3): {14.06 / 2.3:.1f}")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_values.csv")
with open(out, "w", newline="") as f:
    csv.writer(f).writerows([["survey", "peak_mJy_beam", "local_noise_mJy_beam"], *rows])
