"""Our photometry of the asteroid in public ZTF images (needs the images; shows the method behind ztf_images.csv).
usage: measure_ztf_images.py IMAGE.fits STARS.tsv RA DEC      RA, DEC: predicted place of the asteroid at mid-exposure, degrees
IMAGE: a 240 arcsec cut-out of a science image from https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/ (names in ztf_images.csv)
STARS: Pan-STARRS DR1 stars around it (VizieR II/349) with columns RAJ2000, DEJ2000, gmag, rmag, rKmag
Asteroid and stars get the same aperture (radius 2.6 pixels); colour term from the image header, asteroid g-r = 0.52."""
import sys, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
f, stars, ra, dec = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
h = fits.open(f)[0]; im = h.data.astype(float); w = WCS(h.header); T = pd.read_csv(stars, sep='\t', comment='#'); Y, X = np.indices(im.shape); g = '_zg_' in f
def aperture(x, y, R=2.6):
    r = np.hypot(X - x, Y - y); k = r < R + .5; wt = np.clip(R + .5 - r[k], 0, 1); b = im[(r > 8) & (r < 16)]; b = b[np.isfinite(b)]; m = np.median(b)
    q = b[np.abs(b - m) < 3 * 1.4826 * np.median(np.abs(b - m))]; sky = 2.5 * np.median(q) - 1.5 * q.mean(); return (wt * (im[k] - sky)).sum(), q.std() * np.sqrt((wt**2).sum())
def centre(x, y):
    for _ in range(4):
        r = np.hypot(X - x, Y - y); k = r < 3; v = np.clip(im[k] - np.nanmedian(im[(r > 6) & (r < 12)]), 0, None)
        if not v.sum() > 0: break
        x, y = (v * X[k]).sum() / v.sum(), (v * Y[k]).sum() / v.sum()
    return x, y
xs, ys = w.all_world2pix(T.RAJ2000.values, T.DEJ2000.values, 0); cc = h.header['CLRCOEFF']; Z = []
for x, y, s in zip(xs, ys, T.itertuples()):
    if not (12 < x < im.shape[1] - 12 and 12 < y < im.shape[0] - 12 and 14.8 < s.rmag < 19.3 and .2 < s.gmag - s.rmag < 1.2 and s.rmag - s.rKmag < .06): continue
    d = np.hypot(xs - x, ys - y)
    if ((d > .5) & (d < 8) & (T.rmag.values < s.rmag + 2.5)).any(): continue
    F, e = aperture(*centre(x, y))
    if F > 8 * e: Z.append(((s.gmag if g else s.rmag) + 2.5 * np.log10(F) - cc * (s.gmag - s.rmag), 1.09 * e / F))
Z = np.array(Z); z0 = np.median(Z[:, 0]); k = np.abs(Z[:, 0] - z0) < .15; zp = np.average(Z[k, 0], weights=1 / (Z[k, 1]**2 + .015**2))
x0, y0 = w.all_world2pix(ra, dec, 0); x, y = centre(x0, y0); F, e = aperture(x, y); e = np.hypot(e, np.sqrt(max(F, 0) / h.header.get('GAIN', 6.2)))
print('mag %.3f +- %.3f, %d comparison stars, %.2f arcsec from the predicted place' % (zp - 2.5 * np.log10(F) + cc * .52, np.sqrt((1.0857 * e / F)**2 + Z[k, 0].std()**2 / k.sum() + .015**2), k.sum(), np.hypot(x - x0, y - y0) * 1.01))
