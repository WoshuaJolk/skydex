"""Brightness at the star's place in SkyMapper and DECam images, calibrated on stars in the same image.

    python measure_images.py skymapper <folder> --stars skym_master.csv --out skymapper.csv
    python measure_images.py decam <folder(s)> --stars refcat.csv --out decam.csv --maps decam_maps.npz

Weights: a round Gaussian of the width of the stars; sky: a ring around each place; error: scatter of the same measurement at blank places in the same strip of the detector (the star is 10 arcsec from a detector edge in some DECam images).
decam also writes the noise-weighted sum of the images of one filter and year, filtered with the star shape, and counts peaks as high as the one at the star's place."""
import argparse, glob, os, warnings, logging, numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, maximum_filter
from scipy.signal import fftconvolve
RA, DE = 159.261330, -37.488402; CD = np.cos(np.radians(DE))
p = argparse.ArgumentParser(); p.add_argument('what'); p.add_argument('dirs', nargs='+'); [p.add_argument('--' + k) for k in ('stars', 'out', 'maps', 'gaia')]; a = p.parse_args(); SM = a.what == 'skymapper'
C = pd.read_csv(a.stars); C['ra'] = C[('raj2000' if SM else 'RA_ICRS')]; C['dec'] = C[('dej2000' if SM else 'DE_ICRS')]
N = pd.read_csv(a.gaia); nx, ny = (N.ra - RA) * CD * 3600, (N.dec - DE) * 3600; G = N.phot_g_mean_mag.to_numpy()
rng = np.random.default_rng(3); P = np.c_[rng.uniform(-110, 110, 4000), rng.uniform(-110, 110, 4000) if SM else rng.uniform(-4, 11, 4000)]; far = np.array([np.all(np.hypot(nx - u, ny - v) > np.interp(G, [12, 15, 18, 21], [40, 15, 8, 5] if SM else [25, 12, 6, 3])) for u, v in P]); P = P[far][:1200]
O = []; keep = {}; ES = {}
def stamp(D, x, y, H):
    i, j = int(round(float(x))), int(round(float(y)))
    if i - H < 0 or j - H < 0 or i + H >= D.shape[1] or j + H >= D.shape[0]: return None, 0, 0
    return D[j - H:j + H + 1, i - H:i + H + 1], x - i, y - j
def flux(D, x, y, s, H, r1, r2):
    v, dx, dy = stamp(D, x, y, H)
    if v is None: return np.nan
    yy, xx = np.mgrid[-H:H + 1, -H:H + 1]; r = np.hypot(xx - dx, yy - dy); q = r < 2.6 * s; ring = v[(r > r1) & (r < r2)]; ring = ring[np.isfinite(ring)]
    if not np.isfinite(v[q]).all() or len(ring) < 30: return np.nan
    m = np.median(ring); k = 1.4826 * np.median(abs(ring - m)); m = np.median(ring[abs(ring - m) < 2.5 * k]); g = np.exp(-r**2 / 2 / s**2) / (2 * np.pi * s**2); return (g[q] * (v[q] - m)).sum() / (g[q]**2).sum()
def shape(D, x, y, H, s0):
    v, dx, dy = stamp(D, x, y, H)
    if v is None or not np.isfinite(v).all(): return [np.nan] * 3
    yy, xx = np.mgrid[-H:H + 1, -H:H + 1]; v = v - np.median(v); cx, cy = dx, dy
    for _ in range(10): w = v * np.exp(-((xx - cx)**2 + (yy - cy)**2) / 2 / s0**2); cx, cy = cx + 2 * (w * (xx - cx)).sum() / w.sum(), cy + 2 * (w * (yy - cy)).sum() / w.sum()
    w = v * np.exp(-((xx - cx)**2 + (yy - cy)**2) / 2 / s0**2); r2 = (w * ((xx - cx)**2 + (yy - cy)**2)).sum() / w.sum() / 2; s2 = 1 / (1 / r2 - 1 / s0**2) if r2 > 0 else -1; return cx - dx, cy - dy, np.sqrt(s2) if s2 > 0 else np.nan
for f in sorted(sum([glob.glob(d + ('/*.fits' if SM else '/*ooi*.fits*')) for d in a.dirs], [])):
    n = os.path.basename(f); H_ = fits.open(f); h = [q for q in H_ if q.data is not None and q.data.ndim == 2][0]; hd = h.header; D = h.data.astype('f4'); w = WCS(hd)
    if SM: mjd, b, ex = float(n.split('_')[0]), n.split('_')[1], float(n.split('_')[2]); D[D == 0] = np.nan; m = C[b + '_psf'].to_numpy(); ok = (m > 13) & (m < 17.8) & (C.class_star > .8) & (C['flags'] < 4); ok &= C['e_' + b + '_psf'] < .05; H, r1, r2, s0 = 16, 9, 15, 2.5
    else:
        P0 = H_[0].header; g = lambda k: P0.get(k, hd.get(k)); mjd, b, ex = float(g('MJD-OBS')), str(g('FILTER')).strip()[0], float(g('EXPTIME'))
        if b == 'u' or any(abs(mjd - o['mjd']) < 1e-4 for o in O): continue
        m = C[b + 'mag'].to_numpy(); ok = (m > 16.5) & (m < 20.3); D[D == 0] = np.nan; H, r1, r2, s0 = 20, 11, 19, 3.
    x, y = w.all_world2pix(C.ra.to_numpy(), C.dec.to_numpy(), 0); X, Y = (float(v) for v in w.all_world2pix(RA, DE, 0)); ok = np.asarray(ok) & (x > H + 2) & (y > H + 2) & (x < D.shape[1] - H - 3) & (y < D.shape[0] - H - 3) & (np.hypot((C.ra - RA) * CD, C.dec - DE) * 60 < 12)
    if not (0 < X < D.shape[1] and 0 < Y < D.shape[0]) or ok.sum() < 5: O.append(dict(file=n, mjd=mjd, filter=b, exposure_s=ex, note='star off the image or too few stars')); continue
    x, y, m = x[ok], y[ok], np.asarray(m)[ok]; q = np.array([shape(D, u, v, H, s0) for u, v in zip(x, y)]); ox, oy, s = np.nanmedian(q, 0)
    if np.isfinite(q[:, 2]).sum() < 5: O.append(dict(file=n, mjd=mjd, filter=b, exposure_s=ex, note='too few clean stars')); continue
    z = np.array([flux(D, u + ox, v + oy, s, H, r1, r2) for u, v in zip(x, y)]); z = m + 2.5 * np.log10(np.where(z > 0, z, np.nan)); zp = np.nanmedian(z); k = 10**(-.4 * (zp - 23.9))
    bx, by = w.all_world2pix(RA + P[:, 0] / 3600 / CD, DE + P[:, 1] / 3600, 0); B = np.array([flux(D, u + ox, v + oy, s, H, r1, r2) for u, v in zip(bx, by)]) * k; med = np.nanmedian(B); e = 1.4826 * np.nanmedian(abs(B - med)); fl = flux(D, X + ox, Y + oy, s, H, r1, r2) * k - med
    O.append(dict(file=n, mjd=mjd, filter=b, exposure_s=ex, stars=int(np.isfinite(z).sum()), zero_point_scatter=1.4826 * np.nanmedian(abs(z - zp)), fwhm_arcsec=2.355 * s * (.497 if SM else .263), flux_uJy=fl, error_uJy=e, limit_3sigma_mag=23.9 - 2.5 * np.log10(3 * e), note='')); ES[n] = (e, B - med)
    if not SM: i0, j0 = int(max(0, X - 420)), int(max(0, Y - 420)); keep[n] = (D[j0:int(Y) + 420, i0:int(X) + 420].astype('f4'), w, i0, j0, ox, oy, s, k, e, b, mjd)
O = pd.DataFrame(O).sort_values('mjd'); O.round(dict(mjd=5, zero_point_scatter=3, fwhm_arcsec=2, flux_uJy=4, error_uJy=4, limit_3sigma_mag=2)).to_csv(a.out, index=False); pd.set_option('display.width', 250); print(O.round(3).to_string())
O['yr'] = 2000 + (O.mjd - 51544.5) / 365.25; V = O[O.flux_uJy.notna() & (O.error_uJy > 0)]
SUM = []
for (b, y), g in V.groupby(['filter', V.yr.round(1) if SM else np.floor(V.yr)]):
    w = 1 / g.error_uJy**2; fl = (g.flux_uJy * w).sum() / w.sum(); M = np.array([ES[n][1] for n in g.file]); q = (M * w.to_numpy()[:, None]).sum(0) / w.sum(); q = q[np.isfinite(q)]; e = 1.4826 * np.median(abs(q - np.median(q))) if len(q) > 50 else np.nan
    SUM.append(dict(images=f'{b}_{y:.0f}' if not SM else f'{b}_{y:.1f}', number=len(g), flux_uJy=round(fl, 4), error_uJy=round(float(e), 4), blank_places=len(q), share_as_bright=round(float(np.mean(q >= fl)), 4) if len(q) else np.nan))
    print(b, y, f'{len(g)} images: {fl:.3f} +- {e:.3f} uJy, {fl / e:.1f} sigma, mag {23.9 - 2.5 * np.log10(max(fl, 1e-9)):.2f} +- {1.0857 * e / max(fl, 1e-9):.2f}; blank places {len(q)}, as bright {np.mean(q >= fl):.4f}, as negative {np.mean(q <= -fl):.4f}')
pd.DataFrame(SUM).to_csv(a.out.replace('.csv', '_sums.csv'), index=False)
if not SM:
    st = .15; gx, gy = np.meshgrid(np.arange(-70, 70, st), np.arange(-4, 11, st)); R = {}
    for lab, b, lo, hi in (('g_2014', 'g', 56800, 56812), ('i_2013', 'i', 56350, 56375), ('i_2015', 'i', 57080, 57090), ('i_2018', 'i', 58200, 58300), ('r_2019', 'r', 58500, 58520), ('g_2021', 'g', 59540, 59550)):
        num = den = 0
        for n, (D, w, i0, j0, ox, oy, s, k, e, bb, mjd) in keep.items():
            if bb != b or not lo < mjd < hi: continue
            H = 9; yy, xx = np.mgrid[-H:H + 1, -H:H + 1]; g = np.exp(-(xx**2 + yy**2) / 2 / s**2); g /= (g**2).sum(); x, y = w.all_world2pix(RA + gx.ravel() / 3600 / CD, DE + gy.ravel() / 3600, 0); x, y = x - i0, y - j0; x0, x1, y0, y1 = int(max(0, x.min() - 30)), int(min(D.shape[1], x.max() + 30)), int(max(0, y.min() - 30)), int(min(D.shape[0], y.max() + 30)); d = D[y0:y1, x0:x1]; bad = ~np.isfinite(d); d = np.where(bad, np.nanmedian(d), d) - np.nanmedian(d)
            c = fftconvolve(d, g[::-1, ::-1], 'same'); c[fftconvolve(bad.astype(float), np.ones((7, 7)), 'same') > .5] = np.nan; v = map_coordinates(np.where(np.isfinite(c), c, 0), [y - y0 + oy, x - x0 + ox], order=1, cval=np.nan) * 2 * np.pi * s**2 * k; u = map_coordinates(np.isfinite(c).astype(float), [y - y0 + oy, x - x0 + ox], order=1, cval=0) > .99; num = num + np.where(u, v, 0) / e**2; den = den + u / e**2
        if np.isscalar(num): continue
        M = np.where(den > .6 * np.nanmax(den), num / np.where(den > 0, den, 1), np.nan).reshape(gx.shape); M -= np.nanmedian(M); sg = 1.4826 * np.nanmedian(abs(M)); pk = (M == maximum_filter(np.where(np.isfinite(M), M, -9e9), size=int(1.05 / st) | 1)) & np.isfinite(M); r = np.hypot(gx, gy); q = pk & (r < .7)
        if not q.any(): print(lab, 'no peak within 0.7 arcsec'); continue
        i = np.argmax(np.where(q, M, -9e9)); f0 = M.ravel()[i]; area = np.isfinite(M).sum() * st**2; far = r > 3; cnt = (pk & far & (M >= f0)).sum(); rad = max(.3, r.ravel()[i]); print(f'{lab}: peak {f0:.3f} uJy, {f0 / sg:.1f} times the pixel scatter, {r.ravel()[i]:.2f} arcsec from the place (dRA {gx.ravel()[i]:+.2f}, dDec {gy.ravel()[i]:+.2f}); {cnt} peaks as high in {area:.0f} sq arcsec: chance within {rad:.2f} arcsec {cnt / area * np.pi * rad**2:.4f}'); R[lab] = M.astype('f4')
    if a.maps: np.savez_compressed(a.maps, **R)
