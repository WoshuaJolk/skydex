#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""Blind scan of the one-degree field around each group, and the same scan of shuffled skies.

usage: python3 blind_scan.py NAME SHUFFLES CCATS_CLUSTERS_PARQUET FOLDER [FOLDER ...]      NAME: D0748, O, X2 or D1000 (Y1 lies in the field of D0748)
Every motion (step 0.15 mas/yr), every place (0.3 arcmin) and three circle sizes are tried, without telling the program where the group is; only stars
that fit the group's parallax are used. The 40 strongest crowds (25 in a shuffled sky) then get the joint fit of groups.py. Dust windows show up as crowds that are broad in
motion (extra scatter at the limit of 0.3 mas/yr). Shuffled skies keep every star's place, but stars of like brightness swap motion and parallax.
"""
import sys, time
import numpy as np, pyarrow.parquet as pq
from scipy.ndimage import maximum_filter
from groups import START, cone, file_index, fit, plane

PX, N, STEP = 0.3, 400, 0.15


def scan(d, x, y, plx, top=40):
    e = np.hypot(d['pmra_error'], d['pmdec_error']) / 2 ** .5; q = np.isfinite(d['pmra']) & (e < .3) & (abs(d['parallax'] - plx) < 2.5 * np.hypot(d['parallax_error'], .02)); ix, iy = ((x + 60) / PX).astype(int), ((y + 60) / PX).astype(int)
    q &= (ix >= 0) & (ix < N) & (iy >= 0) & (iy < N); g = np.minimum(np.arange(N), N - np.arange(N)) * PX; rr = np.hypot(*np.meshgrid(g, g, indexing='ij')); F, B = np.fft.rfft2, lambda z: np.fft.irfft2(z, (N, N))
    disc = [(r, F((rr <= r).astype(float))) for r in (.6, 1., 1.5)]; ann = F(((rr > 3) & (rr <= 8)).astype(float)); al = np.zeros((N, N)); np.add.at(al, (ix[q], iy[q]), 1); cov = (B(F(al) * disc[1][1]) >= 3).astype(float); C = F(cov)
    A = [np.maximum(B(C * k), 1) for _, k in disc]; Aa = np.maximum(B(C * ann), 1); full = B(C * ann) > .5 * B(C * ann).max(); u1, u2, s1, s2, co = (d[k][q] for k in ('pmra', 'pmdec', 'pmra_error', 'pmdec_error', 'pmra_pmdec_corr')); pix = ix[q] * N + iy[q]
    a, b, c = s1 ** 2 + .0009, s2 ** 2 + .0009, co * s1 * s2; det = a * b - c * c; P = []; tries = 0
    for m1 in np.arange(*np.percentile(u1, [4, 96]), STEP):
        n = abs(u1 - m1) < 1.2; g1, an, bn, cn, dn, v2, pn = u1[n] - m1, a[n], b[n], c[n], det[n], u2[n], pix[n]
        for m2 in np.arange(*np.percentile(u2, [4, 96]), STEP):
            g2 = v2 - m2; z = (bn * g1 * g1 - 2 * cn * g1 * g2 + an * g2 * g2) / dn < 6
            if z.sum() < 200: continue
            tries += 1; H = F(np.bincount(pn[z], minlength=N * N).reshape(N, N).astype(float)); bg = np.maximum(B(H * ann), 0) / Aa
            for (r, k), ar in zip(disc, A):
                n0 = np.rint(B(H * k)); mu = np.maximum(bg * ar, .15); s = np.sqrt(2 * np.maximum(n0 * np.log(np.maximum(n0, 1e-9) / mu) - (n0 - mu), 0)) * (n0 > mu) * (n0 >= 6) * full * (cov > 0)
                P += [(s.flat[p], (p // N + .5) * PX - 60, (p % N + .5) * PX - 60, m1, m2) for p in np.flatnonzero((s > 4.8) & (s == maximum_filter(s, 9)))]
    keep = []
    for p in sorted(P, reverse=True):
        if all(np.hypot(p[1] - k[1], p[2] - k[2]) > 2.5 or np.hypot(p[3] - k[3], p[4] - k[4]) > .6 for k in keep): keep.append(p)
        if len(keep) == top: break
    return keep, tries


def main(name, shuffles, ccats, folders):
    ra, dec, _, _, plx, _ = START[name]; d, _ = cone(ra, dec, 1.0, file_index(folders)); d = {k: v for k, v in d.items() if v.dtype != np.int64}; x, y = plane(d['ra'], d['dec'], ra, dec); t = pq.read_table(ccats, columns=['name', 'ra', 'dec', 'pmra', 'pmdec']).to_pydict(); lx, ly = plane(np.array(t['ra']), np.array(t['dec']), ra, dec)
    ours = {n: plane(np.array([v[0]]), np.array([v[1]]), ra, dec) + (v[2], v[3]) for n, v in START.items()}; order = np.argsort(d['phot_g_mean_mag'])
    for run in range(shuffles + 1):
        t0 = time.time(); s = dict(d)
        if run:
            rng = np.random.default_rng(run); o = order.copy()
            for i in range(0, len(o), 50): o[i:i + 50] = rng.permutation(o[i:i + 50])
            for k in ('pmra', 'pmdec', 'pmra_error', 'pmdec_error', 'pmra_pmdec_corr', 'parallax', 'parallax_error'): v = d[k].copy(); v[order] = d[k][o]; s[k] = v
        crowds, tries = scan(s, x, y, plx, 25 if run else 40); R = []
        for p in crowds:
            try: f, _ = fit(s, x, y, (p[1], p[2], p[3], p[4], plx))
            except Exception: continue
            near = [n for n, a, b, c, e in zip(t['name'], lx, ly, t['pmra'], t['pmdec']) if np.hypot(a - f['x'], b - f['y']) < 4 and np.hypot(c - f['pm'][0], e - f['pm'][1]) < .4]; me = [n for n, v in ours.items() if np.hypot(v[0][0] - f['x'], v[1][0] - f['y']) < 1.5 and np.hypot(v[2] - f['pm'][0], v[3] - f['pm'][1]) < .3]
            R.append((f['score'], f['N'], f['a'], f['extra'], f['x'], f['y'], *f['pm'], '<<< ' + me[0] if me else 'CCATS: ' + near[0] if near and not run else ''))
        R.sort(key=lambda z: -z[0]); R = [z for i, z in enumerate(R) if all(np.hypot(z[4] - q[4], z[5] - q[5]) > 2 or np.hypot(z[6] - q[6], z[7] - q[7]) > .3 for q in R[:i])]; tight, broad = [z for z in R if z[3] < .15], [z for z in R if z[3] >= .15]
        print('%s field, %s: %d stars, %d motions tried, %.0f s | best score of a crowd tight in motion %.0f, broad %.0f' % (name, 'SHUFFLED %d' % run if run else 'REAL SKY', len(x), tries, time.time() - t0, tight[0][0] if tight else 0, broad[0][0] if broad else 0), flush=True)
        for z in tight[:9 if not run else 2]: print('   score %6.1f  stars %5.1f  radius %.2f  extra scatter %.3f  at %+6.1f %+6.1f arcmin, motion %+.2f %+.2f  %s' % z, flush=True)


if __name__ == '__main__':
    if len(sys.argv) < 5: sys.exit(__doc__)
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:])
