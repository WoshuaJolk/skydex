"""The faint object of 31 May 2014 measured in four other ways, with code that shares nothing with measure_images.py.

    python measure_faint_object_again.py <folder with the DECam images> --stars refcat.csv --gaia gaia.csv --out faint_object_again.csv

Two plain apertures and two fixed star-shaped weights; sky from a ring; brightness scale from ATLAS-REFCAT2 stars in the same image; error from the scatter of the same measurement at up to 1,500 blank places (away from Gaia stars). The seven images are averaged with weights 1/error^2."""
import argparse, glob, warnings, logging, numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.io import fits
from astropy.wcs import WCS
RA, DE, PIX = 159.261330, -37.488402, .263; CD = np.cos(np.radians(DE))
p = argparse.ArgumentParser(); p.add_argument('folder'); [p.add_argument('--' + k) for k in ('stars', 'gaia', 'out')]; a = p.parse_args()
C = pd.read_csv(a.stars); N = pd.read_csv(a.gaia); nx, ny = (N.ra - RA) * CD * 3600, (N.dec - DE) * 3600; G = N.phot_g_mean_mag.to_numpy()
rng = np.random.default_rng(11); P = np.c_[rng.uniform(-150, 150, 6000), rng.uniform(-4, 14, 6000)]
P = P[[np.all(np.hypot(nx - u, ny - v) > np.interp(G, [12, 15, 18, 21], [40, 15, 8, 5])) for u, v in P]][:1500]; pts = np.vstack([[0, 0], P])

def measure(D, x, y, radius, sigma):
    H = 20; out = np.full(len(x), np.nan)
    for i, (u, v) in enumerate(zip(x, y)):
        iu, iv = int(round(u)), int(round(v))
        if iu - H < 0 or iv - H < 0 or iu + H >= D.shape[1] or iv + H >= D.shape[0]: continue
        d = D[iv - H:iv + H + 1, iu - H:iu + H + 1]; yy, xx = np.mgrid[-H:H + 1, -H:H + 1]; r = np.hypot(xx - (u - iu), yy - (v - iv)); ring = d[(r > 10) & (r < 19)]; ring = ring[np.isfinite(ring)]
        if len(ring) < 60: continue
        m = np.median(ring); s = 1.4826 * np.median(abs(ring - m)); m = np.median(ring[abs(ring - m) < 2.5 * s])
        if sigma: g = np.exp(-r**2 / 2 / sigma**2) / (2 * np.pi * sigma**2); q = r < 3 * sigma; out[i] = (g[q] * (d[q] - m)).sum() / (g[q]**2).sum() if np.isfinite(d[q]).all() else np.nan
        else: w = np.clip(radius + .5 - r, 0, 1); out[i] = (w * np.where(w > 0, d - m, 0)).sum() if np.isfinite(d[w > 0]).all() else np.nan
    return out

WAYS = (('aperture, radius 0.8 arcsec', .8 / PIX, None), ('aperture, radius 1.0 arcsec', 1. / PIX, None), ('star shape, width 1.10 arcsec', 0, 1.1 / PIX / 2.355), ('star shape, width 1.25 arcsec', 0, 1.25 / PIX / 2.355)); R = {}
for f in sorted(glob.glob(a.folder + '/c4d_140531_*_g_ooi.fits*')):
    h = [q for q in fits.open(f) if q.data is not None and q.data.ndim == 2][0]; D = h.data.astype('f4'); D[D == 0] = np.nan; w = WCS(h.header); m = C.gmag.to_numpy()
    x, y = w.all_world2pix(C.RA_ICRS.to_numpy(), C.DE_ICRS.to_numpy(), 0); ok = (m > 16.8) & (m < 20) & (x > 25) & (y > 25) & (x < D.shape[1] - 26) & (y < D.shape[0] - 26); X, Y = w.all_world2pix(RA + pts[:, 0] / 3600 / CD, DE + pts[:, 1] / 3600, 0)
    for n, radius, sigma in WAYS:
        z = measure(D, x[ok], y[ok], radius, sigma); zp = np.nanmedian(m[ok][z > 0] + 2.5 * np.log10(z[z > 0])); b = measure(D, X, Y, radius, sigma) * 10**(-.4 * (zp - 23.9)); md = np.nanmedian(b[1:]); R.setdefault(n, []).append((b - md, 1.4826 * np.nanmedian(abs(b[1:] - md))))
O = []
for n, L in R.items():
    w = np.array([1 / e**2 for _, e in L]); S = (np.array([b for b, _ in L]) * w[:, None]).sum(0) / w.sum(); bl = S[1:][np.isfinite(S[1:])]; md = np.median(bl); f = S[0] - md
    O.append(dict(way=n, images=len(L), flux_uJy=round(f, 4), error_uJy=round(1.4826 * np.median(abs(bl - md)), 4), blank_places=len(bl), share_as_bright=round(float(np.mean(bl >= f)), 4)))
O = pd.DataFrame(O); O.to_csv(a.out, index=False); print(O.to_string(index=False))
