"""Three tables from Gaia DR4: the star's light curve, how completely Gaia recorded stars like it on each date, and the star's positions with a quasar control.

    python measure_gaia.py --store <folder of DR4 epoch photometry, repacked> --field gaia.csv --epoch ea_star.csv --quasars <folder of EPOCH_ASTROMETRY tables> --quasarlist qso.csv --out <folder>"""
import argparse, csv, glob, os, numpy as np, pandas as pd, polars as pl, pyarrow.parquet as pq
ID = 5442952410011890176; RA, DE = 159.26131424, -37.48840491; csv.field_size_limit(10**9)
p = argparse.ArgumentParser(); [p.add_argument('--' + k) for k in ('store', 'field', 'epoch', 'quasars', 'quasarlist', 'out')]; a = p.parse_args()

# 1. light curves: the star and Gaia stars of G 18.4-19.4 within 4 arcmin. MJD = 55197 + g_obs_time (barycentric, TCB)
N = pd.read_csv(a.field); N['d'] = np.hypot((N.ra - RA) * np.cos(np.radians(DE)), N.dec - DE) * 60; K = N[(N.d < 4) & N.phot_g_mean_mag.between(18.4, 19.4) & (N.source_id != ID)]
F = sorted(glob.glob(a.store + '/EpochPhotometry_*.parquet')); ids = K.source_id.tolist() + [ID]; lo, hi = min(ids), max(ids)
def rng(f):
    m = pq.ParquetFile(f).metadata; k = [i for i in range(m.num_columns) if m.schema.column(i).name == 'source_id'][0]; s = [m.row_group(i).column(k).statistics for i in range(m.num_row_groups)]; return min(x.min for x in s), max(x.max for x in s)
i, j = 0, len(F) - 1
while i < j:
    c = (i + j + 1) // 2
    if rng(F[c])[0] <= ID: i = c
    else: j = c - 1
use = [f for f in F[max(0, i - 5):i + 6] if rng(f)[1] >= lo and rng(f)[0] <= hi]; D = pl.concat([pl.scan_parquet(f).filter(pl.col('source_id').is_in(ids)).collect() for f in use]).to_pandas(); D['mjd'] = 55197 + 2700 + D.t / 864000
S = D[(D.source_id == ID) & (D.g > 0)].sort_values('mjd'); n = lambda x: np.where(x > 0, x / 1e4, np.nan); er = lambda e, x: np.where((e > 0) & (x > 0), 1.0857 * np.exp(e / 20.) * 1e-4, np.nan)
S = pd.DataFrame(dict(mjd=S.mjd, G=n(S.g), G_error=er(S.eg, S.g), BP=n(S.bp), BP_error=er(S.ebp, S.bp), RP=n(S.rp), RP_error=er(S.erp, S.rp), ccds=S.nobs)); S.round(4).to_csv(a.out + '/gaia_star.csv', index=False); print('star passes', len(S), S.mjd.min(), S.mjd.max())
Q = D[(D.source_id != ID) & (D.g > 0)].sort_values('mjd'); like = Q.source_id.nunique(); v = np.cumsum(np.r_[True, np.diff(Q.mjd) > .8]); O = []
for k in np.unique(v): q = Q[v == k]; O.append(dict(first_mjd=q.mjd.min(), last_mjd=q.mjd.max(), similar_stars=like, recorded=q.source_id.nunique(), passes_per_star=len(q) / like, passes_of_the_star=int(S.mjd.between(q.mjd.min() - .02, q.mjd.max() + .02).sum())))
O = pd.DataFrame(O); O.round(3).to_csv(a.out + '/gaia_field.csv', index=False); print('similar stars', len(K), 'with a light curve', like, 'dates', len(O), 'star passes placed', O.passes_of_the_star.sum())

# 2. positions: weighted mean of the CCD positions of each pass (the nine that Gaia used), error from their own scatter
num = lambda z: np.array([float(x) if x.strip() not in ('null', 'NaN', 'nan', '') else np.nan for x in z.strip('()[]{}"').split(',')]); boo = lambda z: np.array([x.strip().lower() == 'true' for x in z.strip('()[]{}"').split(',')])
def read(f):
    R = []
    for r in csv.DictReader(open(f)):
        y, e, u = num(r['centroid_pos_al']), num(r['centroid_pos_error_al']), boo(r['used_by_agis_al'])
        k = np.isfinite(y) & np.isfinite(e) & u[:len(y)]
        if k.sum() < 3: continue
        w = 1 / e[k]**2; m = (y[k] * w).sum() / w.sum(); s = np.sqrt(max(1, (w * (y[k] - m)**2).sum() / (k.sum() - 1)) / w.sum()); R.append((55197 + np.nanmean(num(r['obs_time_tcb'])) / 8.64e13, m, s, np.nanmean(num(r['scan_pos_angle'])), float(r['parallax_factor_al'])))
    return pd.DataFrame(sorted(R), columns=['mjd', 'along_scan_mas', 'error_mas', 'scan_angle_deg', 'parallax_factor'])
T = read(a.epoch); T.round(4).to_csv(a.out + '/gaia_positions.csv', index=False); print('passes with positions', len(T))
def fit(R, motion=True):
    t = (R.mjd - 57107) / 365.25; s, c = np.sin(np.radians(R.scan_angle_deg)), np.cos(np.radians(R.scan_angle_deg)); A = [s, c, R.parallax_factor] + ([s * t, c * t] if motion else []); A = np.array(A).T / R.error_mas.to_numpy()[:, None]; y = (R.along_scan_mas / R.error_mas).to_numpy(); q, *_ = np.linalg.lstsq(A, y, rcond=None); return q, ((y - A @ q)**2).sum()
L = pd.read_csv(a.quasarlist).drop_duplicates('source_id').set_index('source_id'); W = []
for f in sorted(sum([glob.glob(x + '/*.csv') for x in a.quasars.split(',')], [])):
    try: k = int(os.path.basename(f)[:-4])
    except ValueError: continue
    if k not in L.index or any(w['source_id'] == k for w in W): continue
    R = read(f); R = R[np.min(abs(R.mjd.to_numpy()[:, None] - T.mjd.to_numpy()[None]), 1) < 2]
    if len(R) < 10 or len(np.unique(np.round(R.mjd / 3))) < 7: continue
    q, x1 = fit(R); _, x0 = fit(R, False); W.append(dict(source_id=k, G=L.phot_g_mean_mag[k], passes=len(R), motion_ra=q[3], motion_dec=q[4], chi2_gain=x0 - x1))
W = pd.DataFrame(W); W.round(2).to_csv(a.out + '/gaia_quasars.csv', index=False); print('quasars', len(W), 'largest false motion', np.hypot(W.motion_ra, W.motion_dec).max().round(2), 'median', np.hypot(W.motion_ra, W.motion_dec).median().round(2), 'largest chi2 gain', W.chi2_gain.max())
q, x1 = fit(T); _, x0 = fit(T, False); print('star', q.round(2), x1, x0)
