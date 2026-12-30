"""Brightness of one star in DECam images, relative to its neighbours in the same images.

python3 decam_photometry.py FRAMES_DIR PREFIX BAND RA DEC GAIA_CSV [RA,DEC of a check star]

FRAMES_DIR  one CCD per file, <PREFIX>_<BAND>_<date>_<time>.fits.fz, instrument-calibrated images
            from the NOIRLab Astro Data Archive (cut to the CCD that holds the star)
GAIA_CSV    columns RA_ICRS, DE_ICRS, RPmag: Gaia DR3 stars within 5 arcmin, G < 19 (VizieR I/355)
Prints CSV: file, year, exposure_s, fwhm_arcsec, mag_diff (instrumental, on the common scale of the
comparison stars), mag_err, scatter of the comparison stars, their number, check star.
Aperture radius: 4 pixels (1.05 arcsec) or the seeing width, whichever is larger; or set APERTURE_ARCSEC.
"""
import csv, glob, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore')
PIX = 0.263

def aperture(D, x, y, r, gain):
    x0, y0, R = int(round(x)), int(round(y)), int(r + 26)
    if x0 - R < 0 or y0 - R < 0 or x0 + R >= D.shape[1] or y0 + R >= D.shape[0]: return np.nan, np.nan, np.nan
    s = D[y0-R:y0+R+1, x0-R:x0+R+1]; yy, xx = np.indices(s.shape); cx, cy = x - x0 + R, y - y0 + R
    d = np.hypot(xx - cx, yy - cy); ring = s[(d > 16) & (d < 25)]; sky = np.nanmedian(ring); sd = 1.4826*np.nanmedian(abs(ring - sky))
    for _ in range(4):
        w = np.clip(s - sky, 0, None)*(np.hypot(xx - cx, yy - cy) < 5); cx, cy = (w*xx).sum()/w.sum(), (w*yy).sum()/w.sum()
    n = 5; f = 0; sub = (np.arange(n) + .5)/n - .5
    for a in sub:
        for b in sub: f += np.nansum((s - sky)[np.hypot(xx + a - cx, yy + b - cy) < r])/n**2
    return f, np.sqrt(max(f, 0)/gain + np.pi*r*r*sd**2), s[np.hypot(xx - cx, yy - cy) < 4].max()

def main():
    d, k, band, ra, de, cat = sys.argv[1:7]; ra, de = float(ra), float(de); chk = [tuple(map(float, a.split(','))) for a in sys.argv[7:]]
    G = []
    for r in csv.DictReader(open(cat)):
        try: G.append((float(r['RA_ICRS']), float(r['DE_ICRS']), float(r['RPmag'])))
        except ValueError: pass
    G = np.array(G); c = np.cos(np.radians(de)); X = np.c_[(G[:, 0] - ra)*c, G[:, 1] - de]*3600
    iso = np.array([(10**(-.4*(G[:, 2] - g[2])))[(np.hypot(*(X - x).T) > .01) & (np.hypot(*(X - x).T) < 4)].sum() for g, x in zip(G, X)])  # light of neighbours within 4 arcsec
    comp = G[(np.hypot(*X.T) > 12) & (iso < .02) & (G[:, 2] > 13.3) & (G[:, 2] < 17.3)]
    T, M = [], []
    for fn in sorted(glob.glob(f'{d}/{k}_{band}_*.fits.fz')):
        h = fits.open(fn); H = h[0].header; e = [x for x in h if x.data is not None and x.data.ndim == 2][0]; D = e.data.astype(float); W = WCS(e.header)
        get = lambda q, z: e.header.get(q, H.get(q, z)); fw = float(get('FWHM', 5)); fw = fw if 2 < fw < 15 else 5.
        r = float(os.environ['APERTURE_ARCSEC'])/PIX if 'APERTURE_ARCSEC' in os.environ else max(4., fw)
        sat = float(get('SATURATE', 5e4)); gain = float(get('GAINA', get('GAIN', 4.)))
        def one(a, b): x, y = W.all_world2pix(a, b, 0); return aperture(D, float(x), float(y), r, gain)
        f, ef, pk = one(ra, de); m = []
        for g in comp: q = one(g[0], g[1]); m.append(-2.5*np.log10(q[0]) if q[0] > 0 and q[2] < .8*sat else np.nan)
        T.append([os.path.basename(fn), 2000 + (float(get('MJD-OBS', 0)) - 51544.5)/365.25, get('EXPTIME', 0), fw*PIX, -2.5*np.log10(f), 1.0857*ef/f, [-2.5*np.log10(one(*q)[0]) for q in chk]]); M.append(m)
    M = np.array(M); M = M[:, np.isfinite(M).sum(0) >= max(3, len(T)//2)]
    S = np.nanmedian(M - np.nanmedian(M, 1)[:, None], 0)
    for _ in range(5): z = np.nanmedian(M - S, 1); S = np.nanmedian(M - z[:, None], 0)
    keep = np.nanmedian(abs(M - z[:, None] - S), 0) < .03; z = np.nanmedian((M - S)[:, keep], 1); R = (M - z[:, None] - S)[:, keep]
    print('file,year,exposure_s,fwhm_arcsec,mag_diff,mag_err,comparison_scatter,comparison_stars,check_star')
    for t, zz, r in zip(T, z, R):
        sc = 1.4826*np.nanmedian(abs(r)); print('%s,%.4f,%s,%.2f,%.4f,%.4f,%.4f,%d,%s' % (t[0], t[1], t[2], t[3], t[4] - zz, t[5], sc, np.isfinite(r).sum(), ' '.join('%.4f' % (q - zz) for q in t[6])))
    C = M - z[:, None]; y = np.array([t[1] for t in T]); good = np.array([1.4826*np.nanmedian(abs(r)) for r in R]) < .025; sl = []
    for v in C.T:
        w = good & np.isfinite(v)
        if w.sum() > 7: sl.append((np.polyfit(y[w] - 2019.5, v[w], 1)[0], np.nanmedian(v)))
    if len(sl): np.savetxt(sys.stderr, np.array(sl), fmt='%.4f', header='comparison stars: slope mag per year, median magnitude')

if __name__ == '__main__': main()
