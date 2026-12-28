#!/usr/bin/env python3
"""TIC 377153067: where on the sky does the light go missing during the dips?
For every dip of each of the two signals, each pixel of the raw full-frame cut-out is fitted with a parabola in time plus a step during the dip: the steps are an image of the missing light. It is compared with the image
of ONE star (a round blob, 1.9 pixels wide at half height) placed on the star, at every place within 45 arcsec, and on every neighbour that Gaia knows (neighbours.csv). The star's own average image is
not used, because a bright giant 22 arcsec away is part of it. The noise of every pixel, and how the noise of neighbouring pixels goes together, comes from 260 false times per sector.
usage: python3 position.py [--data FOLDER]   (uses the cut-outs that make_light_curve.py has downloaded; writes position.json; needs numpy, scipy and astropy)"""
import csv, json, math, os
import numpy as np
from make_light_curve import CUBES, HERE, SIGNALS, cutout

T14, WIDTH, ALL = {'b': 4.2, 'c': 3.4}, 1.9 / 2.35, {}                               # length of the dips in hours; width of the image of a star in pixels
for W in SIGNALS:
    print('signal', W, flush=True)
    grid = np.arange(-45, 45.1, 1.5); near = list(csv.DictReader(open(os.path.join(HERE, 'neighbours.csv')))); P0, T0 = SIGNALS[W]; T = T14[W] / 24; rng = np.random.default_rng(1); total = np.zeros((len(grid), len(grid))); others = np.zeros(len(near)); sectors = []; gain = 0.
    for s in sorted(CUBES):
        a, t, q = cutout(s); x0, y0, K = CUBES[s][5], CUBES[s][6], np.array(CUBES[s][7]); sums = a.sum((0, 1)); ok = (q == 0) & np.isfinite(a).all((0, 1)) & (sums > .5 * np.nanmedian(sums)); a, t = a[:, :, ok].astype(float), t[ok]; yy, xx = np.mgrid[:15, :15]; d = np.hypot(xx - x0, yy - y0); m = np.median(a, 2); far = d > 3.5; b = a - np.median(a[far & (m <= np.percentile(m[far], 40))], 0); use = d < 4.5
        def step(e):
            i = np.abs(t - e) < .42 * T; o = (np.abs(t - e) > .65 * T) & (np.abs(t - e) < 2.5 * T); l, h = o & (t < e), o & (t > e)
            if i.sum() < (2 if np.median(np.diff(t)) > .015 else 3) or l.sum() < 3 or h.sum() < 3: return None
            k = i | o; X = np.stack([np.ones(k.sum()), t[k] - e, (t[k] - e)**2, i[k]], 1); return -(b[:, :, k][use] @ np.linalg.pinv(X)[3])
        D = [x for x in (step(T0 + n * P0) for n in range(math.ceil((t[0] - T0) / P0), math.floor((t[-1] - T0) / P0) + 1)) if x is not None]; F = []
        for e in rng.uniform(t[0] + .3, t[-1] - .3, 260):
            if np.abs((e - T0 + P0 / 2) % P0 - P0 / 2) > 2.2 * T: x = step(e); F += [x] if x is not None else []
        if not D or len(F) < 40: continue
        F = np.array(F); F -= np.median(F, 0); sd = 1.4826 * np.median(np.abs(F), 0); F = np.clip(F, -6 * sd, 6 * sd) / sd; I = np.linalg.inv(.85 * F.T @ F / len(F) + .15 * np.eye(len(sd))) * len(D); y = np.clip(np.array(D), -6 * sd, 6 * sd).mean(0) / sd; flat = np.ones(len(sd)) / sd
        def fit(px, py):
            p = np.exp(-((xx - px)**2 + (yy - py)**2) / 2 / WIDTH**2); A = np.stack([(p / p.sum())[use] / sd, flat], 1); C = np.linalg.inv(A.T @ I @ A); c = C @ A.T @ I @ y; r = y - A @ c; return float(r @ I @ r), float(c[0]), float(C[0, 0]**.5)
        at = lambda e, n: fit(*(np.array([x0, y0]) + K @ [e, n])); star = at(0, 0); total += np.array([[at(e, n)[0] for e in grid] for n in grid]); no = [at(float(v['east_arcsec']), float(v['north_arcsec']))[0] - star[0] for v in near]; others += no; gain += (star[1] / star[2])**2
        sectors.append(dict(sector=s, dips=len(D), missing_light_on_the_star_sigma=round(star[1] / star[2], 1), best_neighbour=min(zip([round(v, 1) for v in no], [v['name'] for v in near])))); print(sectors[-1], flush=True)
    w = np.exp(-(total - total.min()) / 2); w /= w.sum(); E, N = np.meshgrid(grid, grid); e, n = (w * E).sum(), (w * N).sum(); j = np.unravel_index(total.argmin(), total.shape)
    R = dict(sectors=sectors, on_the_star_sigma=round(gain**.5, 1), missing_light_east_north_arcsec=[round(float(e), 1), round(float(n), 1)], errors_arcsec=[round(max(float((w * (E - e)**2).sum())**.5, .4), 1), round(max(float((w * (N - n)**2).sum())**.5, .4), 1)],
             neighbours=[dict(name=v['name'], distance_arcsec=float(v['distance_arcsec']), G=float(v['G']), delta_chi2_against_star=round(float(x), 1)) for v, x in zip(near, others)])
    ALL[W] = R; print({k: v for k, v in R.items() if k not in ('neighbours', 'sectors')}, 'nearest in chi2:', sorted((v['delta_chi2_against_star'], v['name'], v['distance_arcsec']) for v in R['neighbours'])[:3], flush=True)
json.dump(ALL, open(os.path.join(HERE, 'position.json'), 'w'), indent=1)
