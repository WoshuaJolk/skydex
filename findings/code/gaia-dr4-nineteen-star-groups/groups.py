#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""Nineteen compact star groups in Gaia DR4: this script makes every number of the entry except those of the shuffled skies (shuffled_skies.py).

usage: python3 groups.py FOLDER [FOLDER ...] [--jobs N]      folders that hold the public GaiaSource_*.parquet files named in the entry
Needs numpy, scipy, pyarrow, astropy, astropy-healpix. Reads faint_ps1.csv and faint_other.csv next to it. Writes results.txt, catalog.csv, members.csv.
Tests: joint fit; counts against the ring and against 3,000 other places; bright half predicts the faint half and the reverse; motions of isolated stars;
stars of other motions; colors against places without a crowd; faint stars of other surveys that have no Gaia motion; line-of-sight speeds.
"""
import csv, glob, os, re, sys
for _k in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
import numpy as np, pyarrow as pa, pyarrow.parquet as pq, astropy.units as u
from astropy.coordinates import SkyCoord
from astropy_healpix import HEALPix
from scipy.spatial import cKDTree
from scipy.stats import nbinom, poisson

HERE = os.path.dirname(os.path.abspath(__file__))
# starting values only (degrees, mas/yr): place, motion, size and parallax are fitted again below
START = {'S4-01': (259.17, -35.84, -2.3, -4.5), 'S4-02': (137.86, -53.26, -1.9, 1.8), 'S4-03': (101.09, -1.73, -0.6, 0.1), 'S4-04': (330.13, 55.08, -1.9, -2.4), 'S4-05': (330.56, 58.76, -2.9, -1.8),
         'S4-06': (290.16, 13.61, -2.2, -4.9), 'S4-07': (165.22, -64.07, -4.0, 1.7), 'S4-08': (288.88, 21.31, -2.1, -4.0), 'S4-10': (218.02, -61.60, -6.8, -2.7), 'S4-11': (115.65, -36.84, -0.8, 1.7),
         'S4-12': (121.44, -40.29, -1.1, 2.0), 'S4-13': (293.09, 19.81, -2.2, -4.6), 'S4-14': (292.18, 21.03, -2.0, -3.6), 'S4-15': (112.36, -24.59, -0.6, 1.2), 'S4-16': (144.42, -59.82, -2.7, 2.1),
         'S4-17': (290.87, 15.64, -2.7, -7.3), 'S4-18': (301.39, 30.90, -2.9, -5.8), 'S4-19': (310.72, 44.24, -3.0, -4.8), 'S4-20': (104.44, -10.12, -0.1, 1.2)}
# the day each group first stood on one of our own lists: 16 December (wide search by Claude), 27 December (search by Codex), 28 December (the blind search of this entry)
FIRST = {**{n: '2026-12-28' for n in START}, **{n: '2026-12-27' for n in ('S4-05', 'S4-15')}, **{n: '2026-12-16' for n in ('S4-02', 'S4-04', 'S4-07', 'S4-11', 'S4-12', 'S4-16', 'S4-19')}}
COLS = ['source_id', 'ra', 'dec', 'parallax', 'parallax_error', 'pmra', 'pmra_error', 'pmdec', 'pmdec_error', 'pmra_pmdec_corr', 'phot_g_mean_mag', 'phot_rp_mean_mag', 'bp_rp', 'phot_bp_mean_flux_over_error',
        'phot_rp_mean_flux_over_error', 'tentative_parallax_bias', 'ruwe', 'ipd_frac_multi_peak', 'radial_velocity', 'radial_velocity_error']
BASE, RMAX, RIN, ROUT = '0123456789AB', 8.0, 6.0, 20.0                # arcmin: fit inside RMAX, field stars from RIN to ROUT
SPREAD = np.array([.004, .015, .03, .05, .075, .10, .125, .15])      # allowed extra spread in motion, mas/yr


# ---------------------------------------------------------------- reading
def file_index(folders):
    d = {}
    for r in folders:
        for f in sorted(glob.glob(os.path.join(r, 'GaiaSource_*.parquet'))):
            m = re.match(r'GaiaSource_([0-9AB]+)_\d+_\d+', os.path.basename(f)); d.setdefault(m[1], {}).setdefault(os.path.basename(f), f)
    return d


def owner(p, order, idx):
    """name of the file that holds this HEALPix cell, or None"""
    s = BASE[int(p) >> (2 * order)] + ''.join(str((int(p) >> (2 * k)) & 3) for k in range(order - 1, -1, -1)); return next((s[:k] for k in range(len(s), 1, -1) if s[:k] in idx), None)


def plane(ra, dec, ra0, dec0):
    """arcmin east and north of (ra0, dec0), tangent plane"""
    r, d, r0, d0 = (np.radians(v) for v in (ra, dec, ra0, dec0)); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(r - r0); c = np.where(c > .5, c, np.nan)
    return np.degrees(np.cos(d) * np.sin(r - r0) / c) * 60, np.degrees((np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(r - r0)) / c) * 60


def back(x, y, ra0, dec0):
    s = SkyCoord(np.atleast_1d(x) / 60 * u.deg, np.atleast_1d(y) / 60 * u.deg, frame=SkyCoord(ra0 * u.deg, dec0 * u.deg).skyoffset_frame()).icrs; return s.ra.deg, s.dec.deg


def cone(ra, dec, rad, idx, order=9):
    pix = HEALPix(nside=2 ** order, order='nested', frame='icrs').cone_search_lonlat(ra * u.deg, dec * u.deg, radius=rad * u.deg); keys = sorted({k for k in (owner(p, order, idx) for p in pix) if k}); sh = 2 * (12 - order) + 35; out = []
    lo, hi = [int(p) << sh for p in pix], [(int(p) + 1) << sh for p in pix]
    for k in keys:
        for f in idx[k].values():
            pf = pq.ParquetFile(f); c = pf.schema_arrow.names.index('source_id')
            for g in range(pf.metadata.num_row_groups):
                s = pf.metadata.row_group(g).column(c).statistics
                if s is not None and s.has_min_max and not any(h > s.min and l <= s.max for l, h in zip(lo, hi)): continue
                p = pf.read_row_group(g, columns=['ra', 'dec']); x, y = plane(np.asarray(p['ra']), np.asarray(p['dec']), ra, dec); near = np.asarray(np.hypot(x, y) < rad * 60)
                if near.any(): out.append(pf.read_row_group(g, columns=COLS).filter(pa.array(near)))
    t = pa.concat_tables(out); d = {c: np.asarray(t[c].to_numpy(zero_copy_only=False), np.int64 if c == 'source_id' else float) for c in COLS}
    i = np.unique(d['source_id'], return_index=True)[1]; return {c: v[i] for c, v in d.items()}, keys


def covered(x, y, ra0, dec0, idx, order=11):
    """is this spot inside the files that were read?"""
    a, b = back(x, y, ra0, dec0); p = HEALPix(nside=2 ** order, order='nested', frame='icrs').lonlat_to_healpix(a * u.deg, b * u.deg); known = {q: owner(q, order, idx) is not None for q in np.unique(p)}; return np.array([known[q] for q in p])


def well(d, emax=.35):
    """stars with a motion good to emax mas/yr"""
    e = np.hypot(d['pmra_error'], d['pmdec_error']) / 2 ** .5; return np.isfinite(d['pmra']) & np.isfinite(d['parallax']) & (e < emax), e


# ---------------------------------------------------------------- the group: joint fit of place, size, motion and parallax against the field
class Fit:
    """group (Plummer profile on the sky; one motion, blurred by each star's own errors plus a common spread; one parallax) and field (flat on the sky; motions and parallaxes as in the ring RIN to ROUT, from the 2,500 ring stars of most similar error)"""
    def __init__(s, d, x, y, good, e, m1, m2, box=1.6, n=2500):
        r = np.hypot(x, y); q = good & (abs(d['pmra'] - m1) < box) & (abs(d['pmdec'] - m2) < box); I, F = np.flatnonzero(q & (r < RMAX)), np.flatnonzero(q & (r > RIN) & (r < ROUT)); s.I, s.m1, s.m2 = I, m1, m2
        s.X, s.Y, s.g = x[I], y[I], d['phot_g_mean_mag'][I]; s.u1, s.u2, s.w, s.s1, s.s2, s.sw = (d[k][I] for k in ('pmra', 'pmdec', 'parallax', 'pmra_error', 'pmdec_error', 'parallax_error')); s.c = d['pmra_pmdec_corr'][I] * s.s1 * s.s2; ei = e[I]
        if len(F) > 30000: F = np.random.default_rng(0).choice(F, 30000, replace=False)
        F = F[np.argsort(e[F], kind='stable')]; n = min(n, len(F)); a = np.clip(np.searchsorted(np.log(e[F]), np.log(ei)) - n // 2, 0, len(F) - n); f1, f2, fw = (d[k][F] for k in ('pmra', 'pmdec', 'parallax')); h, hp = np.maximum(.12, .5 * ei), np.maximum(.05, .5 * s.sw); bg = np.empty(len(I))
        for j in range(len(I)): z = slice(a[j], a[j] + n); bg[j] = np.exp(-.5 * (((f1[z] - s.u1[j]) ** 2 + (f2[z] - s.u2[j]) ** 2) / h[j] ** 2 + ((fw[z] - s.w[j]) / hp[j]) ** 2)).mean() / ((2 * np.pi) ** 1.5 * h[j] ** 2 * hp[j])
        s.bg = np.maximum(bg, 1e-5) / (np.pi * RMAX ** 2)

    def group(s, p):
        f, x0, y0, a, m1, m2, sp, pl = p; aa, bb = s.s1 ** 2 + sp * sp, s.s2 ** 2 + sp * sp; det = aa * bb - s.c ** 2; g1, g2 = s.u1 - m1, s.u2 - m2
        sky = (1 + ((s.X - x0) ** 2 + (s.Y - y0) ** 2) / a ** 2) ** -2 / (np.pi * a * a) / (1 - 1 / (1 + RMAX ** 2 / a ** 2))       # a is the projected half-number radius
        return sky * np.exp(-.5 * (bb * g1 * g1 - 2 * s.c * g1 * g2 + aa * g2 * g2) / det) / (2 * np.pi * det ** .5) * np.exp(-.5 * ((s.w - pl) / s.sw) ** 2) / ((2 * np.pi) ** .5 * s.sw)

    def score(s, p, use=slice(None)): return 2 * np.log(p[0] * s.group(p) / s.bg + 1 - p[0])[use].sum()          # 2 ln (likelihood with the group / field alone)

    def climb(s, p, use=None, steps=200):
        """expectation maximisation from a start; place free by 2 arcmin, motion by 0.35 mas/yr, half-number radius 0.1 to 5 arcmin"""
        f, x0, y0, a, m1, m2, sp, pl = p; use = np.ones(len(s.X), bool) if use is None else use; old = -1e9
        for k in range(steps):
            G = f * s.group((f, x0, y0, a, m1, m2, sp, pl)); P = np.where(use, G / (G + (1 - f) * s.bg), 0.); l = np.log(G + (1 - f) * s.bg)[use].sum(); N = P.sum()
            if N < 1 or (k > 15 and l - old < .002): break
            old = l; f = min(max(N / use.sum(), 1e-4), .9); t = 2 * P / (1 + ((s.X - x0) ** 2 + (s.Y - y0) ** 2) / a ** 2); x0, y0 = (t * s.X).sum() / t.sum(), (t * s.Y).sum() / t.sum(); q = np.hypot(x0, y0)
            if q > 2: x0, y0 = 2 * x0 / q, 2 * y0 / q
            a = float(np.clip(((t * ((s.X - x0) ** 2 + (s.Y - y0) ** 2)).sum() / N) ** .5, .1, 5)); aa, bb = s.s1 ** 2 + sp * sp, s.s2 ** 2 + sp * sp; det = aa * bb - s.c ** 2; i1, i2, i3 = P * bb / det, P * aa / det, -P * s.c / det
            m1, m2 = np.linalg.solve([[i1.sum(), i3.sum()], [i3.sum(), i2.sum()]], [(i1 * s.u1 + i3 * s.u2).sum(), (i3 * s.u1 + i2 * s.u2).sum()]); q = np.hypot(m1 - s.m1, m2 - s.m2)
            if q > .35: m1, m2 = s.m1 + (m1 - s.m1) * .35 / q, s.m2 + (m2 - s.m2) * .35 / q
            pl = (P / s.sw ** 2 * s.w).sum() / (P / s.sw ** 2).sum()
            if k % 4 == 3:
                z = P > 1e-3; g1, g2, L = s.u1[z] - m1, s.u2[z] - m2, []
                for v in SPREAD: aa, bb = s.s1[z] ** 2 + v * v, s.s2[z] ** 2 + v * v; det = aa * bb - s.c[z] ** 2; L.append((P[z] * (-.5 * (bb * g1 * g1 - 2 * s.c[z] * g1 * g2 + aa * g2 * g2) / det - .5 * np.log(det))).sum())
                sp = SPREAD[int(np.argmax(L))]
        p = (f, x0, y0, a, m1, m2, sp, pl); return s.score(p, use), p

    def best(s, use=None, plx=(.08, .25, .5, 1., 2.), sizes=(.5, 1.6)): return max((s.climb((.02, .01, .01, a, s.m1, s.m2, .03, w), use) for w in plx for a in sizes), key=lambda z: z[0])

    def prob(s, p): G = p[0] * s.group(p); return G / (G + (1 - p[0]) * s.bg)

    def errors(s, p):
        """one-sigma errors from the curvature of the likelihood (the spread in motion is held)"""
        st, i_ = np.array([.003, .03, .03, .04, .006, .006, 0, .01]), [0, 1, 2, 3, 4, 5, 7]; H = np.zeros((7, 7)); L = lambda q: s.score(tuple(q)) / 2
        for a, i in enumerate(i_):
            for b, j in enumerate(i_):
                if b >= a: v, w = np.zeros(8), np.zeros(8); v[i], w[j] = st[i], st[j]; q = np.array(p, float); H[a, b] = H[b, a] = -(L(q + v + w) - L(q + v - w) - L(q - v + w) + L(q - v - w)) / (4 * st[i] * st[j])
        e = np.full(8, np.nan); e[i_] = abs(np.diag(np.linalg.inv(H))) ** .5; return e


def alike(d, p, good, chi=6.):
    """stars that match the fitted motion (chi2 < 6 with their own errors and 0.03 mas/yr) and parallax (2.5 sigma)"""
    a, b, c = d['pmra_error'] ** 2 + .0009, d['pmdec_error'] ** 2 + .0009, d['pmra_pmdec_corr'] * d['pmra_error'] * d['pmdec_error']; g1, g2 = d['pmra'] - p[4], d['pmdec'] - p[5]
    return good & ((b * g1 * g1 - 2 * c * g1 * g2 + a * g2 * g2) < chi * (a * b - c * c)) & (abs(d['parallax'] - p[7]) < 2.5 * np.hypot(d['parallax_error'], .02))


# ---------------------------------------------------------------- colors: how unlike the surroundings, in units that places without a crowd can be measured in too
def unlike(c, g, s, A, B, rng, nd=150):
    """A: stars of the circle, B: stars of the same motion in the ring near it. Two numbers in sigma of draws of like brightness: distance in (color, G), and how closely the colors of A follow each other"""
    if len(A) < 8 or len(B) < 30: return None
    pool = [z if len(z) >= 12 else B[np.argsort(abs(g[B] - g[i]))[:12]] for i in A for z in [B[abs(g[B] - g[i]) < .35]]]; D = np.array([[rng.choice(z) for z in pool] for _ in range(nd)]); Q = lambda i: np.c_[c[i] / .15, g[i] / .7]; ref = Q(D[:12].ravel())
    far = lambda U, V: (((U[:, None] - V[None]) ** 2).sum(-1) ** .5).mean(); e = lambda i: 2 * far(Q(i), ref) - far(Q(i), Q(i)); z1 = np.array([e(i) for i in D[12:]])

    def close(i):
        k = c[i][:, None] - c[i][None]; w = np.exp(-.5 * ((g[i][:, None] - g[i][None]) / .6) ** 2); np.fill_diagonal(w, 0); v = s[i][:, None] ** 2 + s[i][None] ** 2 + .0064; return np.log((w * np.exp(-.5 * k * k / v) / v ** .5).sum(1) / np.maximum(w.sum(1), 1e-6) + .02).sum()
    z2 = np.array([close(i) for i in D]); return max((e(A) - z1.mean()) / z1.std(), 0), max((close(A) - z2.mean()) / z2.std(), 0)


def color_test(d, x, y, m, R, rng, places=80):
    """the group and up to 80 other places of the same field and motion that hold 8 stars or more but fewer than 0.8 of the group; colors BP-RP, and G-RP (doubled) for reddened stars"""
    r0, g, out = np.hypot(x, y), d['phot_g_mean_mag'], {}
    for name, c, s in (('BP-RP', d['bp_rp'], 1.0857 * np.hypot(1 / d['phot_bp_mean_flux_over_error'], 1 / d['phot_rp_mean_flux_over_error'])), ('G-RP', 2 * (g - d['phot_rp_mean_mag']), 2 * np.hypot(1.0857 / d['phot_rp_mean_flux_over_error'], .01))):
        q = m & np.isfinite(c) & (s < .25); T = cKDTree(np.c_[x[q], y[q]]); own = T.query_ball_point([0, 0], R, return_length=True); at = lambda a, b: (lambda r: unlike(c, g, s, np.flatnonzero(q & (r < R)), np.flatnonzero(q & (r > 1.5 * R) & (r < 7)), rng))(np.hypot(x - a, y - b)); Z = []
        for _ in range(1500):
            t, w = rng.uniform(0, 2 * np.pi, 12), np.sqrt(rng.uniform(64, 1700, 12)); X = np.c_[w * np.cos(t), w * np.sin(t)]; k = T.query_ball_point(X, R, return_length=True); i = int(np.argmax(np.where(k < .8 * own, k, -1)))
            if k[i] >= 8 and len(Z) < places: z = at(*X[i]); Z += [z] if z else []
            if len(Z) >= places: break
        out[name] = (int(own), at(0, 0), Z)
    return out


def faint_lists():
    L, n = {}, None
    for f in ('faint_ps1.csv', 'faint_other.csv'):
        for z in open(os.path.join(HERE, f), encoding='utf-8'):
            if z.startswith('# group '): _, _, n, a, b, rad, sv = z.split(None, 6); L[n] = (float(a), float(b), float(rad), sv.strip(), [])
            elif z[0] not in '#x': L[n][4].append([float(v) for v in z.split(',')])
    return L


# ---------------------------------------------------------------- one group
def work(job):
    n, folders = job; idx = file_index(folders); ra, dec, m1, m2 = START[n]; seed = int(n[-2:]); rng = np.random.default_rng([20261228, seed]); d, files = cone(ra, dec, 1.0, idx); x, y = plane(d['ra'], d['dec'], ra, dec); good, e = well(d); L, row = [], {}
    say = lambda *a: L.append(' '.join(str(z) for z in a)); F = Fit(d, x, y, good, e, m1, m2); sc, p = F.best(); a, b = back(p[1], p[2], ra, dec); a, b = float(a[0]), float(b[0])      # second fit from the first one's place and motion
    x, y = plane(d['ra'], d['dec'], a, b); F = Fit(d, x, y, good, e, p[4], p[5]); sc, p = F.best(); er = F.errors(p); P = np.zeros(len(x)); P[F.I] = F.prob(p); a, b = (float(v[0]) for v in back(p[1], p[2], a, b)); x, y = plane(d['ra'], d['dec'], a, b); r, g = np.hypot(x, y), d['phot_g_mean_mag']
    c = SkyCoord(a * u.deg, b * u.deg, pm_ra_cosdec=p[4] * u.mas / u.yr, pm_dec=p[5] * u.mas / u.yr).galactic; R = float(np.array([.7, 1., 1.5])[np.argmin(abs(np.array([.7, 1., 1.5]) - 1.4 * p[3]))]); m = alike(d, p, good); r1 = max(4., 2 * R)
    t, q = rng.uniform(0, 2 * np.pi, 20000), np.sqrt(rng.uniform(r1 ** 2, 144, 20000)); part = covered(q * np.cos(t), q * np.sin(t), a, b, idx).mean(); area = np.pi * (144 - r1 ** 2) * part; ring = (r > r1) & (r < 12); ex = lambda s: (s & ring).sum() / area * np.pi * R * R; inR = r < R; k, mu = int((m & inR).sum()), ex(m)
    t, q = rng.uniform(0, 2 * np.pi, 12000), np.sqrt(rng.uniform((6 + R) ** 2, 900, 12000)); cx, cy = q * np.cos(t), q * np.sin(t); ok = covered(cx, cy, a, b, idx)
    for s1, s2 in ((R, 0), (-R, 0), (0, R), (0, -R)): ok &= covered(cx + s1, cy + s2, a, b, idx)
    cx, cy = cx[ok][:3000], cy[ok][:3000]; N = cKDTree(np.c_[x[m], y[m]]).query_ball_point(np.c_[cx, cy], R, return_length=True)
    M = P > .5; w = P[M] / d['parallax_error'][M] ** 2; bi = d['tentative_parallax_bias'][M]; fin = np.isfinite(bi); bias = (w[fin] * bi[fin]).sum() / w[fin].sum(); px = p[7] - bias; tot = np.hypot(er[7], .02); far = '%.1f' % (1 / (px - tot)) if px > tot else None
    say('\n%s  RA %.4f Dec %.4f  l %.3f b %.3f  | files %s' % (n, a, b, c.l.deg, c.b.deg, ' '.join(files)))
    say('  joint fit: score %.0f, %.0f stars, half-number radius %.2f +- %.2f arcmin, motion %.3f +- %.3f, %.3f +- %.3f mas/yr, extra spread in motion %.3f mas/yr' % (sc, P.sum(), p[3], er[3], p[4], er[4], p[5], er[5], p[6]))
    say('  parallax %.3f, minus the DR4 bias column (%.3f) = %.3f +- %.3f mas; with 0.02 mas systematic error %.1f to %s kpc (1 sigma), farther than %.1f kpc (2 sigma)' % (p[7], bias, px, er[7], 1 / (px + tot), far or 'no limit', 1 / (px + 2 * tot)))
    say('  stars of this motion inside %.1f arcmin: %d, expected %.1f from the ring to 12 arcmin (%.0f%% of it covered), chance %.0e; %d other places within 30 arcmin: mean %.1f, fullest %d' % (R, k, mu, 100 * part, poisson.sf(k - 1, mu), len(N), N.mean(), N.max()))
    med = np.median(F.g[F.prob(p) > .5]); half = []
    for s1, s2 in ((F.g <= med, g > med), (F.g > med, g <= med)): q_ = F.best(s1)[1]; z = alike(d, q_[:7] + (p[7],), good) & s2; X = np.hypot(x - q_[1], y - q_[2]); j, v = int((z & (X < R)).sum()), (z & (X > r1) & (X < 12)).sum() / area * np.pi * R * R; half += [j, v, poisson.sf(j - 1, max(v, .05))]
    say('  place and motion from the stars brighter than G %.1f alone: %d fainter stars there, expected %.1f (chance %.0e); from the fainter alone: %d brighter, expected %.1f (%.0e)' % (med, *half))
    z = well(d, .15)[0] & (abs(d['parallax'] - p[7]) < 3 * np.hypot(d['parallax_error'], .03)); dm = np.hypot(d['pmra'] - p[4], d['pmdec'] - p[5]); say('  best-measured stars (error < 0.15) within 0.15 mas/yr of the group motion: %d, expected %.1f; 0.3 to 0.8 mas/yr from it: %d, expected %.1f' % ((z & inR & (dm < .15)).sum(), ex(z & (dm < .15)), (z & inR & (dm > .3) & (dm < .8)).sum(), ex(z & (dm > .3) & (dm < .8))))
    q = np.flatnonzero(r < 9); nn = cKDTree(np.c_[x[q], y[q]]).query(np.c_[x[q], y[q]], 2)[0][:, 1] * 60; i = q[(nn > 2.5) & (d['ruwe'][q] < 1.2) & (d['ipd_frac_multi_peak'][q] <= 2) & M[q] & (e[q] < .15) & (g[q] > 13)]
    s1, s2 = np.hypot(d['pmra_error'][i], .02), np.hypot(d['pmdec_error'][i], .02); w = 1 / (e[i] ** 2 + .0004); z = np.r_[(d['pmra'][i] - (w * d['pmra'][i]).sum() / w.sum()) / s1, (d['pmdec'][i] - (w * d['pmdec'][i]).sum() / w.sum()) / s2]; iso = ((z ** 2).sum() / (len(z) - 2)) ** .5; say('  %d isolated likely members scatter about one motion by %.2f times their errors (1 = the errors explain it)' % (len(i), iso))
    o = good & ~m; ko, mo = int((o & inR).sum()), ex(o); say('  stars of other motions inside %.1f arcmin: %d, expected %.0f (ratio %.2f +- %.2f)' % (R, ko, mo, ko / mo, ko ** .5 / mo))
    s = np.flatnonzero(M & np.isfinite(d['radial_velocity'])); s = s[np.argsort(g[s])]; say('  Gaia speeds of likely members (km/s):', ', '.join('%.0f +- %.0f (G %.1f)' % (d['radial_velocity'][j], d['radial_velocity_error'][j], g[j]) for j in s) or 'none')
    fl = FAINT.get(n)
    if fl:
        v = np.array(fl[4]); u1, u2 = plane(*back(v[:, 0], v[:, 1], fl[0], fl[1]), a, b); mv = np.isfinite(d['pmra']) & (r < 9); free = cKDTree(np.c_[x[mv], y[mv]]).query(np.c_[u1, u2])[0] > .8 / 60; X, T = np.c_[u1, u2][free], cKDTree(np.c_[u1, u2][free]); cen = plane(np.array([fl[0]]), np.array([fl[1]]), a, b); j = T.query_ball_point([0, 0], R, return_length=True); C = []
        while len(C) < 5000: t, q = rng.uniform(0, 2 * np.pi, 20000), (fl[2] - R) * np.sqrt(rng.uniform(0, 1, 20000)); w = np.c_[q * np.cos(t) + cen[0], q * np.sin(t) + cen[1]]; C += list(w[np.hypot(*w.T) > (2 * R if fl[2] > 3 * R else 1.5 * R)])
        N2 = T.query_ball_point(np.array(C[:5000]), R, return_length=True); av, va = N2.mean(), N2.var(); pf = float(poisson.sf(j - 1, av) if va <= av else nbinom.sf(j - 1, av ** 2 / (va - av), av / va)); row['faint'] = pf; say('  %s stars without a Gaia motion inside %.1f arcmin: %d; 5,000 other circles: mean %.1f, spread %.1f; chance %.3f' % (fl[3], R, j, av, va ** .5, pf))
    row.update(name=n, a=a, b=b, l=c.l.deg, bb=c.b.deg, p=p, er=er, px=px, tot=tot, far=far, R=R, k=k, mu=mu, full=int(N.max()), sc=sc, N=P.sum(), iso=iso, ratio=ko / mo, files=files, half=half); row['col'] = color_test(d, x, y, m, R, np.random.default_rng([7, seed]))
    fmt = lambda v, f: '' if not np.isfinite(v) else f % v
    row['mem'] = [[n, d['source_id'][j], '%.6f' % d['ra'][j], '%.6f' % d['dec'][j], '%.3f' % g[j], fmt(d['bp_rp'][j], '%.3f')] + ['%.3f' % d[q][j] for q in ('pmra', 'pmra_error', 'pmdec', 'pmdec_error', 'parallax', 'parallax_error')] + [fmt(d['radial_velocity'][j], '%.1f'), fmt(d['radial_velocity_error'][j], '%.1f'), '%.2f' % P[j]] for j in sorted(np.flatnonzero(P > .2), key=lambda j: -P[j])]
    return row, L


FAINT = faint_lists() if os.path.exists(os.path.join(HERE, 'faint_ps1.csv')) else {}


def main(folders, jobs=1):
    from multiprocessing import Pool; log = open(os.path.join(HERE, 'results.txt'), 'w', encoding='utf-8', newline='\n'); R = []

    def say(*a): s = ' '.join(str(z) for z in a); print(s, flush=True); log.write(s + '\n')
    with Pool(jobs) as pool:
        for row, L in pool.imap(work, [(n, folders) for n in START]): R.append(row); [say(z) for z in L]
    say('\nColors against brightness. For each group and for other places of its field with fewer stars of the same motion: how unlike the ring around it (sigma of draws of like brightness), and how closely the stars follow each other'); allz = {c: np.sort([np.hypot(*z) for r in R for z in r['col'][c][2]]) for c in ('BP-RP', 'G-RP')}
    for c in allz: say('  %s: %d places without a crowd; half of them below %.1f, 95%% below %.1f' % (c, len(allz[c]), *np.percentile(allz[c], [50, 95])))
    for r in R:
        o, ps = [], []
        for c in allz:
            k, z, _ = r['col'][c]
            if z is None: o.append('%s: too few stars (%d)' % (c, k)); continue
            q = (1 + (allz[c] >= np.hypot(*z)).sum()) / (1 + len(allz[c])); ps.append(q); o.append('%s, %d stars: %.1f and %.1f sigma, as unlike in %.4f of the places' % (c, k, *z, q))
        r['pc'] = min(1., len(ps) * min(ps)) if ps else np.nan; say('  %s  %s  | chance, both tries counted: %.3f' % (r['name'], '; '.join(o), r['pc']))
    pc = np.array([r['pc'] for r in R]); fp = np.array([r.get('faint', np.nan) for r in R]); say('\nSummary: scores %.0f to %.0f; stars %d to %d; expected %.1f to %.1f; groups whose fullest other place holds as many: %d; colors speak for the group (5%% or less) in %d of %d; faint stars of another survey (2%% or less) in %d of %d' % (min(r['sc'] for r in R), max(r['sc'] for r in R), min(r['k'] for r in R), max(r['k'] for r in R), min(r['mu'] for r in R), max(r['mu'] for r in R), sum(r['full'] >= r['k'] for r in R), (pc <= .05).sum(), np.isfinite(pc).sum(), (fp <= .02).sum(), np.isfinite(fp).sum()))
    h = [z for r in R for z in (r['half'][2], r['half'][5])]; say('Halves: largest chance of any half %.2g' % max(h)); say('Gaia files read:', ' '.join(sorted({f for r in R for f in r['files']}))); head = '# Copyright (c) 2026 Mars Projects LLC. '
    with open(os.path.join(HERE, 'catalog.csv'), 'w', encoding='utf-8', newline='\n') as o:
        o.write(head + 'Nineteen candidate star groups; parallax with the DR4 bias column removed; distances 1 sigma with 0.02 mas systematic error.\n'); w = csv.writer(o, lineterminator='\n'); w.writerow('name ra_deg dec_deg l_deg b_deg pmra_masyr pmra_err pmdec_masyr pmdec_err parallax_mas parallax_err distance_min_kpc distance_max_kpc half_number_radius_arcmin stars_fitted count_radius_arcmin stars_inside stars_expected fullest_of_3000_places fit_score isolated_scatter other_motions_ratio color_chance faint_star_chance first_on_our_lists'.split())
        for r in R: p, er = r['p'], r['er']; w.writerow([r['name'], '%.4f' % r['a'], '%.4f' % r['b'], '%.3f' % r['l'], '%.3f' % r['bb'], '%.3f' % p[4], '%.3f' % er[4], '%.3f' % p[5], '%.3f' % er[5], '%.3f' % r['px'], '%.3f' % er[7], '%.1f' % (1 / (r['px'] + r['tot'])), r['far'] or '', '%.2f' % p[3], '%.0f' % r['N'], r['R'], r['k'], '%.1f' % r['mu'], r['full'], '%.0f' % r['sc'], '%.2f' % r['iso'], '%.2f' % r['ratio'], '%.3f' % r['pc'], '%.3f' % r['faint'] if 'faint' in r else '', FIRST[r['name']]])
    with open(os.path.join(HERE, 'members.csv'), 'w', encoding='utf-8', newline='\n') as o: o.write(head + 'Gaia DR4 stars with membership probability above 0.2 (from place, motion and parallax; color not used). Parallaxes as published.\n'); w = csv.writer(o, lineterminator='\n'); w.writerow('group source_id ra_deg dec_deg G bp_rp pmra pmra_error pmdec pmdec_error parallax parallax_error radial_velocity radial_velocity_error probability'.split()); [w.writerows(r['mem']) for r in R]


if __name__ == '__main__':
    A = sys.argv[1:]; J = int(A.pop(A.index('--jobs') + 1)) if '--jobs' in A else 1; A = [a for a in A if a != '--jobs']
    if not A: sys.exit(__doc__)
    main(A, J)
