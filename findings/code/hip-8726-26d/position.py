#!/usr/bin/env python3
"""HIP 8726 (TIC 404631341): where on the sky does the light go missing during the dips?
For every dip each pixel of the raw full-frame cut-out is fitted with a parabola in time plus a step during the dip. The image of the missing light is compared with the image of the
star itself (its average image, shifted): on the star, at every place within 45 arcsec, and on every neighbour that Gaia knows (neighbours.csv).
usage: python3 position.py [--data FOLDER]   (uses the cut-outs that make_light_curve.py has downloaded; writes position.json; needs numpy, scipy and astropy)"""
import csv, json, os
import numpy as np
from scipy.ndimage import map_coordinates, spline_filter
from make_light_curve import CUBES, HERE, P0, T0, cutout

T = 3.8 / 24                                                 # length of a dip in days
grid = np.arange(-45, 45.1, 1.5); total = np.zeros((len(grid), len(grid))); near = list(csv.DictReader(open(os.path.join(HERE, 'neighbours.csv')))); others = np.zeros(len(near)); on_star = 0.; dips = []
for s in sorted(CUBES):
    a, t, q = cutout(s); x0, y0, K = CUBES[s][5], CUBES[s][6], np.array(CUBES[s][7]); ok = (q == 0) & np.isfinite(a).all((0, 1)); a, t = a[:, :, ok].astype(float), t[ok]; yy, xx = np.mgrid[:15, :15]; d = np.hypot(xx - x0, yy - y0); m = np.median(a, 2); far = d > 3.2; b = a - np.median(a[far & (m <= np.percentile(m[far], 40))], 0)
    soft = spline_filter(np.clip(np.median(b, 2), 0, None), order=3); pix = d < 3.6; f = b[d < 2.1].sum(0); f /= np.median(f)
    for c in range(int((t[0] - T0) / P0) - 1, int((t[-1] - T0) / P0) + 2):
        e = T0 + c * P0; i = np.abs(t - e) < .4 * T; o = (np.abs(t - e) > .62 * T) & (np.abs(t - e) < 2.6 * T)
        if i.sum() < 3 or (o & (t < e)).sum() < 4 or (o & (t > e)).sum() < 4: continue
        k = i | o; X = np.stack([np.ones(k.sum()), t[k] - e, (t[k] - e)**2, i[k]], 1); C = np.linalg.inv(X.T @ X); B = C @ X.T; Y = b[:, :, k][pix]; co = Y @ B.T; D, E = -co[:, 3], 1.4826 * np.median(np.abs(Y - co @ X.T), 1) * np.sqrt(C[3, 3]) + 1e-9; w = B @ f[k]; dips.append(dict(sector=s, cycle=c, depth_ppm=round(-1e6 * w[3]), error_ppm=round(1e6 * 1.4826 * float(np.median(np.abs(f[k] - X @ w))) * float(np.sqrt(C[3, 3])))))
        def chi2(dx, dy):
            Q = np.stack([map_coordinates(soft, [yy[pix] - dy, xx[pix] - dx], order=3, prefilter=False, mode='nearest'), np.ones(pix.sum())], 1) / E[:, None]; return float((((D / E) - Q @ np.linalg.lstsq(Q, D / E, rcond=None)[0])**2).sum())
        total += np.array([[chi2(*(K @ [x, y])) for x in grid] for y in grid]); on_star += chi2(0, 0); others += [chi2(*(K @ [float(n['east_arcsec']), float(n['north_arcsec'])])) for n in near]
w = np.exp(-(total - total.min()) / 2); w /= w.sum(); E, N = np.meshgrid(grid, grid); e, n = (w * E).sum(), (w * N).sum(); D = np.array([[d['depth_ppm'], d['error_ppm']] for d in dips], float); g = D[:, 1]**-2.; mean = (g * D[:, 0]).sum() / g.sum()
R = dict(dips=dips, mean_depth_ppm=[round(mean), round(g.sum()**-.5)], chi2_of_single_depths=[round(float((g * (D[:, 0] - mean)**2).sum()), 1), len(D) - 1], missing_light_east_north_arcsec=[round(float(e), 1), round(float(n), 1)], errors_arcsec=[round(max(float((w * (E - e)**2).sum())**.5, .4), 1), round(max(float((w * (N - n)**2).sum())**.5, .4), 1)],
         neighbours=[dict(name=v['name'], distance_arcsec=float(v['distance_arcsec']), G=float(v['G']), delta_chi2_against_star=round(float(x - on_star), 1)) for v, x in zip(near, others)]); json.dump(R, open(os.path.join(HERE, 'position.json'), 'w'), indent=1); print(json.dumps(R)[:2500])
