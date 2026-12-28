# Copyright (c) 2026 Mars Projects LLC.
"""Recounts every group of catalog.csv from the public Gaia DR4 GaiaSource parquet files alone.
usage: python recount.py FOLDER [FOLDER ...] [--procs N] [--table catalog.csv] ; the folders hold GaiaSource_*.parquet (only the files round the groups are needed)
For each group: stars of its motion and parallax inside its circle, and the number expected there from the same motion 5 to 9.3 arcmin away, scaled by stars of other motions (same parallax) here over there; then the same with the brighter and the fainter half apart.
A star counts if G < 20.5, RUWE <= 1.4 or not given, astrometry not flagged, motion within chi square 7.378 (2 degrees, errors times 1.1, 0.03 mas/yr added) and parallax within 2.5 sigma (0.0245 mas added)."""
import csv, glob, math, os, sys
from multiprocessing import Pool
import numpy as np, pyarrow.parquet as pq
from scipy.spatial import cKDTree
COL = ['source_id', 'ra', 'dec', 'phot_g_mean_mag', 'pmra', 'pmra_error', 'pmdec', 'pmdec_error', 'pmra_pmdec_corr', 'parallax', 'parallax_error', 'ruwe', 'unreliable_astrometry']; OUT, IN = 9.3, 5.
def vec(ra, de): a, d = np.radians(ra), np.radians(de); return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)
def table(f): return list(csv.DictReader(x for x in open(f, encoding='utf-8') if not x.startswith(('#', '"#'))))
def one(job):
    f, P = job; T = cKDTree(P); got = []; Q = pq.ParquetFile(f)
    for g in range(Q.metadata.num_row_groups):
        t = Q.read_row_group(g, columns=['ra', 'dec'], use_threads=False); v = vec(t['ra'].to_numpy(), t['dec'].to_numpy()); d, i = T.query(v, distance_upper_bound=2 * math.sin(math.radians(OUT / 60) / 2)); k = np.flatnonzero(np.isfinite(d))
        if len(k): r = Q.read_row_group(g, columns=COL, use_threads=False).take(k).to_pandas(); got.append(r)
    return got
if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n'); a = sys.argv[1:]; opt = lambda n, d: a[a.index(n) + 1] if n in a else d; procs = int(opt('--procs', 1)); C = table(opt('--table', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalog.csv'))); fold = [x for i, x in enumerate(a) if not x.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]; F = sorted(x for d in fold for x in glob.glob(os.path.join(d, 'GaiaSource_*.parquet'))); P = vec(np.array([float(c['ra_deg']) for c in C]), np.array([float(c['dec_deg']) for c in C])); import pandas as pd
    with Pool(procs) as p: R = pd.concat([x for y in p.imap_unordered(one, [(f, P) for f in F]) for x in y]).drop_duplicates('source_id')
    V = vec(R.ra.values, R.dec.values); T = cKDTree(V); r = {k: R[k].to_numpy(float) for k in COL if k != 'unreliable_astrometry'}; bad = R.unreliable_astrometry.fillna(False).to_numpy(bool); base = np.isfinite(r['pmra']) & (r['phot_g_mean_mag'] < 20.5) & ~(r['ruwe'] > 1.4) & ~bad & (r['parallax'] + .035 < .6 + 3 * r['parallax_error']) & (r['parallax'] + .035 > -5 * r['parallax_error']); A, B = 1.21 * r['pmra_error'] ** 2 + .0009, 1.21 * r['pmdec_error'] ** 2 + .0009; X = 1.21 * np.nan_to_num(r['pmra_pmdec_corr']) * r['pmra_error'] * r['pmdec_error']; print('name stars expected log10(chance) | catalog stars expected | brighter half, fainter half: stars / expected'); diff = []
    for c, q in zip(C, P):
        j = np.array(T.query_ball_point(q, 2 * math.sin(math.radians(OUT / 60) / 2)), int)
        if len(j) < 30: print(c['name'], 'not in these files'); continue
        s = np.degrees(2 * np.arcsin(np.linalg.norm(V[j] - q, axis=1) / 2)) * 60; u, v = r['pmra'][j] - float(c['pmra']), r['pmdec'][j] - float(c['pmdec']); chi = (B[j] * u * u - 2 * X[j] * u * v + A[j] * v * v) / (A[j] * B[j] - X[j] ** 2); pk = (r['parallax'][j] - float(c['parallax_raw'])) ** 2 < 6.25 * (r['parallax_error'][j] ** 2 + .0006); g = base[j] & pk & (chi < 7.378); st = base[j] & pk & (chi > 16); R0 = float(c['circle_arcmin']); ring = s > IN; w = OUT ** 2 - IN ** 2; rs = max(R0, 1.5); scale = ((st & (s < rs)).sum() + 1) / ((st & ring).sum() * rs ** 2 / w + 1); m = r['phot_g_mean_mag'][j]
        def cnt(k): return int((g & k & (s < R0)).sum()), ((g & k & ring).sum() + .5) * R0 ** 2 / w * scale
        n, e = cnt(np.ones(len(j), bool)); med = np.median(m[g & (s < R0)]) if n else 19; h = [cnt(m < med), cnt(m >= med)]; lp = -e / math.log(10) + n * math.log10(e) - math.lgamma(n + 1) / math.log(10); diff.append(n - int(c['stars_in_circle'])); print('%s %d %.1f %.0f | %s %s | %d / %.1f, %d / %.1f' % (c['name'], n, e, lp, c['stars_in_circle'], c['field_expected'], *h[0], *h[1]))
    print('groups recounted %d; difference to the catalog: mean %.2f stars, largest %d' % (len(diff), np.mean(diff), np.abs(diff).max()))
