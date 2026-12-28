#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""Five compact star groups in Gaia DR4: this script makes every number of the entry except those of the blind scan (blind_scan.py).

usage: python3 groups.py FOLDER [FOLDER ...]      folders that hold the public GaiaSource_*.parquet files named in the entry
Needs numpy, scipy, pyarrow, astropy, astropy-healpix. Reads phot.csv and faint_X2.csv next to it. Writes results.txt, catalog.csv, members.csv.
"""
import csv, glob, os, re, sys
import numpy as np, pyarrow as pa, pyarrow.parquet as pq, astropy.units as u
from astropy.coordinates import SkyCoord
from astropy_healpix import HEALPix
from scipy.optimize import minimize
from scipy.spatial import cKDTree
from scipy.stats import ks_2samp

HERE = os.path.dirname(os.path.abspath(__file__))
# starting values only (degrees, mas/yr, mas); place, motion, size and parallax are fitted again below. R = counting radius in arcmin.
START = {'D0748': (158.42, -61.98, -3.3, 2.0, 0.0, 1.0), 'Y1': (159.75, -61.57, -3.3, 1.9, 0.0, 1.0), 'O': (45.19, 62.54, -0.7, 0.1, 0.15, 1.5),
         'X2': (358.36, 65.56, -2.6, -0.6, 0.12, 1.5), 'D1000': (154.30, -60.33, -4.4, 2.6, 0.06, 1.0)}
COLS = ['source_id', 'ra', 'dec', 'parallax', 'parallax_error', 'pmra', 'pmra_error', 'pmdec', 'pmdec_error', 'pmra_pmdec_corr', 'phot_g_mean_mag', 'bp_rp',
        'phot_bp_mean_flux_over_error', 'phot_rp_mean_flux_over_error', 'tentative_parallax_bias']
BASE = '0123456789AB'


# ---------------------------------------------------------------- reading
def file_index(folders):
    d = {}
    for r in folders:
        for f in sorted(glob.glob(os.path.join(r, 'GaiaSource_*.parquet'))):
            m = re.match(r'GaiaSource_([0-9AB]+)_\d+_\d+', os.path.basename(f))
            d.setdefault(m[1], {}).setdefault(os.path.basename(f), f)
    return d


def cell_name(p, order):
    return BASE[p >> (2 * order)] + ''.join(str((p >> (2 * k)) & 3) for k in range(order - 1, -1, -1))


def owner(p, order, idx):
    s = cell_name(int(p), order)
    return next((s[:k] for k in range(len(s), 1, -1) if s[:k] in idx), None)


def cone(ra, dec, rad, idx, order=9):
    pix = HEALPix(nside=2 ** order, order='nested', frame='icrs').cone_search_lonlat(ra * u.deg, dec * u.deg, radius=rad * u.deg)
    keys = sorted({k for k in (owner(p, order, idx) for p in pix) if k}); sh = 2 * (12 - order) + 35; out = []
    lo, hi = [int(p) << sh for p in pix], [(int(p) + 1) << sh for p in pix]
    for k in keys:
        for f in idx[k].values():
            pf = pq.ParquetFile(f); c = pf.schema_arrow.names.index('source_id')
            for g in range(pf.metadata.num_row_groups):
                s = pf.metadata.row_group(g).column(c).statistics
                if s is not None and s.has_min_max and not any(h > s.min and l <= s.max for l, h in zip(lo, hi)): continue
                t = pf.read_row_group(g, columns=COLS); x, y = plane(np.asarray(t['ra']), np.asarray(t['dec']), ra, dec); near = np.asarray(np.hypot(x, y) < rad * 60)
                if near.any(): out.append(t.filter(pa.array(near)))
    t = pa.concat_tables(out); d = {c: np.asarray(t[c].to_numpy(zero_copy_only=False), np.int64 if c == 'source_id' else float) for c in COLS}
    _, i = np.unique(d['source_id'], return_index=True); return {c: v[i] for c, v in d.items()}, keys


def plane(ra, dec, ra0, dec0):
    """arcmin east and north of (ra0, dec0), tangent plane"""
    r, d, r0, d0 = (np.radians(v) for v in (ra, dec, ra0, dec0)); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(r - r0)
    c = np.where(c > 0.5, c, np.nan)
    return np.degrees(np.cos(d) * np.sin(r - r0) / c) * 60, np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(r - r0)) / c) * 60


def back(x, y, ra0, dec0):
    c = SkyCoord(ra0 * u.deg, dec0 * u.deg).skyoffset_frame(); s = SkyCoord(np.atleast_1d(x) / 60 * u.deg, np.atleast_1d(y) / 60 * u.deg, frame=c).icrs; return s.ra.deg, s.dec.deg


def covered(x, y, ra0, dec0, idx, order=11):
    """is this spot inside the files that were read? (one Gaia file can end near a group)"""
    a, b = back(x, y, ra0, dec0); p = HEALPix(nside=2 ** order, order='nested', frame='icrs').lonlat_to_healpix(a * u.deg, b * u.deg)
    known = {q: owner(q, order, idx) is not None for q in np.unique(p)}; return np.array([known[q] for q in p])


# ---------------------------------------------------------------- the group: joint fit of place, size, motion and parallax against the field
def fit(d, x, y, p0, emax=0.35, rmax=6.0):
    x0, y0, pm1, pm2, plx = p0; e = np.hypot(d['pmra_error'], d['pmdec_error']) / 2 ** .5; r = np.hypot(x - x0, y - y0)
    q = np.isfinite(d['pmra']) & (e < emax) & (abs(d['pmra'] - pm1) < 1.6) & (abs(d['pmdec'] - pm2) < 1.6) & (abs(d['parallax'] - plx) < 4 * np.hypot(d['parallax_error'], .05))
    I, F = np.flatnonzero(q & (r < rmax)), np.flatnonzero(q & (r > 4) & (r < 14)); X, Y = x[I] - x0, y[I] - y0; A = np.pi * rmax ** 2
    u1, u2, w, s1, s2, sw, co = (d[k][I] for k in ('pmra', 'pmdec', 'parallax', 'pmra_error', 'pmdec_error', 'parallax_error', 'pmra_pmdec_corr'))
    o = F[np.argsort(e[F])]; le = np.log(e[o]); n = min(1200, len(o)); k0 = np.searchsorted(le, np.log(e[I])); bg = np.empty(len(I))
    for j in range(len(I)):       # field density in motion and parallax at this star, from the 1,200 ring stars of most similar error
        a = max(0, min(len(o) - n, k0[j] - n // 2)); z = o[a:a + n]; h, hp = max(.12, .5 * e[I[j]]), max(.05, .5 * sw[j])
        bg[j] = np.mean(np.exp(-.5 * ((d['pmra'][z] - u1[j]) ** 2 + (d['pmdec'][z] - u2[j]) ** 2) / h ** 2 - .5 * ((d['parallax'][z] - w[j]) / hp) ** 2)) / (2 * np.pi * h * h * (2 * np.pi) ** .5 * hp)
    bg = np.maximum(bg, 1e-5) / A

    def group(p):
        f, a0, b0, la, m1, m2, ls, pl = p; a = np.exp(la); v = np.exp(2 * ls); aa, bb, cc = s1 ** 2 + v, s2 ** 2 + v, co * s1 * s2; det = aa * bb - cc * cc; g1, g2 = u1 - m1, u2 - m2
        sky = (1 + ((X - a0) ** 2 + (Y - b0) ** 2) / a ** 2) ** -2 / (np.pi * a * a) / (1 - 1 / (1 + rmax ** 2 / a ** 2))      # Plummer; a is the projected half-number radius
        return sky * np.exp(-.5 * (bb * g1 * g1 - 2 * cc * g1 * g2 + aa * g2 * g2) / det) / (2 * np.pi * det ** .5) * np.exp(-.5 * ((w - pl) / sw) ** 2) / ((2 * np.pi) ** .5 * sw)

    def nll(p):
        if not 0 < p[0] < .9 or max(abs(p[1]), abs(p[2])) > 2 or not -2.3 < p[3] < 1.1 or not -6 < p[6] < -1.2 or max(abs(p[4] - pm1), abs(p[5] - pm2)) > .4: return 1e9
        return -np.sum(np.log(p[0] * group(p) + (1 - p[0]) * bg))
    best = None
    for f0, a0 in ((.02, .5), (.03, 1.)):
        p = np.array([f0, .05, .05, np.log(a0), pm1 + .02, pm2 + .02, np.log(.04), plx])
        for _ in range(3): z = minimize(nll, p, method='Nelder-Mead', options=dict(maxfev=4000, xatol=1e-4, fatol=1e-3)); p = z.x
        if best is None or z.fun < best.fun: best = z
    p = best.x; g = p[0] * group(p); prob = g / (g + (1 - p[0]) * bg); st = np.array([.003, .03, .03, .08, .006, .006, .15, .01]); H = np.zeros((8, 8))
    for i in range(8):
        for j in range(i, 8):
            a, b = np.zeros(8), np.zeros(8); a[i], b[j] = st[i], st[j]; H[i, j] = H[j, i] = (nll(p + a + b) - nll(p + a - b) - nll(p - a + b) + nll(p - a - b)) / (4 * st[i] * st[j])
    free = [0, 1, 2, 3, 4, 5, 7]; err = np.full(8, np.nan); err[free] = np.abs(np.diag(np.linalg.inv(H[np.ix_(free, free)]))) ** .5
    P = np.zeros(len(x)); P[I] = prob; return dict(score=2 * (-np.sum(np.log(bg)) - best.fun), N=prob.sum(), x=p[1] + x0, y=p[2] + y0, a=np.exp(p[3]), ea=np.exp(p[3]) * err[3], pm=(p[4], p[5]), epm=(err[4], err[5]), plx=p[7], eplx=err[7], extra=np.exp(p[6])), P


def alike(d, f, emax=0.35):
    """stars that match the fitted motion (chi2 < 6 with their own errors) and parallax (2.5 sigma)"""
    a, b, c = d['pmra_error'] ** 2 + .0004, d['pmdec_error'] ** 2 + .0004, d['pmra_pmdec_corr'] * d['pmra_error'] * d['pmdec_error']; g1, g2 = d['pmra'] - f['pm'][0], d['pmdec'] - f['pm'][1]
    e = np.hypot(d['pmra_error'], d['pmdec_error']) / 2 ** .5; good = np.isfinite(d['pmra']) & (e < emax)
    return good & ((b * g1 * g1 - 2 * c * g1 * g2 + a * g2 * g2) / (a * b - c * c) < 6) & (abs(d['parallax'] - f['plx']) < 2.5 * np.hypot(d['parallax_error'], .02)), good, e


def disk(l, b, dist, v0=232., r0=8.2, sun=(11.1, 12.24, 7.25)):
    """motion (l, b; mas/yr) of a star on a circular orbit in the disk, seen from the Sun; and its distance from the centre"""
    X, Y = dist * np.cos(b) * np.cos(l), dist * np.cos(b) * np.sin(l); R = np.hypot(r0 - X, Y); U, V, W = v0 * Y / R - sun[0], v0 * (r0 - X) / R - v0 - sun[1], -sun[2]
    return (-U * np.sin(l) + V * np.cos(l)) / 4.74047 / dist, (-(U * np.cos(l) + V * np.sin(l)) * np.sin(b) + W * np.cos(b)) / 4.74047 / dist, R


# ---------------------------------------------------------------- colors
def track(c, g, s, w0, order, rng, seeds):
    """best smooth curve color = poly(G); returns the summed weight of stars on it"""
    V, w2, top = np.vander((g - 18.5) / 2, order + 1), w0 ** 2 + s ** 2, -1.
    for _ in range(seeds):
        k = rng.choice(len(c), min(order + 2, len(c)), replace=False); p = np.linalg.lstsq(V[k], c[k], rcond=None)[0]
        for _ in range(60):
            q = c - V @ p; W = np.sqrt(np.exp(-.5 * q * q / w2) / w2 + 1e-9); n = np.linalg.lstsq(V * W[:, None], c * W, rcond=None)[0]; done = np.allclose(n, p, atol=1e-5); p = n
            if done: break
        if abs(p[0]) < 1.5: top = max(top, np.exp(-.5 * (c - V @ p) ** 2 / w2).sum())
    return top


def like_G(pool, g, stars, width):
    near = [pool[abs(g[pool] - g[i]) < width] for i in stars]; return [z if len(z) >= 10 else pool[np.argsort(abs(g[pool] - g[i]))[:10]] for z, i in zip(near, stars)]


def main(folders):
    idx = file_index(folders); rng = np.random.default_rng(20261228); log = open(os.path.join(HERE, 'results.txt'), 'w', encoding='utf-8', newline='\n'); cat, mem, D = [], [], {}

    def say(*a): s = ' '.join(str(z) for z in a); print(s); log.write(s + '\n')
    phot = [r for r in csv.DictReader(z for z in open(os.path.join(HERE, 'phot.csv'), encoding='utf-8') if z[0] != '#')]
    for n, (ra, dec, m1, m2, pl, R) in START.items():
        d, files = cone(ra, dec, 0.9, idx); x, y = plane(d['ra'], d['dec'], ra, dec); f, P = fit(d, x, y, (0, 0, m1, m2, pl)); a, b = back(f['x'], f['y'], ra, dec); a, b = float(a[0]), float(b[0])
        x, y = plane(d['ra'], d['dec'], a, b); r = np.hypot(x, y); g = d['phot_g_mean_mag']; m, good, e = alike(d, f); c = SkyCoord(a * u.deg, b * u.deg, pm_ra_cosdec=f['pm'][0] * u.mas / u.yr, pm_dec=f['pm'][1] * u.mas / u.yr).galactic
        t, q = rng.uniform(0, 2 * np.pi, 20000), np.sqrt(rng.uniform(9, 100, 20000)); ring = covered(q * np.cos(t), q * np.sin(t), a, b, idx).mean(); area = np.pi * 91 * ring; inR, rg = r < R, (r > 3) & (r < 10)
        k, mu = int((m & inR).sum()), (m & rg).sum() / area * np.pi * R * R; ko, mo = int((good & ~m & inR).sum()), (good & ~m & rg).sum() / area * np.pi * R * R
        # control places: same motion, 5 to 48 arcmin away, circle fully inside the files, not at another of the five groups
        t, q = rng.uniform(0, 2 * np.pi, 9000), np.sqrt(rng.uniform(25, 48 ** 2, 9000)); cx, cy = q * np.cos(t), q * np.sin(t); ok = covered(cx, cy, a, b, idx) & covered(cx + R, cy, a, b, idx) & covered(cx - R, cy, a, b, idx) & covered(cx, cy + R, a, b, idx) & covered(cx, cy - R, a, b, idx)
        for o in START.values(): ox, oy = plane(np.array([o[0]]), np.array([o[1]]), a, b); ok &= ~(np.hypot(cx - ox[0], cy - oy[0]) < 3)
        cx, cy = cx[ok][:3000], cy[ok][:3000]; T = cKDTree(np.c_[x[m], y[m]]); N = np.array([len(v) for v in T.query_ball_point(np.c_[cx, cy], R)])
        w = P / d['parallax_error'] ** 2; w[P < .5] = 0; bias = np.nansum(w * d['tentative_parallax_bias']) / w[np.isfinite(d['tentative_parallax_bias'])].sum(); px = f['plx'] - bias; tot = np.hypot(f['eplx'], .02)
        far = '%.1f' % (1 / (px - tot)) if px > tot else 'no limit'; dm = np.hypot(d['pmra'] - f['pm'][0], d['pmdec'] - f['pm'][1]); nr = (e < .12) & (abs(d['parallax'] - f['plx']) < 3 * np.hypot(d['parallax_error'], .03))
        ringn = lambda s: (s & rg).sum() / area * np.pi * R * R
        say('\n%s  RA %.4f Dec %.4f  l %.3f b %.3f  | files %s' % (n, a, b, c.l.deg, c.b.deg, ' '.join(files)))
        say('  joint fit: score %.0f, %.0f stars, half-number radius %.2f +- %.2f arcmin, motion %.3f +- %.3f, %.3f +- %.3f mas/yr (l %.2f, b %.2f), extra scatter in motion %.3f mas/yr' % (f['score'], f['N'], f['a'], f['ea'], f['pm'][0], f['epm'][0], f['pm'][1], f['epm'][1], c.pm_l_cosb.value, c.pm_b.value, f['extra']))
        say('  parallax %.3f, minus the DR4 bias column (%.3f) = %.3f +- %.3f mas; with 0.02 mas systematic error: %.1f to %s kpc (1 sigma), farther than %.1f kpc (2 sigma)' % (f['plx'], bias, px, f['eplx'], 1 / (px + tot), far, 1 / (px + 2 * tot)))
        say('  stars of this motion inside %.1f arcmin: %d, expected %.1f from the ring 3-10 arcmin (%.0f%% of it covered); %d control places: mean %.1f, fullest %d' % (R, k, mu, 100 * ring, len(N), N.mean(), N.max()))
        say('  stars of other motions inside %.1f arcmin: %d, expected %.0f (ratio %.2f +- %.2f)' % (R, ko, mo, ko / mo, ko ** .5 / mo))
        say('  best-measured stars (error < 0.12) by distance from the group motion: 0-0.2 mas/yr %d, expected %.1f; 0.2-0.8 mas/yr %d, expected %.1f' % ((nr & inR & (dm < .2)).sum(), ringn(nr & (dm < .2)), (nr & inR & (dm >= .2) & (dm < .8)).sum(), ringn(nr & (dm >= .2) & (dm < .8))))
        say('  all Gaia stars, any motion, inside 0.3 arcmin: %d, expected %.0f' % ((r < .3).sum(), rg.sum() / area * np.pi * .09))
        nn = cKDTree(np.c_[x, y]).query(np.c_[x, y], 2)[0][:, 1] * 60; off = np.r_[[(d['pmra'] - f['pm'][0]) / d['pmra_error'], (d['pmdec'] - f['pm'][1]) / d['pmdec_error']]]; lone, crowded = [(P > .3) & (r < 1.2) & w_ for w_ in (nn > 3, nn <= 3)]
        say('  offset from the group motion in units of the stated error (robust; 1 = errors explain it): %d members without a neighbour inside 3 arcsec %.2f, %d others %.2f' % (lone.sum(), 1.483 * np.median(abs(off[:, lone])), crowded.sum(), 1.483 * np.median(abs(off[:, crowded]))))
        k_ = np.linspace(2, 25, 2301); vl, vb, rg_ = disk(c.l.rad, c.b.rad, k_); s_ = np.hypot(20 / 4.74047 / k_, .02); hit = abs(vl - c.pm_l_cosb.value) < s_; bestk = k_[np.argmin(abs(vl - c.pm_l_cosb.value))] if hit.any() else np.nan
        if n in ('D0748', 'Y1'): say('  if it circles the Galaxy with the disk (232 km/s, Sun at 8.2 kpc), its motion fits %.1f kpc from us (%.1f to %.1f for 20 km/s of its own), %.1f kpc from the centre; predicted motion in b %.2f mas/yr' % (bestk, k_[hit].min(), k_[hit].max(), rg_[np.argmin(abs(k_ - bestk))], vb[np.argmin(abs(k_ - bestk))]))
        s = 1.0857 * np.hypot(1 / d['phot_bp_mean_flux_over_error'], 1 / d['phot_rp_mean_flux_over_error']); col = d['bp_rp']; pure = nr & (dm < .15) & np.isfinite(col) & (s < .15); A = np.flatnonzero(pure & inR); B = np.flatnonzero(pure & (r > 2.5) & (r < 25)); od = 2 if np.ptp(g[A]) > 2 and len(A) > 9 else 1
        S = track(col[A], g[A], s[A], .06, od, rng, 12); near = like_G(B, g, A, .5); Z = np.array([track(col[z], g[z], s[z], .06, od, rng, 5) for z in (np.array([rng.choice(v) for v in near]) for _ in range(1000))])
        say('  purest stars (within 0.15 mas/yr): %d; on one BP-RP track: %.1f; 1,000 draws of outside stars, same motion and brightness: mean %.1f, best %.1f, as good %d' % (len(A), S, Z.mean(), Z.max(), (Z >= S).sum()))
        if n == 'O': z = np.flatnonzero((P > .7) & (g < 18.5)); say('  its %d members brighter than G 18.5 span BP-RP %.2f to %.2f' % (len(z), np.nanmin(col[z]), np.nanmax(col[z])))
        if n == 'Y1': z = m & (g < 19) & (col > 1.8) & (col < 2.25); say('  red giants (G < 19, BP-RP 1.8 to 2.25) of this motion inside 0.6 arcmin: %d, expected %.2f' % ((z & (r < .6)).sum(), (z & rg).sum() / area * np.pi * .36))
        L = [q for q in phot if q['group'] == n]
        if L:       # dust-free index Q = (g-r) - k (r-i); k from the extinction coefficients of Schlafly and Finkbeiner 2011
            kq = 1.826 if n in ('D0748', 'D1000') else 1.530; v = {q: np.array([float(z[q]) for z in L]) for q in ('ra', 'dec', 'g', 'r', 'i')}; px_, py_ = plane(v['ra'], v['dec'], a, b); dd, ii = cKDTree(np.c_[px_, py_]).query(np.c_[x, y], distance_upper_bound=.7 / 60)
            h = np.isfinite(dd); Q = np.full(len(x), np.nan); Q[h] = (v['g'] - v['r'] - kq * (v['r'] - v['i']))[ii[h]]; hi = 20. if n == 'X2' else 19.6; use = np.isfinite(Q) & (g > 15.5) & (g < hi); A = np.flatnonzero(use & (P > .7)); lo = g[A].min() - .3; B = np.flatnonzero(use & m & (r > 2.5) & (g > lo)); C = np.flatnonzero(use & ~m & (g > lo)); mad = lambda z: 1.483 * np.median(abs(z - np.median(z)))
            near = like_G(B if len(B) >= 25 else C, g, A, .4); Z = np.array([mad(Q[[rng.choice(v_) for v_ in near]]) for _ in range(5000)])
            say('  dust-free color index: %d members median %.3f, spread %.3f; %d outside stars of the same motion %.3f, %.3f; %d other stars %.3f, %.3f; chance that draws of %s are as tight %.3f; members and other stars differ, p = %.1g' % (len(A), np.median(Q[A]), mad(Q[A]), len(B), np.median(Q[B]), mad(Q[B]), len(C), np.median(Q[C]), mad(Q[C]), 'same-motion stars' if len(B) >= 25 else 'other stars', (Z <= mad(Q[A])).mean(), ks_2samp(Q[A], Q[C]).pvalue))
        if n == 'X2':       # Pan-STARRS1 stars, i 20 to 22, that have no Gaia motion: none of them could influence the find
            z = [q for q in csv.DictReader(v for v in open(os.path.join(HERE, 'faint_X2.csv'), encoding='utf-8') if v[0] != '#')]; px_, py_ = plane(np.array([float(q['ra']) for q in z]), np.array([float(q['dec']) for q in z]), a, b)
            h = cKDTree(np.c_[x, y][np.isfinite(d['pmra'])]).query(np.c_[px_, py_], distance_upper_bound=.8 / 60)[0]; T = cKDTree(np.c_[px_, py_][~np.isfinite(h)]); t, q = rng.uniform(0, 2 * np.pi, 5000), np.sqrt(rng.uniform(2.5 ** 2, 10.4 ** 2, 5000)); N2 = np.array([len(v) for v in T.query_ball_point(np.c_[q * np.cos(t), q * np.sin(t)], 1.)])
            say('  Pan-STARRS1 stars of i 20 to 22 without a Gaia motion inside 1 arcmin: %d; 5,000 random places: mean %.1f, fullest %d, as full %d' % (len(T.query_ball_point([0, 0], 1.)), N2.mean(), N2.max(), (N2 >= len(T.query_ball_point([0, 0], 1.))).sum()))
        ic = SkyCoord(a * u.deg, b * u.deg); jn = 'J' + ic.ra.to_string(unit='hour', sep='', pad=True, precision=2)[:6] + ic.dec.to_string(sep='', pad=True, alwayssign=True, precision=2)[:7]
        cat.append(dict(name=n, position_name=jn, ra_deg='%.4f' % a, dec_deg='%.4f' % b, l_deg='%.3f' % c.l.deg, b_deg='%.3f' % c.b.deg, pmra_masyr='%.3f' % f['pm'][0], pmra_err='%.3f' % f['epm'][0], pmdec_masyr='%.3f' % f['pm'][1], pmdec_err='%.3f' % f['epm'][1], parallax_mas='%.3f' % px, parallax_err='%.3f' % f['eplx'], half_number_radius_arcmin='%.2f' % f['a'], stars_fitted='%.0f' % f['N'], count_radius_arcmin=R, stars_inside=k, stars_expected='%.1f' % mu, fullest_of_3000_places=N.max(), fit_score='%.0f' % f['score']))
        for i in sorted(np.flatnonzero(P > .1), key=lambda i: -P[i]): mem.append([n, d['source_id'][i], '%.6f' % d['ra'][i], '%.6f' % d['dec'][i], '%.3f' % g[i], '' if np.isnan(col[i]) else '%.3f' % col[i], '%.3f' % d['pmra'][i], '%.3f' % d['pmra_error'][i], '%.3f' % d['pmdec'][i], '%.3f' % d['pmdec_error'][i], '%.3f' % d['parallax'][i], '%.3f' % d['parallax_error'][i], '%.2f' % P[i]])
        D[n] = f, (a, b)
    s = SkyCoord(*D['D0748'][1], unit='deg').separation(SkyCoord(*D['Y1'][1], unit='deg')).arcmin; say('\nD0748 and Y1: %.0f arcmin apart, motions differ by %.3f mas/yr' % (s, np.hypot(*np.subtract(D['D0748'][0]['pm'], D['Y1'][0]['pm']))))
    head = '# Copyright (c) 2026 Mars Projects LLC. '
    with open(os.path.join(HERE, 'catalog.csv'), 'w', encoding='utf-8', newline='\n') as o: o.write(head + 'Five candidate star groups; parallax with the DR4 bias column removed.\n'); w = csv.DictWriter(o, cat[0], lineterminator='\n'); w.writeheader(); w.writerows(cat)
    with open(os.path.join(HERE, 'members.csv'), 'w', encoding='utf-8', newline='\n') as o: o.write(head + 'Gaia DR4 stars with membership probability above 0.1 (place, motion, parallax; color not used).\n'); w = csv.writer(o, lineterminator='\n'); w.writerow('group source_id ra_deg dec_deg G bp_rp pmra pmra_error pmdec pmdec_error parallax_raw parallax_error probability'.split()); w.writerows(mem)


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1:])
