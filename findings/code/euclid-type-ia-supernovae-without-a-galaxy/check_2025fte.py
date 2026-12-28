"""SN 2025fte: is there a source at its place in the public DECam pictures of 21 February to 18 April 2025?
Needs numpy, scipy, astropy and the pictures listed in sn2025fte_decam.csv: one detector each, from the NOIRLab Astro Data Archive
(https://astroarchive.noirlab.edu/api/retrieve/MD5SUM/?hdus=0,20), saved as FOLDER/MD5SUM.fits.fz.
usage: python check_2025fte.py FOLDER   -> rewrites sn2025fte_decam.csv"""
import csv
import sys
import warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter

warnings.filterwarnings('ignore')
RA, DEC = 150.31089082, 1.96151357
yy, xx = np.indices((121, 121))


def measure(im, x, y):
    """flux and error in a circle of 4 pixels (1.05 arcsec), and the narrow width of what is there (rms, pixels)"""
    i, j = int(round(x)), int(round(y))
    c = im[j - 60:j + 61, i - 60:i + 61]
    r = np.hypot(xx - 60 - (x - i), yy - 60 - (y - j))
    ring = c[(r > 20) & (r < 50)]
    sky = np.median(ring)
    noise = 1.4826 * np.median(abs(ring - sky))
    near = r <= 4
    light = np.clip(c - sky, 0, None) * (r < 5)
    cx, cy = (light * xx).sum() / light.sum(), (light * yy).sum() / light.sum()
    w = light * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / 8)
    a, b, k = ((w * u).sum() / w.sum() for u in ((xx - cx) ** 2, (yy - cy) ** 2, (xx - cx) * (yy - cy)))
    return c[near].sum() - sky * near.sum(), 1.15 * noise * near.sum() ** .5, max((a + b) / 2 - np.hypot((a - b) / 2, k), 0) ** .5


rows = list(csv.DictReader(open('sn2025fte_decam.csv')))
for row in rows:
    h = fits.open(f"{sys.argv[1]}/{row['md5sum']}.fits.fz")
    q = h[1]
    im = q.data.astype(float)
    x, y = map(float, WCS(q.header).all_world2pix(RA, DEC, 0))
    # stars of the same picture: share of light inside the circle, and their width
    box = im[int(y) - 1000:int(y) + 1000, int(x) - 900:int(x) + 900]
    mid = np.median(box)
    s = 1.4826 * np.median(abs(box - mid))
    peaks = np.argwhere((box == maximum_filter(box, 81)) & (box > mid + 100 * s) & (box < mid + 1500 * s))
    share, width = [], []
    for v, u in peaks:
        if not (70 < v < box.shape[0] - 70 and 70 < u < box.shape[1] - 70):
            continue
        c = box[v - 60:v + 61, u - 60:u + 61]
        r = np.hypot(xx - 60, yy - 60)
        c = c - np.median(c[(r > 22) & (r < 50)])
        share.append(c[r <= 4].sum() / c[r <= 15].sum())
        width.append(measure(box, u, v)[2])
    share, width = np.array(share), np.array(width)
    stars = (width > .9) & (width < np.percentile(width[width > .9], 50))  # leaves out cosmic-ray hits and galaxies
    f, e, narrow = measure(im, x, y)
    zero = h[0].header['MAGZERO'] + 2.5 * np.log10(np.median(share[stars]))
    row.update(utc=h[0].header['DATE-OBS'][:16], band=h[0].header['FILTER'][0], signal_to_noise=round(f / e, 1),
               magnitude=round(zero - 2.5 * np.log10(f), 2) if f > 5 * e else '', limit_5sigma=round(zero - 2.5 * np.log10(5 * e), 1),
               width_pixels=round(narrow, 2) if f > 5 * e else '', width_of_stars_pixels=round(np.median(width[stars]), 2))
    print(row)
rows.sort(key=lambda r: r['utc'])
w = csv.DictWriter(open('sn2025fte_decam.csv', 'w'), 'utc band signal_to_noise magnitude limit_5sigma width_pixels width_of_stars_pixels note md5sum'.split(), lineterminator='\n')
w.writeheader()
w.writerows(rows)
