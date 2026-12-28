#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""How high does chance reach? The 1 degree field around each group is scanned once as it is and eight times as a shuffled sky, always in the same way.

usage: python3 shuffled_skies.py FOLDER [FOLDER ...] [--jobs N]      same files as groups.py; writes shuffled_skies.txt (about 10 s per sky and process)
The scan is told the center of the motion window (2.5 mas/yr wide) and the parallax (2.5 sigma), not the place: motion cells every 0.1 mas/yr, circles of 0.7, 1.2, 2.0 and 3.0 arcmin against a ring of 4 to 9 arcmin,
within 50 arcmin. The best crowds get the joint fit of groups.py. Shuffled skies: every star keeps its place but takes motion, parallax and errors from a star of the same brightness in the field ("fixed"), or is also moved by a random
step of 4 arcmin ("moved"). In "fixed" skies real clusters and gaps in the dust stay behind as crowds of every motion; the fit answers them with a wide spread in motion, so crowds are sorted into tight (spread up to 0.10 mas/yr) and broad.
"""
import sys
from groups import *
import scipy.fft as sf
from scipy.ndimage import maximum_filter

PIX, N, CIRCLES = 0.4, 300, (.7, 1.2, 2., 3.); H = PIX * N / 2; CEN = (np.arange(N) + .5) * PIX - H; KEEP = ('pmra', 'pmdec', 'parallax', 'pmra_error', 'pmdec_error', 'parallax_error', 'pmra_pmdec_corr', 'phot_g_mean_mag')


def kernel(f): g = np.minimum(np.arange(N), N - np.arange(N)) * PIX; return sf.rfft2(f(np.hypot(*np.meshgrid(g, g, indexing='ij'))).astype(np.float32), workers=1)


DISK, RING = [kernel(lambda R, r=r: R <= r) for r in CIRCLES], kernel(lambda R: (R > 4) & (R <= 9)); inv = lambda F: sf.irfft2(F, (N, N), workers=1)


def scan(x, y, d, cov, m1, m2, npeaks):
    i, j = ((x + H) / PIX).astype(int), ((y + H) / PIX).astype(int); w = (i >= 0) & (i < N) & (j >= 0) & (j < N); cell = (i * N + j)[w]; u1, u2 = d['pmra'][w], d['pmdec'][w]; a, b, c = d['pmra_error'][w] ** 2 + .0009, d['pmdec_error'][w] ** 2 + .0009, (d['pmra_pmdec_corr'] * d['pmra_error'] * d['pmdec_error'])[w]; det = a * b - c * c
    C = sf.rfft2(cov.astype(np.float32)); Ad = [np.maximum(inv(C * K), .3) for K in DISK]; Ar = inv(C * RING); one = sf.rfft2(np.ones((N, N), np.float32)); full = [float(inv(one * K).max()) for K in DISK]; use = (Ar > .55 * Ar.max()) & (cov > 0) & (np.hypot(*np.meshgrid(CEN, CEN, indexing='ij')) < 50); Ar = np.maximum(Ar, 1); P = []
    for s1 in np.arange(-1.25, 1.2501, .1):
        g1 = u1 - m1 - s1; n = abs(g1) < 1; q1, an, bn, cn, dn, un, ce = g1[n], a[n], b[n], c[n], det[n], u2[n], cell[n]
        for s2 in np.arange(-1.25, 1.2501, .1):
            q2 = un - m2 - s2; q = (bn * q1 * q1 - 2 * cn * q1 * q2 + an * q2 * q2) < 6 * dn
            if q.sum() < 60: continue
            F = sf.rfft2(np.bincount(ce[q], minlength=N * N).reshape(N, N).astype(np.float32), workers=1); B = np.maximum(inv(F * RING), 0) / Ar; best = np.zeros((N, N), np.float32)
            for K, A, f in zip(DISK, Ad, full): k = np.rint(inv(F * K)); mu = np.maximum(B * A, .12); t = np.sqrt(np.maximum(2 * (k * np.log(np.maximum(k, 1e-3) / mu) - (k - mu)), 0)); best = np.maximum(best, t * ((k > mu) & (k >= 6) & (A > .8 * f)))
            best = best * use
            if best.max() > 4.2: P += [(float(best.flat[z]), CEN[z // N], CEN[z % N], m1 + s1, m2 + s2) for z in np.flatnonzero((best > 4.2) & (best == maximum_filter(best, 7)))]
    P.sort(reverse=True); keep = []
    for p in P:
        if all(np.hypot(p[1] - k[1], p[2] - k[2]) > 3 or np.hypot(p[3] - k[3], p[4] - k[4]) > .4 for k in keep): keep.append(p)
        if len(keep) >= npeaks: break
    return keep


def sky(job):
    n, folders, k = job; idx = file_index(folders); ra, dec, m1, m2 = START[n]; d, _ = cone(ra, dec, 1.0, idx); x, y = plane(d['ra'], d['dec'], ra, dec); good, e = well(d); f = Fit(d, x, y, good, e, m1, m2).best()[1]; pl = min(max(f[7], 0.), 1.); d = {c: d[c] for c in KEEP}
    gx, gy = np.meshgrid(CEN, CEN, indexing='ij'); cov = (covered(gx.ravel(), gy.ravel(), ra, dec, idx) & (np.hypot(gx, gy).ravel() < 60)).reshape(N, N)
    if k:
        rng = np.random.default_rng([k, int(n[-2:])]); g = np.nan_to_num(d['phot_g_mean_mag'], nan=21.5); o = np.argsort(g + rng.uniform(-.12, .12, len(g))); new = o.copy()
        for a in range(0, len(o), 400): new[a:a + 400] = rng.permutation(o[a:a + 400])
        src = np.empty(len(o), int); src[o] = new; d = {c: v[src] for c, v in d.items()}; good, e = good[src], e[src]
        if k % 2 == 0: x, y = x + rng.normal(0, 4, len(x)), y + rng.normal(0, 4, len(y))
    q = good & (e < .3) & (abs(d['parallax'] - pl) < 2.5 * np.hypot(d['parallax_error'], .03)); S = {c: d[c][q].astype(np.float32) for c in KEEP}; out = []
    for p in scan(x[q], y[q], S, cov, m1, m2, 5 if k else 40):
        w = np.hypot(x - p[1], y - p[2]) < ROUT + 1; F = Fit({c: v[w] for c, v in d.items()}, x[w] - p[1], y[w] - p[2], good[w], e[w], p[3], p[4])
        if len(F.I) > 30: s, z = F.best(plx=(max(pl, .05), .25, .6)); out.append((s, z[6], p[0], p[1] + z[1], p[2] + z[2], z[4], z[5]))
    return n, k, out, (f[1], f[2], f[4], f[5]), float(cov[np.hypot(gx, gy) < 50].sum() * PIX ** 2 / 3600)


if __name__ == '__main__':
    from multiprocessing import Pool; A = sys.argv[1:]; J = int(A.pop(A.index('--jobs') + 1)) if '--jobs' in A else 1; A = [a for a in A if a != '--jobs']
    if not A: sys.exit(__doc__)
    log = open(os.path.join(HERE, 'shuffled_skies.txt'), 'w', encoding='utf-8', newline='\n'); T, B, area = [], [], 0.

    def say(*a): s = ' '.join(str(z) for z in a); print(s, flush=True); log.write(s + '\n')
    with Pool(J, maxtasksperchild=9) as pool:
        R = {}; tasks = [(n, A, k) for n in START for k in range(9)]
        for n, k, out, own, ar in pool.imap(sky, tasks):
            if k == 0:
                hit = [i for i, p in enumerate(out) if np.hypot(p[3] - own[0], p[4] - own[1]) < 1.5 and np.hypot(p[5] - own[2], p[6] - own[3]) < .25]; say('%s  real sky: %s' % (n, 'found as crowd %d of the scan (%.1f sigma), fit score %.0f, spread %.3f' % (hit[0] + 1, out[hit[0]][2], out[hit[0]][0], out[hit[0]][1]) if hit else 'NOT among the first 40 crowds')); R[n] = [[], []]
            else:
                area += ar
                for p in out: R[n][int(p[1] > .101)].append(p[0]); (B if p[1] > .101 else T).append(p[0])
                if k == 8: say('      eight shuffled skies: best tight crowds %s; best broad crowds %s' % tuple(' '.join('%.0f' % z for z in sorted(v, reverse=True)[:4]) or 'none' for v in R[n]))
    say('\nAll %d shuffled skies (%.0f square degrees in all): %d tight crowds, highest scores %s; %d broad crowds, highest %s' % (8 * len(START), area, len(T), ' '.join('%.0f' % z for z in sorted(T, reverse=True)[:6]), len(B), ' '.join('%.0f' % z for z in sorted(B, reverse=True)[:6])))
