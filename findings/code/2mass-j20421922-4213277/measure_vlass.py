"""Radio brightness at 3 GHz in the three VLASS epochs, for the star and for comparison sources in the same images.
usage: measure_vlass.py FOLDER_WITH_FITS_FILES   (writes vlass_fluxes.csv and vlass_pixels.csv next to this script)

The folder needs, from the Canadian Astronomy Data Centre (https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/ + name + ?CIRCLE=ra dec radius):
  nrao:VLASS/VLASS{1.1,2.1,3.1}.ql.T21t21.J204022+423000.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits   quick-look images, whole tile
  nrao:VLASS/VLASS3.1.se.T21t21.J204022+423000.06.2048.v1.I.catalog.csv                                  source list, used only to pick comparison sources
Method: each source is fitted with a point source of the shape of the image's own beam (position, height and background free) in a box of 6 arcsec."""
import sys, glob, csv, os, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import curve_fit
warnings.filterwarnings('ignore')
D, HERE = sys.argv[1], os.path.dirname(os.path.abspath(__file__))
RA, DE = 310.5800727, 42.2243570
S = []
for l in csv.reader(open(glob.glob(D + '/*catalog.csv')[0])):
    if len(l) < 40 or l[0].startswith('#'): continue
    ra, de, total, peak = float(l[4]), float(l[6]), float(l[8]) * 1e3, float(l[10]) * 1e3
    code = [x.strip() for x in l if x.strip() in ('S', 'M', 'C')][0]
    if code == 'S' and total > 2.5 and .9 < peak / total < 1.1 and np.hypot((ra - RA) * .74, de - DE) > .01: S.append((ra, de))
src = [('star', RA, DE)] + [('comparison %d' % (i + 1), *s) for i, s in enumerate(sorted(S, key=lambda s: np.hypot((s[0] - RA) * .74, s[1] - DE)))]
out, pix = [], []
for e in ('1.1', '2.1', '3.1'):
    h = fits.open(glob.glob(D + f'/VLASS{e}.ql*tt0.subim.fits')[0])[0]; H = h.header; im = np.squeeze(h.data) * 1e3; w = WCS(H).celestial
    s = abs(H['CDELT2']) * 3600; bj, bn, pa = H['BMAJ'] * 3600 / s / 2.3548, H['BMIN'] * 3600 / s / 2.3548, np.radians(H['BPA'] + 90)
    def beam(X, a, x0, y0, c):
        x, y = X; u = (x - x0) * np.cos(pa) + (y - y0) * np.sin(pa); v = -(x - x0) * np.sin(pa) + (y - y0) * np.cos(pa)
        return a * np.exp(-.5 * ((u / bj) ** 2 + (v / bn) ** 2)) + c
    for n, ra, de in src:
        x, y = map(float, w.all_world2pix(ra, de, 0)); i, j = round(x), round(y); m = 6
        if not (30 < i < im.shape[1] - 30 and 30 < j < im.shape[0] - 30): continue
        yy, xx = np.mgrid[j - m:j + m + 1, i - m:i + m + 1]; z = im[j - m:j + m + 1, i - m:i + m + 1]; r = np.hypot(xx - x, yy - y)
        big = im[j - 30:j + 31, i - 30:i + 31]; Y, X = np.mgrid[-30:31, -30:31]; ring = big[np.hypot(X, Y) > 10]; rms = 1.4826 * np.nanmedian(abs(ring - np.nanmedian(ring)))
        q = curve_fit(beam, (xx[r < 6], yy[r < 6]), z[r < 6], p0=(z[r < 2].max(), x, y, 0))[0]
        out.append((n, ra, de, e, H['DATE-OBS'][:10], round(q[0], 2), round(rms, 2), round(-(q[1] - x) * s, 2), round((q[2] - y) * s, 2)))
        if n == 'star' : pix += [(e, H['DATE-OBS'][:10], round(-(a - x) * s, 2), round((b - y) * s, 2), round(float(im[b, a]), 3)) for b in range(j - 12, j + 13) for a in range(i - 12, i + 13)]
good = [n for n, *_ in src if sum(o[0] == n for o in out) == 3]
with open(HERE + '/vlass_fluxes.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('source,ra_deg,dec_deg,epoch,date,flux_mJy,noise_mJy_per_beam,offset_east_arcsec,offset_north_arcsec'.split(',')); w.writerows(o for o in out if o[0] in good)
with open(HERE + '/vlass_pixels.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('epoch,date,east_arcsec,north_arcsec,mJy_per_beam'.split(',')); w.writerows(pix)
for o in out: print(*o)
