#!/usr/bin/env python3
"""TIC 162494262: where on the sky does the light go missing during the dips?
The dips are too weak to be placed one by one, so all of them are put together. For every dip each pixel of the raw full-frame cut-out is fitted with a parabola in time plus a step during the dip: the steps
are an image of the missing light. This image is compared with the star's own average image: how much of it is missing (depth), and how far it is shifted to the east and to the north. The real noise of these
three numbers, and how they go together, comes from the same measurement at all other moments of the sector. A dip is left out if one of its three numbers lies more than 6 sigma from the median dip, up or
down (a spoiled image, not a dip). Then every neighbour that Gaia knows (neighbours.csv) is tried as the source instead of the star.
A round blob in place of the star's own image would put the star itself about 5 arcsec beside its true place, because the images of TESS are not round; that is why it is not used.
usage: python3 position.py [--data FOLDER]   (uses the cut-outs that make_light_curve.py has downloaded; writes position.json; needs numpy, scipy and astropy)"""
import csv, json, math, os
import numpy as np
from scipy.ndimage import map_coordinates, spline_filter
from make_light_curve import CUBES, HERE, P0, T0, cutout

T, CUT = 2.3 / 24, 6.; near = list(csv.DictReader(open(os.path.join(HERE, 'neighbours.csv')))); place = [(float(v['east_arcsec']), float(v['north_arcsec'])) for v in near]; found = []
for s in sorted(CUBES):
    a, t, q = cutout(s); x0, y0, K = CUBES[s][5], CUBES[s][6], np.array(CUBES[s][7]); ok = (q == 0) & np.isfinite(a).all((0, 1)); a, t = a[:, :, ok].astype(float), t[ok]; yy, xx = np.mgrid[:15, :15]; d = np.hypot(xx - x0, yy - y0); m = np.median(a, 2); far = d > 3.5
    b = a - np.median(a[far & (m <= np.percentile(m[far], 40))], 0); own = np.median(b, 2); use = d < 3.6; soft = spline_filter(np.clip(own, 0, None), order=3); dt = np.median(np.diff(t))
    def step(e):
        i = np.abs(t - e) < .45 * T; o = (np.abs(t - e) > .65 * T) & (np.abs(t - e) < max(2.5 * T, .3)); l, h = o & (t < e), o & (t > e)
        if i.sum() < max(2, .5 * T / dt) or l.sum() < 4 or h.sum() < 4: return None
        k = i | o; X = np.stack([np.ones(k.sum()), t[k] - e, (t[k] - e)**2, i[k]], 1); return -(b[:, :, k][use] @ np.linalg.pinv(X)[3])
    events = [T0 + n * P0 for n in range(math.ceil((t[0] - T0) / P0), math.floor((t[-1] - T0) / P0) + 1)]; D = [(e, x) for e, x in ((e, step(e)) for e in events) if x is not None]
    F = [x for x in (step(e) for e in np.arange(t[0] + .2, t[-1] - .2, max(T / 3, dt)) if np.abs((e - T0 + P0 / 2) % P0 - P0 / 2) > 1.6 * T) if x is not None]
    if not D or len(F) < 40: continue
    F = np.array(F); sd = 1.4826 * np.median(np.abs(F - np.median(F, 0)), 0) + 1e-9; image = lambda e, n: map_coordinates(soft, [yy[use] - (K @ [e, n])[1], xx[use] - (K @ [e, n])[0]], order=3, prefilter=False, mode='nearest')
    X = np.stack([image(0, 0), (image(4, 0) - image(-4, 0)) / 8, (image(0, 4) - image(0, -4)) / 8, np.ones(use.sum())], 1) / sd[:, None]; G = np.linalg.pinv(X)[:3] / sd          # depth, depth x arcsec east, depth x arcsec north
    v = np.array([G @ x for _, x in D]); f = np.array([G @ x for x in F]); f -= np.median(f, 0); w = 1.4826 * np.median(np.abs(f), 0); f = np.clip(f, -4.5 * w, 4.5 * w); V = f.T @ f / len(f); found += [dict(sector=s, mid_btjd=round(e, 3), v=x, V=V, near=[G @ image(*p) for p in place]) for (e, _), x in zip(D, v)]
A = np.array([x['v'] / np.sqrt(np.diag(x['V'])) for x in found]); bad = (np.abs(A - np.median(A, 0)) > CUT).any(1); left = [dict(sector=x['sector'], mid_btjd=x['mid_btjd'], depth_ppm=round(1e6 * x['v'][0])) for x, z in zip(found, bad) if z]; good = [x for x, z in zip(found, bad) if not z]
H = np.zeros((3, 3)); y = np.zeros(3)
for x in good: I = np.linalg.inv(x['V']); H += I; y += I @ x['v']
C = np.linalg.inv(H); r = C @ y; J = np.array([[-r[1] / r[0], 1, 0], [-r[2] / r[0], 0, 1]]) / r[0]; S = J @ C @ J.T
def chi2(shape):          # best share of the light from one place, and what is left over
    p = q = c = 0.
    for x in good: I = np.linalg.inv(x['V']); u = shape(x); p += u @ I @ u; q += u @ I @ x['v']; c += x['v'] @ I @ x['v']
    return c - q * q / p, q / p, p**-.5
star = chi2(lambda x: np.array([1., 0, 0])); N = []
for k, v in enumerate(near): c = chi2(lambda x: x['near'][k]); N.append(dict(name=v['name'], distance_arcsec=float(v['distance_arcsec']), G=float(v['G']), delta_chi2_against_star=round(c[0] - star[0], 1), brighter_during_the_dips=bool(c[1] < 0)))
R = dict(dips=len(good), left_out=left, depth_on_the_star_ppm=[round(1e6 * star[1]), round(1e6 * star[2])], on_the_star_sigma=round(star[1] / star[2], 1), missing_light_east_north_arcsec=[round(float(r[1] / r[0]), 1), round(float(r[2] / r[0]), 1)], errors_arcsec=[round(float(S[0, 0]**.5), 1), round(float(S[1, 1]**.5), 1)],
         chi2_on_the_star=[round(star[0], 1), 3 * len(good) - 1], neighbours=N, single_dips=[dict(sector=x['sector'], mid_btjd=x['mid_btjd'], depth_ppm=round(1e6 * x['v'][0]), error_ppm=round(1e6 * x['V'][0, 0]**.5)) for x in good])
json.dump(R, open(os.path.join(HERE, 'position.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in R.items() if k != 'single_dips'}))
