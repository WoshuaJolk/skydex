"""the published light curves of the star's own K2 number (EPIC 212604941, campaign 6): do they show the dips?"""
import io, os, sys, numpy as np, urllib.request; from astropy.io import fits; from scipy.ndimage import median_filter
P, T0 = 13.472264, 3379.32219; H = {'User-Agent': 'python-research'}; get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=90).read()
def test(nm, t, y):
    g = np.isfinite(t) & np.isfinite(y); t, y = t[g], y[g] / np.nanmedian(y[g]); f = y / median_filter(y, 75) - 1; s = 1.4826 * np.median(abs(f)); f = np.clip(f, -8 * s, 4 * s); r = []
    def S(p, t0): x = (t - t0 + p / 2) % p - p / 2; i = abs(x) < .046; o = (abs(x) > .08) & (abs(x) < .5); return ((f[o].mean() - f[i].mean()) / (s / np.sqrt(i.sum())), 1e6 * (f[o].mean() - f[i].mean())) if i.sum() > 5 else (0, 0)
    v = [S(P, T0 + P * x)[0] for x in np.arange(.02, .98, .004)]; print(f'{nm}: {len(t)} exposures, scatter {1e6 * s:.0f} ppm; at the clock S {S(P, T0)[0]:.1f}, {S(P, T0)[1]:.0f} ppm; other phases {np.min(v):.1f} to {np.max(v):.1f}'); print('   single dips:', [(k, round(1e6 * float(f[(abs(t - T0 - k * P) > .08) & (abs(t - T0 - k * P) < .5)].mean() - f[abs(t - T0 - k * P) < .046].mean()))) for k in range(-73, -67) if (abs(t - T0 - k * P) < .046).sum() >= 2])
for nm, u in (('EVEREST 2', 'https://archive.stsci.edu/hlsps/everest/v2/c06/212600000/04941/hlsp_everest_k2_llc_212604941-c06_kepler_v2.0_lc.fits'), ('K2SFF', 'https://archive.stsci.edu/hlsps/k2sff/c06/212600000/04941/hlsp_k2sff_k2_lightcurve_212604941-c06_kepler_v1_llc.fits')):
    try:
        n_ = nm.replace(' ', '') + '_c06.fits'; b = open(n_, 'rb').read() if os.path.exists(n_) else get(u); open(n_, 'wb').write(b); h = fits.open(io.BytesIO(b)); d = h[1].data; n = [c.name for c in h[1].columns]
        if nm[0] == 'E': q = (d['QUALITY'].astype(np.int64) & sum(1 << k for k in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 20, 22, 23, 24))) == 0; test(nm, np.where(q, d['TIME'], np.nan), np.where(q, d['FLUX'], np.nan)); print('   aperture pixels', int((h[3].data > 0).sum()) if len(h) > 3 else '?', 'Kp', h[0].header.get('KEPMAG'), 'CDPP', h[1].header.get('CDPP'))
        else: print(n[:6], h[1].header.get('NPIXSAP')); test(nm, np.asarray(d['T'], float), np.asarray(d['FCOR'], float))
    except Exception as e: print(nm, 'not there:', repr(e)[:200])
