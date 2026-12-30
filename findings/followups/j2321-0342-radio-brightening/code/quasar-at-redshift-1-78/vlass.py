"""Brightness at 3 GHz in the four VLASS passes, scaled by compact neighbors in the same pictures.
Needs numpy, scipy, astropy and the four pictures, saved as vlass/ql1.1.fits to vlass/ql4.1.fits in the working folder (names in the README).
Writes neighbors.csv and vlass.csv beside this file. Run: python3 vlass.py"""
import csv, os
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC, PASS = 350.3324037, -3.7116053, ('1.1', '2.1', '3.1', '4.1')
pic = {}
for e in PASS:
    h = fits.open('vlass/ql%s.fits' % e)[0]
    pic[e] = np.squeeze(h.data).astype('f4'), WCS(h.header).celestial, h.header

def measure(e, ra, dec, hw=9):
    """Peak and whole brightness (mJy) of a bell shape fitted at this place, and the noise around it."""
    d, w, h = pic[e]
    x, y = w.world_to_pixel_values(ra, dec)
    i, j = int(round(float(y))), int(round(float(x)))
    if min(i, j) < 40 or i > d.shape[0] - 41 or j > d.shape[1] - 41:
        return None
    c = d[i - hw:i + hw + 1, j - hw:j + hw + 1].astype(float) * 1e3
    if not np.isfinite(c).all():
        return None
    Y, X = np.mgrid[-hw:hw + 1, -hw:hw + 1]
    big = d[i - 40:i + 41, j - 40:j + 41] * 1e3
    s = 1.4826 * np.nanmedian(abs(big - np.nanmedian(big)))
    def shape(p):
        u, v = (X - p[1]) * np.cos(p[5]) + (Y - p[2]) * np.sin(p[5]), (Y - p[2]) * np.cos(p[5]) - (X - p[1]) * np.sin(p[5])
        return p[0] * np.exp(-.5 * (u ** 2 / p[3] ** 2 + v ** 2 / p[4] ** 2)) + p[6]
    m = c[hw - 3:hw + 4, hw - 3:hw + 4]
    p = least_squares(lambda p: (shape(p) - c).ravel() / s, [m.max(), 0, 0, 1.4, 1.1, .3, 0], bounds=([0, -4, -4, .7, .7, -4, -9], [1e5, 4, 4, 6, 6, 4, 9])).x
    beam = h['BMAJ'] * h['BMIN'] / w.wcs.cdelt[0] ** 2 / (8 * np.log(2))
    return p[0], p[0] * p[3] * p[4] / beam, s

d, w, _ = pic['1.1']
top = maximum_filter(np.nan_to_num(d), 15)
rows, noise = [], None
for i, j in zip(*np.where((d == top) & (d > .0025))):
    a, b = map(float, w.pixel_to_world_values(j, i))
    q = [measure(e, a, b) for e in PASS]
    if any(x is None for x in q):
        continue
    me = np.hypot((a - RA) * np.cos(np.radians(DEC)), b - DEC) * 3600 < 3
    if me:
        noise = [x[2] for x in q]
    elif q[0][1] / q[0][0] > 1.35:  # not compact
        continue
    # the two "neighbors" within 0.012 degrees of the source of 1,000 mJy are streaks of its light (seen afterwards)
    streak = d[i, j] < .1 and np.hypot((a - 350.88323) * np.cos(np.radians(DEC)), b + 3.2847) < .012
    kind = 'J2321-0342' if me else 'streak' if streak else 'over 5 mJy' if d[i, j] > .005 else 'fainter'
    rows.append([kind, '%.5f' % a, '%.5f' % b] + ['%.5f' % x for r in q for x in r[:2]])
with open(os.path.join(HERE, 'neighbors.csv'), 'w', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow(['kind', 'ra', 'dec'] + ['%s_%s' % (k, e) for e in PASS for k in ('peak', 'whole')])
    out.writerows(rows)

# scale: the middle value of the neighbors against pass 1. Error: their scatter (at least 5 in 100) and the noise
t = [r for r in rows if r[0] == 'J2321-0342'][0]
table = []
for n, e in enumerate(PASS):
    line = [e, pic[e][2]['DATE-OBS'][:10], '%.3f' % noise[n]]
    for k in (0, 1):
        v = float(t[3 + 2 * n + k])
        q = np.array([float(r[3 + 2 * n + k]) / float(r[3 + k]) for r in rows if r[0] == 'over 5 mJy'])
        m = np.median(q)
        s = 1.4826 * np.median(abs(q / m - 1))
        line += ['%.2f' % v, '%.3f' % m, '%.3f' % s, '%.2f' % (v / m), '%.2f' % (np.hypot(max(s, .05) * v, noise[n]) / m)]
    table.append(line)
    print(*line)
with open(os.path.join(HERE, 'vlass.csv'), 'w', newline='') as f:
    out = csv.writer(f, lineterminator='\n')
    out.writerow(['pass', 'day', 'noise_mJy'] + ['%s_%s' % (k, x) for k in ('peak', 'whole') for x in ('raw_mJy', 'neighbors_middle', 'neighbors_scatter', 'scaled_mJy', 'error_mJy')])
    out.writerows(table)
