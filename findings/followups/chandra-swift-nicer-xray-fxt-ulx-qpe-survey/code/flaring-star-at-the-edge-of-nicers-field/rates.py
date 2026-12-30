"""rates.py FOLDER : X-ray light of AT 2024kmq and of two stars in NICER's field, visit by visit, from Swift's cleaned event files.
FOLDER holds the public files sw00016717001xpcw3po_cl.evt.gz ... sw00016717036xpcw3po_cl.evt.gz
(https://nasa-heasarc.s3.amazonaws.com/swift/data/obs/YYYY_MM/OBSID/xrt/event/). Writes rates.csv. Needs numpy and astropy.
Circle: 30 arcseconds (20 for the faint star). Sky: a ring from 70 to 120 arcseconds, without the parts closer than 60 arcseconds
to one of the other two objects. Energy: 0.3 to 8 keV, grades 0 to 12.
No correction for light outside the circle, for dead columns or for the distance from the middle of the picture."""
import csv, glob, math, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

PLACES = {'at2024kmq': (180.65525, 35.39319, 30), 'bright_star': (180.68518, 35.33592, 30), 'faint_star': (180.67571, 35.36454, 20)}

def away(ra, dec, a, b):
    return 3600 * np.hypot((ra - a) * math.cos(math.radians(b)), dec - b)

def ring(ra, dec, me):
    "which points lie in the sky ring of one object, away from the other two"
    a, b, _ = PLACES[me]; r = away(ra, dec, a, b); keep = (r > 70) & (r < 120)
    for n, (a, b, _) in PLACES.items():
        if n != me: keep &= away(ra, dec, a, b) > 60
    return keep

def ring_area(me):
    "its area in square arcseconds, from a grid of 1 arcsecond"
    a, b, _ = PLACES[me]; x, y = np.meshgrid(np.arange(-125, 126), np.arange(-125, 126))
    return int(ring(a + x / 3600 / math.cos(math.radians(b)), b + y / 3600, me).sum())

def photons(name):
    with fits.open(name) as h:
        e = h['EVENTS']; H = e.header; d = e.data
        n = {H['TTYPE%d' % i].upper(): i for i in range(1, H['TFIELDS'] + 1)}
        w = WCS(naxis=2); k = [n['X'], n['Y']]
        w.wcs.crpix = [H['TCRPX%d' % i] for i in k]; w.wcs.crval = [H['TCRVL%d' % i] for i in k]
        w.wcs.cdelt = [H['TCDLT%d' % i] for i in k]; w.wcs.ctype = ['RA---TAN', 'DEC--TAN']
        good = (d['GRADE'] <= 12) & (d['PI'] >= 30) & (d['PI'] < 800)
        ra, dec = w.all_pix2world(d['X'][good].astype(float), d['Y'][good].astype(float), 1)
        mjd = H['MJDREFI'] + H['MJDREFF'] + H['TSTART'] / 86400
        return ra, dec, H['EXPOSURE'], mjd, H['OBS_ID']

AREA = {n: ring_area(n) for n in PLACES}; rows = []; total = {n: [0, 0., 0.] for n in PLACES}
for name in sorted(glob.glob(os.path.join(sys.argv[1], 'sw00016717*po_cl.evt.gz'))):
    ra, dec, seconds, mjd, obs = photons(name)
    if seconds < 100: continue
    row = {'obsid': obs, 'mjd_start': '%.3f' % mjd, 'seconds': '%.0f' % seconds}
    for n, (a, b, radius) in PLACES.items():
        c = int((away(ra, dec, a, b) < radius).sum()); sky = ring(ra, dec, n).sum() * math.pi * radius ** 2 / AREA[n]
        total[n][0] += c; total[n][1] += sky; total[n][2] += seconds
        row[n + '_counts'] = c; row[n + '_sky'] = '%.2f' % sky
        row[n + '_per_1000s'] = '%.1f' % (1000 * (c - sky) / seconds); row[n + '_error'] = '%.1f' % (1000 * math.sqrt(c + 1) / seconds)
    rows.append(row)
rows.sort(key=lambda r: float(r['mjd_start']))
with open('rates.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'visits')
for n, (c, s, t) in total.items(): print('%-12s %4d photons in the circle, %.1f expected from the sky, %.0f seconds' % (n, c, s, t))
