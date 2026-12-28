"""Three DECam i-band images of the place on the same brightness scale (needs the raw images).
    python make_cutouts.py 2013.fits.fz 2015.fits.fz 2018.fits.fz <output folder>      zero points from decam.csv's measurement: the star field is scaled on REFCAT2 stars in the image"""
import sys, warnings, numpy as np, pandas as pd; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from PIL import Image
RA, DE = 159.261330, -37.488402; CD = np.cos(np.radians(DE)); C = pd.read_csv(sys.argv[5]); S = 36; n = 512
for f, lab in zip(sys.argv[1:4], ('i2013', 'i2015', 'i2018')):
    h = [q for q in fits.open(f) if q.data is not None and q.data.ndim == 2][0]; D = h.data.astype('f4'); w = WCS(h.header); x, y = w.all_world2pix(C.RA_ICRS.to_numpy(), C.DE_ICRS.to_numpy(), 0); m = C.imag.to_numpy(); ok = (m > 16.5) & (m < 19.5) & (x > 30) & (y > 30) & (x < D.shape[1] - 30) & (y < D.shape[0] - 30); z = []; ox = []; oy = []
    for u, v, q in zip(x[ok], y[ok], m[ok]):
        i, j = int(round(u)), int(round(v)); d = D[j - 25:j + 26, i - 25:i + 26]; yy, xx = np.mgrid[-25:26, -25:26]; r = np.hypot(xx, yy); d = d - np.median(d[r > 15]); s = d[r < 10].sum()
        if s > 0: z.append(q + 2.5 * np.log10(s)); k = r < 6; ox.append((d * xx)[k].sum() / d[k].sum() + i - u); oy.append((d * yy)[k].sum() / d[k].sum() + j - v)
    zp = np.median(z); g = (np.arange(n) + .5) / n * S - S / 2; gx, gy = np.meshgrid(-g, -g); u, v = w.all_world2pix(RA + gx.ravel() / 3600 / CD, DE + gy.ravel() / 3600, 0); I = map_coordinates(D, [v + np.median(oy), u + np.median(ox)], order=1, cval=np.nan).reshape(n, n) * 10**(-.4 * (zp - 23.9)); I -= np.nanmedian(I); sg = 1.4826 * np.nanmedian(abs(I)); print(lab, 'zero point', round(zp, 2), 'noise per pixel, uJy', round(sg, 3), 'shift', np.median(ox).round(2), np.median(oy).round(2))
    I = np.arcsinh(np.clip((I + .06) / .04, 0, None)) / np.arcsinh(60); Image.fromarray((255 * np.clip(np.nan_to_num(I), 0, 1)).astype('u1')).convert('RGB').save(f'{sys.argv[4]}/{lab}.webp', quality=82, method=6)
