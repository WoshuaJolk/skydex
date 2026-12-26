"""How strongly each catalogued star, and the target, stands out on the photographic plates. Writes plates.csv.
Needs (not attached): Digitized Sky Survey cut-outs of 6 arcmin around the star from the IRSA Finder Chart service in raw/fc_<plate>.fits. The service returns only the plate whose centre is nearest;
for XP807, XP735, XI735 and XI807 ask for a wide cut-out (44 to 60 arcmin) centred 18 to 34 arcmin away, beyond the edge of the plate field, and crop it. Also the IGAPS DR1 table (VizieR V/165) around the star in raw/igaps.csv with columns ra, dec, g, r, i. Usage: plate_peaks.py [folder with the raw files]"""
import sys, warnings, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates
warnings.filterwarnings('ignore')
raw = sys.argv[1] if len(sys.argv) > 1 else 'raw'; RA, DE = 283.241496, 7.293282; cat = pd.read_csv(f'{raw}/igaps.csv'); out = []
for plate, band, lo, hi in (('XE571', 'r', 14, 21), ('XP808', 'r', 15, 21.5), ('XJ808', 'g', 15, 22.5), ('XP807', 'r', 15, 21.5), ('XP735', 'r', 15, 21.5), ('XI735', 'i', 13, 20), ('XI807', 'i', 13, 20), ('XI808', 'i', 13, 20)):
    h = fits.open(f'{raw}/fc_{plate}.fits')[0]; w = WCS(h.header); im = h.data.astype(float); ps = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600
    g = gaussian_filter(im, 1.3/ps); ny, nx = g.shape; n = max(int(round(30/ps)), 8)                      # sky: median in blocks of about 30 arcsec, smoothly joined
    by, bx = range(0, ny, n), range(0, nx, n); m = np.array([[np.median(g[y:y+n, x:x+n]) for x in bx] for y in by]); yy, xx = np.mgrid[:ny, :nx]
    g = g - map_coordinates(m, [(yy-n/2)/n, (xx-n/2)/n], order=1, mode='nearest'); sd = 1.4826*np.median(abs(g-np.median(g)))
    s = np.arange(-1.2, 1.3, .6)/ps; peak = lambda x, y: max(map_coordinates(g, [[y+b], [x+a]], order=1)[0] for a in s for b in s)/sd
    q = cat[np.isfinite(cat[band])]; x, y = w.all_world2pix(q.ra, q.dec, 0); mag = q[band].values; X = np.c_[(q.ra-RA)*np.cos(np.radians(DE)), q.dec-DE]*3600
    for i in range(len(q)):
        if not (lo <= mag[i] < hi and 8 < x[i] < nx-9 and 8 < y[i] < ny-9): continue
        d = np.hypot(*(X-X[i]).T); d[i] = 99
        if np.hypot(*X[i]) < 1.5 or ((d < 6) & (mag < mag[i]+1)).any(): continue                         # alone within 6 arcsec
        out.append((plate, h.header['DATE-OBS'][:10], 'field star', round(q.ra.iloc[i], 6), round(q.dec.iloc[i], 6), band, mag[i], round(q.r.iloc[i]-q.i.iloc[i], 2), round(peak(x[i], y[i]), 1)))
    px, py = w.all_world2pix(RA, DE, 0); out.append((plate, h.header['DATE-OBS'][:10], 'target', RA, DE, band, np.nan, np.nan, round(peak(float(px), float(py)), 1)))
pd.DataFrame(out, columns='plate,date,what,ra,dec,band,igaps_mag,igaps_r_minus_i,peak_sigma'.split(',')).to_csv('plates.csv', index=False)
