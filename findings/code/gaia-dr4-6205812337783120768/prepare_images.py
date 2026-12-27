"""Makes images.csv: brightness of the star in every SkyMapper DR4 and DECam image that covers it, always measured at the Gaia position.
usage: python prepare_images.py REFCAT2.tsv IMAGE.fits ...     (needs numpy, astropy; images from the SkyMapper image service and the NOIRLab archive)
Zero point of each image: stars of ATLAS-REFCAT2 (Tonry et al. 2018) in the same image, with a straight line in g - r, read at g - r = 0.15
(about the colour of the star). So all magnitudes are on the Pan-STARRS scale; for the wide DECam filter VR, r is used, good to about 0.2 mag.
Error: scatter of the same aperture on empty sky around the star. limit = 3 times that error."""
import sys, os, re, numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as U
RA, DEC = 224.240995, -30.926377; SC = SkyCoord(RA, DEC, unit='deg'); cd = np.cos(np.radians(DEC))
SITE = {'DECam': EarthLocation.from_geodetic(-70.815*U.deg, -30.169*U.deg, 2215*U.m), 'SkyMapper': EarthLocation.from_geodetic(149.0614*U.deg, -31.2733*U.deg, 1163*U.m)}
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]; H = rows[0]
num = lambda x: float(x) if x.strip() else np.nan
R = np.array([[num(x) for x in r] for r in rows[3:]]); C = {k: R[:, i] for i, k in enumerate(H)}
def ap(im, x, y, r, r1, r2):
    X, Y = int(round(x)), int(round(y)); n = int(r2) + 2
    if X-n < 0 or Y-n < 0 or X+n >= im.shape[1] or Y+n >= im.shape[0]: return np.nan
    s = im[Y-n:Y+n+1, X-n:X+n+1]; yy, xx = np.mgrid[-n:n+1, -n:n+1]; q = np.hypot(xx-(x-X), yy-(y-Y)); w = np.clip(r+.5-q, 0, 1); b = s[(q > r1) & (q < r2)]; m = np.median(b); b = b[np.abs(b-m) < 3*1.4826*np.median(np.abs(b-m))+1e-9]
    return float(((s-b.mean())*w).sum()) if np.isfinite(s[w > 0]).all() and len(b) > 20 else np.nan
print('telescope,band,utc_mid,bjd_tdb,exposure_s,mag,error,limit_3sigma,zero_point_stars,zero_point_scatter')
for fn in sys.argv[2:]:
    h = fits.open(fn); x = [q for q in h if q.data is not None and q.data.ndim == 2][0]; im = x.data.astype(float); w = WCS(x.header); p = h[0].header; name = os.path.basename(fn)
    if name.startswith('c4d'): tel = 'DECam'; band = re.search(r'_oo[a-z]_([A-Za-z]+)_', name)[1]; t0 = p['MJD-OBS']; ex = p['EXPTIME']; r1, r2 = 6, 10
    else: tel = 'SkyMapper'; band = name.split('.')[-2]; ex = float(x.header['EXPTIME']); t0 = Time(x.header['DATE-OBS'], scale='utc').mjd; r1, r2 = 8, 14
    pix = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; X, Y = map(float, w.all_world2pix(RA, DEC, 0)); col = {'VR': 'r', 'u': 'g', 'v': 'g'}.get(band, band); m = C[col+'mag']; gr = C['gmag'] - C['rmag']
    if not (8 < X < im.shape[1]-8 and 8 < Y < im.shape[0]-8): print(name, 'star is off the detector', file=sys.stderr); continue
    x0, y0 = w.all_world2pix(C['RA_ICRS'], C['DE_ICRS'], 0); far = np.hypot(x0-X, y0-Y)*pix
    # stars alone within 6 arcsec; bright enough for the exposure, not saturated
    lo = 16.5 if tel == 'DECam' else 13.5; hi = 19.5 if tel == 'DECam' else 17.5
    k = np.isfinite(m+gr) & (m > lo) & (m < hi) & (gr > -.2) & (gr < 1.1) & (far > 6) & (x0 > 20) & (y0 > 20) & (x0 < im.shape[1]-20) & (y0 < im.shape[0]-20); I = np.flatnonzero(k)
    iso = np.array([np.sort(np.hypot((C['RA_ICRS']-C['RA_ICRS'][i])*cd, C['DE_ICRS']-C['DE_ICRS'][i]))[1]*3600 > 6 for i in I]); I = I[iso]; r = 1.8 if tel == 'DECam' else 3.0
    F = np.array([ap(im, x0[i], y0[i], r/pix, r1/pix, r2/pix) for i in I]); g = F > 0; I, F = I[g], F[g]; z = m[I] + 2.5*np.log10(F); c = gr[I] - .15; ok = np.ones(len(z), bool)
    for _ in range(6): a = np.polyfit(c[ok], z[ok], 1); d = z - np.polyval(a, c); s = 1.4826*np.median(np.abs(d[ok]-np.median(d[ok]))); ok = np.abs(d-np.median(d[ok])) < 3*s
    zp = a[1]; rng = np.random.default_rng(1); B = []
    while len(B) < 400:
        th, rr = rng.uniform(0, 2*np.pi), rng.uniform(10, 60 if tel == 'DECam' else 120)/pix; bx, by = X+rr*np.cos(th), Y+rr*np.sin(th)
        if np.hypot(x0-bx, y0-by).min()*pix > 5: B.append(ap(im, bx, by, r/pix, r1/pix, r2/pix))
    B = np.array(B); B = B[np.isfinite(B)]; e = 1.4826*np.median(np.abs(B-np.median(B))); f = ap(im, X, Y, r/pix, r1/pix, r2/pix); lim = zp - 2.5*np.log10(3*e)
    t = Time(t0 + ex/2/86400, format='mjd', scale='utc', location=SITE[tel]); b = (t.tdb + t.light_travel_time(SC)).jd; det = f > 3*e
    print(f"{tel},{band},{t.isot[:16]},{b:.5f},{ex:.0f},{zp-2.5*np.log10(f) if det else np.nan:.2f},{np.hypot(1.0857*e/f, .02) if det else np.nan:.2f},{lim:.2f},{ok.sum()},{np.std(d[ok]):.3f}")
