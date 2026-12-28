"""Measures the body in the archive images with a method of our own: a round Gaussian star profile fitted to the pixels, tied to Gaia DR3 stars measured the same way.
usage: python -I measure.py <folder with the images> <folder with the Gaia tables> ; reads predicted.csv (places predicted by the orbit fitted WITHOUT the image in question), writes remeasured.csv"""
import sys, os, glob, csv, warnings
import numpy as np
from astropy.io import fits; from astropy.wcs import WCS; from astropy.time import Time; from scipy.optimize import least_squares
warnings.filterwarnings('ignore'); IM, GA = sys.argv[1:3]; out = []
def psf(im, x, y, s, half=7, free=False):
    """least-squares fit of brightness, background and place; s = width (pixels)"""
    ix, iy = int(round(x)), int(round(y)); c = im[iy-half:iy+half+1, ix-half:ix+half+1]
    if c.shape != (2*half+1,)*2: return None
    yy, xx = np.mgrid[iy-half:iy+half+1, ix-half:ix+half+1]
    def f(t):
        g = np.exp(-((xx-t[0])**2+(yy-t[1])**2)/2/(t[2] if free else s)**2).ravel(); A = np.stack([g, np.ones_like(g)], 1); k = np.linalg.lstsq(A, c.ravel(), rcond=None)[0]; return A@k-c.ravel(), k, A
    r = least_squares(lambda t: f(t)[0], [x, y]+([s] if free else []), x_scale=.1, method='lm'); res, k, A = f(r.x); sig = np.sqrt((res**2).sum()/(res.size-4)); return r.x, k[0], k[0]/(sig*np.sqrt(np.linalg.inv(A.T@A)[0, 0]))
for P in csv.DictReader(open('predicted.csv')):
    n = glob.glob(f"{IM}/*_{P['exposure']}_{P['ccd']}.fits.fz")[0]; h = fits.open(n); hd = h[1].header; im = h[1].data.astype('f8'); im = np.where(np.isfinite(im), im, np.nanmedian(im)); w = WCS(hd); mid = Time(h[0].header['DATE-OBS'])+h[0].header['EXPTIME']/2/86400
    G = [r for r in csv.DictReader(open(glob.glob(f"{GA}/*_{P['exposure']}_{P['ccd']}.csv")[0])) if r['pmra'] and 16.5 < float(r['phot_g_mean_mag']) < 20.3]; yr = mid.jyear-2016
    de = np.array([float(r['dec'])+float(r['pmdec'])*yr/3.6e6 for r in G]); ra = np.array([float(r['ra'])+float(r['pmra'])*yr/3.6e6/np.cos(np.radians(float(r['dec']))) for r in G]); X, Y = w.all_world2pix(ra, de, 0); s0 = hd['FWHM']/2.355; S = []
    for k in np.flatnonzero((X > 30) & (X < 2015) & (Y > 30) & (Y < 4060)):
        try: m = psf(im, X[k], Y[k], s0, free=True)
        except Exception: m = None
        if m and np.hypot(m[0][0]-X[k], m[0][1]-Y[k]) < 6 and .6*s0 < m[0][2] < 1.6*s0: S.append((k, *m[0], m[2]))
    s = np.median([x[3] for x in S]); L = []
    for k, x, y, _, sn in S:
        m = psf(im, x, y, s); r, d = w.all_pix2world(m[0][0], m[0][1], 0); L.append((m[0][0], m[0][1], (ra[k]-r)*np.cos(np.radians(d))*3600, (de[k]-d)*3600))
    L = np.array(L); A = lambda x, y: np.stack([np.ones_like(x), (x-1000)/1000, (y-2000)/1000], -1); ok = np.ones(len(L), bool)
    for _ in range(8): co = np.linalg.lstsq(A(L[ok, 0], L[ok, 1]), L[ok, 2:], rcond=None)[0]; rs = L[:, 2:]-A(L[:, 0], L[:, 1])@co; mad = 1.4826*np.median(abs(rs[ok]), 0); ok = (abs(rs) < 3.5*mad+1e-6).all(1)
    def sky(x, y): r, d = w.all_pix2world(x, y, 0); c = A(np.array([x]), np.array([y]))[0]@co; return float(r+c[0]/3600/np.cos(np.radians(d))), float(d+c[1]/3600)
    pr, pd = float(P['ra_deg']), float(P['dec_deg']); x, y = map(float, w.all_world2pix(pr, pd, 0))
    for _ in range(3): r, d = sky(x, y); r2, d2 = w.all_pix2world(x, y, 0); x, y = map(float, w.all_world2pix(r2+pr-r, d2+pd-d, 0))
    best = max((m for m in (psf(im, x+a, y+b, s) for a in range(-3, 4) for b in range(-3, 4)) if m and np.hypot(m[0][0]-x, m[0][1]-y) < 6), key=lambda m: m[2]); r, d = sky(*best[0][:2])
    off = lambda a, b: ((r-a)*np.cos(np.radians(d))*3600, (d-b)*3600); p = off(pr, pd); e = off(float(P['entry_ra_deg']), float(P['entry_dec_deg']))
    # chance: the same search at 400 random places of the CCD
    rng = np.random.default_rng(1); hit = 0
    for _ in range(400):
        a, b = rng.uniform(60, 1985), rng.uniform(60, 4030); z = [m for m in (psf(im, a+u, b+v, s) for u in (-3, 0, 3) for v in (-3, 0, 3)) if m and np.hypot(m[0][0]-a, m[0][1]-b) < 6]; hit += bool(z) and max(m[2] for m in z) >= best[2]
    out.append((P['exposure'], P['ccd'], P['utc_iso'], f'{r:.7f}', f'{d:.7f}', f'{best[2]:.1f}', *('%.3f' % v for v in (*p, *e)), int(ok.sum()), '%.3f' % np.hypot(*rs[ok].std(0)), f'{hit/400:.3f}')); print(*out[-1], f'width {s:.2f} px, header {s0:.2f}; mid {mid.isot}', flush=True)
csv.writer(open('remeasured.csv', 'w')).writerows([('exposure', 'ccd', 'utc_iso', 'ra_deg', 'dec_deg', 'signal_to_noise', 'minus_predicted_ra_arcsec', 'minus_predicted_dec_arcsec', 'minus_entry_ra_arcsec', 'minus_entry_dec_arcsec', 'gaia_stars', 'star_scatter_arcsec', 'share_of_random_places')]+out)
