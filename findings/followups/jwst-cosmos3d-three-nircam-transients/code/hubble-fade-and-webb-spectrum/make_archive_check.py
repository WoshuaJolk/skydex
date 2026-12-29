"""make_archive_check.py FOLDER : the same r = 0.2 arcsec apertures on the archive's combined F606W images (jffufc010_drc.fits of 4 December, jffufu010_drc.fits of 17 December 2025),
for the transient and for the comparison galaxies of hubble_stamps.npz. Writes archive_combined.csv (nJy)."""
import sys, numpy as np, warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
Z = np.load('hubble_stamps.npz'); rd = Z['F606W_radec']; sh = Z['F606W_shift']; out = [rd[:, 0], rd[:, 1]]
for f, s in (('jffufc010_drc.fits', sh[:2]), ('jffufu010_drc.fits', sh[2:])):
    h = fits.open(sys.argv[1] + '/' + f, memmap=True); q = h[1]; w = WCS(q.header); g = q.header if 'PHOTFLAM' in q.header else h[0].header; k = g['PHOTFLAM'] * g['PHOTPLAM'] ** 2 / 2.99792458e18 * 1e32; px = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; v = []
    for a, b in rd[:, :2]:
        best = np.nan
        x, y = w.all_world2pix(a, b, 0); i, j = int(round(float(x))), int(round(float(y))); c = np.array(q.data[j - 18:j + 19, i - 18:i + 19], float); yy, xx = np.mgrid[j - 18:j + 19, i - 18:i + 19]
        if c.shape != (37, 37): v.append(np.nan); continue
        r0 = np.hypot(xx - x, yy - y) * px; c = c - np.nanmedian(c[(r0 > .4) & (r0 < .75)])
        for dx in np.arange(-6, 6.1, .5):                                  # best place within 0.3 arcsec, so that a shifted image is not punished
            for dy in np.arange(-6, 6.1, .5):
                if np.hypot(dx, dy) > 6: continue
                t = np.nansum(c * np.clip(.2 / px + .5 - np.hypot(xx - x - dx, yy - y - dy), 0, 1)) * k; best = np.nanmax([best, t])
        v.append(best)
    out.append(np.array(v)); print(f, h[0].header.get('NDRIZIM'), 'transient %.0f nJy' % v[0])
np.savetxt('archive_combined.csv', np.array(out).T, delimiter=',', fmt=['%.7f', '%.7f', '%.1f', '%.1f'], header='ra,dec,combined_4_December_nJy,combined_17_December_nJy', comments='')
