"""Brightness at the star's place in ATLAS images from NASA's CATCH, one number per telescope and night.

    python measure_atlas.py <folder(s) with cut-outs> --refcat refcat.csv --gaia gaia.csv --synthetic gspc.csv --out atlas.csv --stars atlas_comparison.csv

refcat.csv: ATLAS-REFCAT2 (RA_ICRS,DE_ICRS,gmag,rmag,imag); gaia.csv: Gaia DR4 sources (source_id,ra,dec,phot_g_mean_mag); gspc.csv: Gaia synthetic SDSS magnitudes of the same sources.
Each image: zero point from REFCAT2 stars of 14-17 mag, star-shaped (Gaussian) weights of the measured width, sky from a ring, 300 blank places for the error. ATLAS c = 0.49 g + 0.51 r, o = 0.55 r + 0.45 i (Tonry et al. 2018)."""
import argparse, glob, os, warnings, logging, numpy as np, pandas as pd
warnings.filterwarnings('ignore'); logging.disable(50)
from astropy.io import fits
from astropy.wcs import WCS
RA, DE = 159.261330, -37.488402; CD = np.cos(np.radians(DE)); H = 10
yy, xx = np.mgrid[-H:H + 1, -H:H + 1]
sec = lambda a, d: ((np.asarray(a, float) - RA) * CD * 3600, (np.asarray(d, float) - DE) * 3600)

def cut(D, x, y):
    i, j = int(round(float(x))), int(round(float(y)))
    if min(i, j) < H or i + H >= D.shape[1] or j + H >= D.shape[0]: return None, 0, 0
    return D[j - H:j + H + 1, i - H:i + H + 1], x - i, y - j

def flux(D, x, y, s):
    """least-squares height of a round Gaussian of width s on a ring sky, as total flux"""
    v, dx, dy = cut(D, x, y)
    if v is None: return np.nan
    r = np.hypot(xx - dx, yy - dy); ring = v[(r > 5.5) & (r < 9.5)]; ring = ring[np.isfinite(ring)]; m = np.median(ring); k = 1.4826 * np.median(abs(ring - m)); m = np.median(ring[abs(ring - m) < 2.5 * k])
    q = r < 3.2; g = np.exp(-r**2 / 2 / s**2) / (2 * np.pi * s**2)
    return np.nan if not np.isfinite(v[q]).all() else (g[q] * (v[q] - m)).sum() / (g[q]**2).sum()

def shape(D, x, y):
    """centre offset and width of a bright star"""
    v, dx, dy = cut(D, x, y)
    if v is None or not np.isfinite(v).all(): return np.nan, np.nan, np.nan
    v = v - np.median(v); cx, cy = dx, dy
    for _ in range(8): g = np.exp(-((xx - cx)**2 + (yy - cy)**2) / 2 / 1.5**2); w = v * g; cx, cy = cx + 2 * (w * (xx - cx)).sum() / w.sum(), cy + 2 * (w * (yy - cy)).sum() / w.sum()
    g = np.exp(-((xx - cx)**2 + (yy - cy)**2) / 2 / 1.5**2); r2 = (v * g * ((xx - cx)**2 + (yy - cy)**2)).sum() / (v * g).sum() / 2; s2 = 1 / (1 / r2 - 1 / 1.5**2) if r2 > 0 else np.nan
    return cx - dx, cy - dy, np.sqrt(s2) if s2 > 0 else np.nan

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('dirs', nargs='+'); [p.add_argument('--' + k) for k in ('refcat', 'gaia', 'synthetic', 'out', 'stars')]; a = p.parse_args()
    C = pd.read_csv(a.refcat); C['c'] = .49 * C.gmag + .51 * C.rmag; C['o'] = .55 * C.rmag + .45 * C.imag; cx, cy = sec(C.RA_ICRS, C.DE_ICRS)
    N = pd.read_csv(a.gaia); N = N.merge(pd.read_csv(a.synthetic)[['source_id', 'g_sdss_mag', 'r_sdss_mag', 'i_sdss_mag']], on='source_id', how='left'); N['c'] = .49 * N.g_sdss_mag + .51 * N.r_sdss_mag; N['o'] = .55 * N.r_sdss_mag + .45 * N.i_sdss_mag
    nx, ny = sec(N.ra, N.dec); G = N.phot_g_mean_mag.to_numpy(); near = np.argsort(np.hypot(nx, ny))[:6]; print('nearest Gaia sources, arcsec and G:', [(round(float(np.hypot(nx[i], ny[i])), 1), round(G[i], 1)) for i in near])
    alone = lambda x, y, m, r: ((np.hypot(nx - x, ny - y) < r) & (G < m + 2.5)).sum() <= 1
    Z = np.array([i for i in range(len(C)) if 14 < C.rmag[i] < 17 and .2 < C.gmag[i] - C.rmag[i] < 1.2 and max(abs(cx[i]), abs(cy[i])) < 260 and alone(cx[i], cy[i], C.rmag[i], 15)])
    K = {b: np.array([i for i in range(len(N)) if 18.8 < N[b][i] < 19.3 and max(abs(nx[i]), abs(ny[i])) < 260 and alone(nx[i], ny[i], G[i], 14)]) for b in 'co'}
    rng = np.random.default_rng(11); P = rng.uniform(-250, 250, (30000, 2)); keep = [np.all(np.hypot(nx - u, ny - v) > np.interp(G, [11, 13, 15, 18, 21], [90, 60, 30, 14, 9])) for u, v in P]; P = P[keep][:300]
    print('zero-point stars', len(Z), 'comparison stars', {b: len(K[b]) for b in K}, 'blank places', len(P)); rows = []; seen = set()
    for f in sorted(sum([glob.glob(d + '/*.fits') for d in a.dirs], [])):
        n = os.path.basename(f)[:14]
        if n in seen: continue
        try: h = [q for q in fits.open(f) if q.data is not None and q.data.ndim == 2][0]
        except Exception as e: print('unreadable', n, e); continue
        seen.add(n); D = h.data.astype(float); D[D == 0] = np.nan; hd = h.header; w = WCS(hd); b = str(hd.get('FILTER', n[13])).strip()[0]; pix = lambda x, y: np.array(w.all_world2pix(RA + np.atleast_1d(x) / 3600 / CD, DE + np.atleast_1d(y) / 3600, 0))
        X, Y = pix(cx[Z], cy[Z]); q = np.array([shape(D, u, v) for u, v in zip(X, Y)]); 
        if np.isfinite(q[:, 0]).sum() < 6: continue
        ox, oy, s = np.nanmedian(q, 0); F = lambda x, y: np.array([flux(D, u + ox, v + oy, s) for u, v in zip(*pix(x, y))]); z = F(cx[Z], cy[Z]); z = C[b].to_numpy()[Z] + 2.5 * np.log10(np.where(z > 0, z, np.nan)); zp = np.nanmedian(z); k = 10**(-.4 * (zp - 23.9))
        B = F(P[:, 0], P[:, 1]) * k; m = np.nanmedian(B); e = 1.4826 * np.nanmedian(abs(B - m)); rows.append(dict(name=n, site=n[:2], mjd=float(hd['MJD-OBS']) if 'MJD-OBS' in hd else float(hd['MJD']), band=b, fwhm=2.355 * s * 1.86, zps=1.4826 * np.nanmedian(abs(z - zp)), e=e, star=F(0., 0.)[0] * k - m, B=B - m, **{f'k{i}': v for i, v in zip(K[b], F(nx[K[b]], ny[K[b]]) * k - m)}))
    R = pd.DataFrame(rows).sort_values('mjd').reset_index(drop=True); print(len(R), 'images measured'); print(R[['fwhm', 'zps', 'e']].describe().round(2).to_string())
    O = []; Q = []
    for (_, b, _), g in R.groupby(['site', 'band', np.floor(R.mjd + .25)]):
        g = g[np.isfinite(g.star) & (g.zps < .2)]
        if not len(g): continue
        w = 1 / g.e**2; B = np.array(list(g.B)); bb = (B * w.to_numpy()[:, None]).sum(0) / w.sum(); bb = bb[np.isfinite(bb)]; m = np.median(bb); e = 1.4826 * np.median(abs(bb - m)); f = (g.star * w).sum() / w.sum() - m
        O.append(dict(mjd=g.mjd.mean(), telescope=g.site.iloc[0], filter=b, images=len(g), flux_uJy=f, error_uJy=e, blank_places=len(bb), blank_above_45uJy=int((bb - m > 45).sum())))
        for i in K[b]:
            v = g[f'k{i}']; j = v.notna()
            if j.any(): fk = (v[j] * w[j]).sum() / w[j].sum() - m; Q.append(dict(mjd=O[-1]['mjd'], filter=b, source_id=N.source_id[i], expected_uJy=10**(-.4 * (N[b][i] - 23.9)), flux_uJy=fk, error_uJy=e))
    O = pd.DataFrame(O).sort_values('mjd'); O.round(dict(mjd=4, flux_uJy=2, error_uJy=2)).to_csv(a.out, index=False); pd.DataFrame(Q).round(dict(mjd=4, expected_uJy=1, flux_uJy=1, error_uJy=1)).sort_values(['mjd', 'source_id']).to_csv(a.stars, index=False); print('nights', len(O))
