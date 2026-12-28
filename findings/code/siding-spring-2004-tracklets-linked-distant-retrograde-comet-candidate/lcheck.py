"""Harder tests of the LONEOS detections: is the speed right, are they known asteroids, and how likely is the May point by chance given the March-only orbit?"""
import json, time, urllib.parse, urllib.request, truststore; truststore.inject_into_ssl()
from nbody import *; from scipy.ndimage import gaussian_filter, map_coordinates
exec(open('vet_capt.py').read().split('def flat')[0].split('F = load')[0].split('from link import *')[-1]) if False else None
src = open('vet_capt.py').read(); i = src.index('def cone'); j = src.index('def flat'); exec(src[i:j])
q = np.load('results/lstack2.npz'); L = json.load(open('data/loneos/list.json')); za = np.load('results/orbit_a.npz'); z0 = np.load('results/orbit2004.npz'); t0 = float(z0['t0']); n = 121; oy, ox = np.mgrid[-n:n + 1, -n:n + 1] * 2.; hyp = np.hypot(ox, oy)
for night, ex, fw in ((53092, (162, 182, 202, 222), 1.5), (53140, (23, 48, 73), 1.36)):
    T = np.array([o['mjd_start'] for o in L if int(o['mjd_start']) == night and int(o['product_id'].split('_')[3]) in ex]) + 22.5 / 86400; m = q[f'{night}_mov'][:len(T)]; dt = (T - T.mean()) * 24; s = np.array([1.4826 * np.nanmedian(np.abs(v - np.nanmedian(v))) for v in m])
    f = []
    for v in m: w = np.isfinite(v).astype(float); F = gaussian_filter(np.where(w > 0, v, 0), fw) / np.maximum(gaussian_filter(w, fw), .3); F = np.where(w > 0, F, 0); f.append(F - np.median(F))
    def stack(de, dn):       # extra speed, "/h, on top of the predicted one; image x runs west
        a = np.array([map_coordinates(F, [(oy + dn * t) / 2 + n, (ox - de * t) / 2 + n], order=1, mode='constant') for F, t in zip(f, dt)]); S = (a / s[:, None, None] ** 2).sum(0); g = S[(hyp > 15) & (hyp < 200)]; return S / (1.4826 * np.median(np.abs(g - np.median(g))))
    r = where(z0['X'], z0['cov'], t0, T.mean(), b'699')[3]; B = [(stack(a, b)[hyp <= 6].max(), a, b) for a in np.arange(-40, 41, 4) for b in np.arange(-40, 41, 4)]; b = max(B); print('\nnight %d span %.2f h: predicted speed %.1f %.1f "/h; strongest within 6" at extra speed %+d %+d "/h (S/N %.1f); at predicted speed %.1f; at zero motion (fixed star) %.1f; reversed %.1f' % (night, np.ptp(dt), *r, b[1], b[2], b[0], stack(0, 0)[hyp <= 6].max(), stack(-r[0], -r[1])[hyp <= 6].max(), stack(-2 * r[0], -2 * r[1])[hyp <= 6].max()))
    print('  speeds giving within 1 of the best:', sorted({(int(x[1]), int(x[2])) for x in B if x[0] > b[0] - 1}))
    p0 = where(z0['X'], z0['cov'], t0, T.mean(), b'699'); print('  known objects near it (SkyBoT, asteroids + comets, arcsec):', cone(T.mean(), p0[0], p0[1], '699', .08))
    if night == 53140:
        pa = where(za['X'], za['cov'], t0, T.mean(), b'699'); c = np.cos(np.radians(p0[1])); cx, cy = -(pa[0] - p0[0]) * 3600 * c, (pa[1] - p0[1]) * 3600; S = stack(0, 0); Si = np.linalg.inv(pa[2] + np.eye(2) * .8 ** 2); el = lambda X0, Y0: np.sqrt(np.einsum('nij,jk,nik->ni', np.stack([-(ox - X0), oy - Y0], -1), Si, np.stack([-(ox - X0), oy - Y0], -1))); v = S[el(cx, cy) < 3].max(); rng = np.random.default_rng(5); tr = []
        while len(tr) < 5000:
            a, b_ = rng.uniform(-185, 185, 2)
            if np.hypot(a, b_) < 25: continue
            tr.append(S[(np.abs(ox - a) < 14) & (np.abs(oy - b_) < 14) & (el(a, b_) < 3)].max()) if len(tr) % 1 == 0 else None
        tr = np.array(tr); print('  with the orbit from SSS + March only: best S/N in its 3-sigma area %.1f; share of 5000 random areas as good: %.4f' % (v, (tr >= v).mean()))
