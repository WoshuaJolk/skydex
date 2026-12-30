"""Cuts the small tables of this follow-up out of the public eROSITA files (needs numpy and astropy).

    python3 make_tables.py EVENTS EXPOSURE LIST

EVENTS   em01_225120_020_EventList_c010.fits.gz     (19 MB)
EXPOSURE em01_225120_022_ExposureMap_c010.fits.gz   (36 MB)
         from https://heasarc.gsfc.nasa.gov/FTP/srg/data/erosita/erass1/obs/120/225/, folders EXP_010 (EVENTS) and DET_010 (EXPOSURE)
LIST     sources of eROSITA's first catalog within 45 arcminutes of J145622 (VizieR J/A+A/682/A34/erass1-m), tab separated,
         columns IAUName, RA_ICRS, DE_ICRS, DetLike0, ML_CTS_1, ML_RATE_1, ML_FLUX_1
Writes places.csv, photons.csv and neighbors.csv beside this program.
"""
import csv
import os
import sys

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = ('J145622', 224.09512514222, -28.64806549693)      # place in eRO-ExTra (J/A+A/693/A62)
AUGUST = 6.09752e-13                                        # its light in August 2020 there


def apart(a, d, b, e):
    return np.hypot((a - b) * np.cos(np.radians(e)), d - e) * 3600


events = fits.open(sys.argv[1])['EVENTS'].data
good = ((events['PAT_TYP'] <= 15) & ((events['FLAG'].astype(np.int64) & 0xc00fff30) == 0)
        & (events['PI'] >= 200) & (events['PI'] <= 2300))
ra, dec, energy, time = (np.asarray(events[c][good], float) for c in ('RA', 'DEC', 'PI', 'TIME'))
image = fits.open(sys.argv[2])[0]
sky, exposure = WCS(image.header), image.data

listed = []
for line in open(sys.argv[3], encoding='utf-8'):
    if line.startswith('1eRASS'):
        v = line.rstrip('\n').split('\t')
        listed.append([v[0].strip()] + [float(x) if x.strip() else np.nan for x in v[1:7]])
xy = np.array([[r[1], r[2]] for r in listed])

# the ten listed sources of the tile nearest in brightness, well seen, with no neighbor within 90 arcseconds
test = []
for r in listed:
    s = apart(xy[:, 0], xy[:, 1], r[1], r[2])
    if r[3] > 10 and r[6] == r[6] and apart(r[1], r[2], 225, -30) < 1.7 * 3600 and min(s[s > 1], default=999) > 90:
        test.append(r)
test = sorted(test, key=lambda r: abs(np.log(r[6] / AUGUST)))[:10]

places = [list(TARGET) + ['', '']] + [[r[0], r[1], r[2], r[4], r[6]] for r in test]
with open(os.path.join(HERE, 'places.csv'), 'w', newline='') as f, open(os.path.join(HERE, 'photons.csv'), 'w', newline='') as g, \
        open(os.path.join(HERE, 'neighbors.csv'), 'w', newline='') as h:
    p, q, n = (csv.writer(x, lineterminator='\n') for x in (f, g, h))
    p.writerow(['place', 'ra', 'dec', 'photons_by_the_list', 'light_by_the_list', 'seconds_in_view'])
    q.writerow(['place', 'east_arcsec', 'north_arcsec', 'energy_ev', 'day_mjd'])
    n.writerow(['place', 'neighbor', 'east_arcsec', 'north_arcsec'])
    for name, a, d, counts, light in places:
        i, j = sky.all_world2pix(a, d, 0)
        p.writerow([name, a, d, counts, light, round(float(exposure[int(round(float(j))), int(round(float(i)))]), 1)])
        s = apart(ra, dec, a, d)
        for k in np.where(s < 240)[0]:
            q.writerow([name, '%.2f' % ((ra[k] - a) * np.cos(np.radians(d)) * 3600), '%.2f' % ((dec[k] - d) * 3600),
                        round(energy[k]), '%.4f' % (51543.875 + time[k] / 86400)])
        for r in listed:
            if 30 < apart(r[1], r[2], a, d) < 300:
                n.writerow([name, r[0], '%.2f' % ((r[1] - a) * np.cos(np.radians(d)) * 3600), '%.2f' % ((r[2] - d) * 3600)])
