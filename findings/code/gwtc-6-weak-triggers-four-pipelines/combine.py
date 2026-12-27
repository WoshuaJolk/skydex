"""Combine the four LVK search pipelines for triggers below the GWTC threshold.

usage: combine.py <O4a table.hdf5> <O4b table.hdf5> <O4c table.hdf5> <injections.parquet> <output folder> [raw]
The tables are the LVK candidate releases for GWTC-4.1, 5.0 and 6.0. injections.parquet comes from read_injections.py.
'raw' uses GstLAL's listed network SNR instead of the sum over detectors (shows the size of that trap).

Two classes: S = LVK's simulated signals weighted to a black hole population, U = the real list. Both follow the same rule:
FAR below 2 per day in at least one pipeline and no p_astro of 0.5 or more. U is mostly noise with a few real mergers, so
expected real mergers among the best k = N * (share of S scoring at least as high as the k-th trigger), N = real mergers in the list.
Every trigger and every simulated signal is scored by models that saw nothing from the same 10-day block.
"""
import sys, warnings
import h5py, numpy as np, pandas as pd
from astropy.cosmology import Planck18
from sklearn.ensemble import ExtraTreesClassifier, GradientBoostingRegressor, HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings('ignore')
PIPES = ['cwb', 'gstlal', 'mbta', 'pycbc']; BLOCK = 10 * 86400.; RUNS = ('O4a', 'O4b', 'O4c')
N_LVK = dict(O4a=.022 * 1316, O4b=32., O4c=29.)      # LVK's own estimates (GWTC-5.0 paper with its Appendix A, GWTC-6.0 paper)

def read_table(path):
    f = h5py.File(path, 'r'); s = f['search_summary'][:]
    out = pd.DataFrame(dict(name=[x.decode() for x in s['gw_name']], superevent=[x.decode() for x in s['superevent_id']], t=s['gps_time'].astype(float), dq=[x.decode() for x in s['dq_status']])).set_index('name')
    for key in f:
        p = key.lower()
        if p not in PIPES: continue
        t = f[key][:]; g = lambda c: t[c].astype(float)
        d = pd.DataFrame(dict(name=[x.decode() for x in t['gw_name']], far=g('combined_far') * 86400, snr=g('snr'), mc=g('mchirp'), p=g('p_Astro'), H=g('snr_H1'), L=g('snr_L1'), V=g('snr_V1')))
        if p != 'cwb': d['chi'] = (g('mass1') * g('spin1z') + g('mass2') * g('spin2z')) / (g('mass1') + g('mass2')); d['q'] = np.minimum(g('mass1'), g('mass2')) / np.maximum(g('mass1'), g('mass2'))
        d = d.sort_values('far').drop_duplicates('name').set_index('name')
        for c in d: out[f'{p}_{c}'] = d[c]
    return out.reset_index()

def population(q, share=(.393, .548, .059)):
    """weight = population density / draw density: power law + peaks at 10 and 34 solar masses (shares fitted to clear O4a+O4b events), low spins, rate rising as (1+z)^3"""
    m1, m2, z = q.m1.values, q.m2.values, q.z.values
    g = lambda mu, s: np.exp(-.5 * ((m1 - mu) / s)**2) / (s * np.sqrt(2 * np.pi))
    pm = share[0] * 2.5 / (5**-2.5 - 200**-2.5) * m1**-3.5 + share[1] * g(10, 1.5) + share[2] * g(34, 6)
    pq = 2.2 * m2**1.2 / (m1**2.2 - 3.5**2.2).clip(1e-9)
    zz = np.linspace(0, 5, 4000); dv = Planck18.differential_comoving_volume(zz).value * (1 + zz)**2; dv /= dv.sum() * (zz[1] - zz[0])
    a = lambda x: np.exp(-.5 * ((x - .1) / .25)**2); norm = np.trapezoid(a(np.linspace(0, 1, 2001)), np.linspace(0, 1, 2001))
    ps = a(q.a1.values) * a(q.a2.values) / norm**2 * (np.sqrt(1 - q.c1**2) * np.sqrt(1 - q.c2**2) / 4).values
    return np.where((m1 >= 5) & (m1 <= 200) & (m2 >= 3.5), q.w.values * pm * pq * np.interp(z, zz, dv) * ps / np.exp(q.lnp_m + q.lnp_z + q.lnp_s).values, 0.)

def features(d, raw):
    X = pd.DataFrame(index=d.index); r = lambda x, h: (x.astype(float) / h).round() * h      # coarse steps: the two files round differently and trees can read that
    for p in PIPES:
        ok = d[p + '_far'].notna(); X[p + '_f'] = np.log10(2 / d[p + '_far'].clip(1e-9))
        net = d[p + '_snr'] if raw else np.sqrt(sum(d[f'{p}_{x}'].astype(float).fillna(0)**2 for x in 'HLV')); X[p + '_r'] = net.astype(float).round(2).where(ok)
    for p in PIPES[1:]:
        X[p + '_m'] = r(np.log(d[p + '_mc'].astype(float)), .1); X[p + '_c'] = r(d[p + '_chi'], .25); X[p + '_q'] = r(np.log(d[p + '_q'].astype(float)), .5)
        h, l = d[p + '_H'].astype(float), d[p + '_L'].astype(float); X[p + '_b'] = r(np.minimum(h, l) / np.maximum(h, l), .1).where((h > 0) & (l > 0))
    X['n'] = X[[p + '_f' for p in PIPES]].notna().sum(axis=1); m = X[[p + '_m' for p in PIPES[1:]]]
    X['dm'] = (m.max(axis=1) - m.min(axis=1)).where(m.notna().sum(axis=1) > 1); X['mm'] = m.median(axis=1)
    return X.astype(float)

def linear(X):
    Z = pd.DataFrame(index=X.index); m = X.mm.fillna(np.log(25)); Z['m'] = m; Z['dm'] = X.dm.fillna(0).clip(0, 1)
    for p in PIPES: Z[p] = X[p + '_f'].notna() * 1.; Z[p + 'f'] = X[p + '_f'].fillna(0).clip(0, 4); Z[p + 'f2'] = Z[p + 'f']**2; Z[p + 'r'] = (X[p + '_r'] - 8).fillna(0).clip(-3, 4)
    for a in (12, 25, 50, 90): Z[f'm{a}'] = np.maximum(m - np.log(a), 0)
    for j in (2, 3, 4): Z[f'n{j}'] = (X.n >= j) * 1.
    for p in PIPES[1:]: Z[p + 'c'] = X[p + '_c'].fillna(0); Z[p + 'c2'] = Z[p + 'c']**2; Z[p + 'q'] = X[p + '_q'].fillna(0).clip(-3, 0)
    return Z

def fit_score(kind, XS, w, XU, targets):
    X = pd.concat([XS, XU], ignore_index=True); y = np.r_[np.ones(len(XS)), np.zeros(len(XU))]; ww = np.r_[w / w.sum() * len(XU), np.ones(len(XU))]
    if kind == 'forest':
        m = ExtraTreesClassifier(400, min_samples_leaf=8, max_features=.5, random_state=0, min_weight_fraction_leaf=.002, n_jobs=1).fit(X.fillna(-9), y, ww)
        return [(lambda p: np.log((p + 1e-3) / (1 - p + 1e-3)))(m.predict_proba(t.fillna(-9))[:, 1]) for t in targets]
    if kind == 'boosted':
        m = [HistGradientBoostingClassifier(max_iter=200, max_depth=3, learning_rate=.04, min_samples_leaf=30, l2_regularization=10, max_features=.5, random_state=j).fit(X, y, ww) for j in range(3)]
        return [np.mean([z.decision_function(t) for z in m], 0) for t in targets]
    m = make_pipeline(StandardScaler(), LogisticRegression(C=.1, max_iter=4000)).fit(linear(X), y, logisticregression__sample_weight=ww)
    return [m.decision_function(linear(t)) for t in targets]

def held_out(S, U, w, raw, seeds=(1, 2)):
    XS, XU = features(S, raw), features(U, raw); bs, bu = (S.t // BLOCK).astype(int).values, (U.t // BLOCK).astype(int).values; ids = np.unique(np.r_[bs, bu]); R = {}
    for kind in ('forest', 'boosted', 'logistic'):
        A, B = np.zeros(len(S)), np.zeros(len(U))
        for sd in seeds:
            fold = dict(zip(ids, np.random.default_rng(sd).permutation(len(ids)) % 6)); a = np.array([fold[x] for x in bs]); b = np.array([fold[x] for x in bu])
            for j in range(6): p, q = fit_score(kind, XS[a != j], w[a != j], XU[b != j], [XS[a == j], XU[b == j]]); A[a == j] += p / len(seeds); B[b == j] += q / len(seeds)
        R[kind] = (A, B)
    R['mean of 3'] = tuple(np.mean([(v[i] - np.median(v[1])) / v[1].std() for v in R.values()], 0) for i in (0, 1))
    return R, bs, bu, ids

def share(a, w, b, k): return w[a >= np.sort(b)[::-1][k - 1]].sum() / w.sum()

def prepare(tables, injections):
    """L = the three tables, I = simulated signals, U = real triggers below threshold, S = simulated signals under the same rule"""
    L = dict(zip(RUNS, map(read_table, tables)))
    I = pd.read_parquet(injections); I = I.rename(columns={f'{p}_snr{x}': f'{p}_{x}' for p in PIPES for x in 'HLV'}).rename(columns={'chi': 'chi_true'})
    for p in PIPES:                                    # not found = FAR of 2 per day or more
        for X in (I, *L.values()): X.loc[~(X[p + '_far'] < 2), [c for c in X if c.startswith(p + '_')]] = np.nan
    I['pw'] = population(I)
    logit = lambda p: np.log(p.clip(1e-4, 1 - 1e-4) / (1 - p.clip(1e-4, 1 - 1e-4))); XP = lambda d: np.c_[np.log10(d.pycbc_far.clip(1e-9)), np.log(d.pycbc_mc)]
    tr = pd.concat([L['O4a'], L['O4b']]); tr = tr[tr.pycbc_far.notna()]     # PyCBC's p_astro is not in the injection file: learned from O4a+O4b
    sm = GradientBoostingRegressor(n_estimators=200, max_leaf_nodes=8, min_samples_leaf=15, learning_rate=.05, subsample=.7, random_state=1).fit(XP(tr), logit(tr.pycbc_p))
    k = I.pycbc_far.notna(); I['pycbc_p'] = np.nan; I.loc[k, 'pycbc_p'] = 1 / (1 + np.exp(-sm.predict(XP(I[k])))); P4 = [p + '_p' for p in PIPES]; F4 = [p + '_far' for p in PIPES]
    for X in (I, *L.values()): X['pmax'] = X[P4].max(axis=1); X['psum'] = X[P4].sum(axis=1); X['lfar'] = np.log10(2 / X[F4]).fillna(0).sum(axis=1); X['bestfar'] = X[F4].min(axis=1); X['n'] = X[F4].notna().sum(axis=1)
    U = pd.concat([L[r][(L[r].pmax < .5) & (L[r].dq != 'DQ_veto')].assign(run=r) for r in RUNS], ignore_index=True); S = I[(I.pmax < .5) & (I.pw > 0)].reset_index(drop=True)
    return L, I, U, S, lambda d: 1 / (1 + np.exp(-sm.predict(XP(d))))

if __name__ == '__main__':
    raw = 'raw' in sys.argv[6:]; out = sys.argv[5]; print('GstLAL network SNR:', 'as listed' if raw else 'sum over detectors')
    L, I, U, S, _ = prepare(sys.argv[1:4], sys.argv[4])
    for r in RUNS: u = U[U.run == r]; print(r, len(u), 'triggers, by number of pipelines', u.n.value_counts().sort_index().to_dict(), '; two or more: %.3f' % (u.n >= 2).mean())
    # 1. O4c alone
    s, u = S[S.run == 'O4c'].reset_index(drop=True), U[U.run == 'O4c'].reset_index(drop=True); w = s.pw.values / s.pw.sum(); R, bs, bu, ids = held_out(s, u, w, raw)
    R.update({'highest p_astro': (s.pmax.values, u.pmax.values), 'sum of p_astro': (s.psum.values, u.psum.values), 'sum of log(1/FAR)': (s.lfar.values, u.lfar.values)}); rng = np.random.default_rng(3); boot = {(m, f): [] for m in R for f in (.01, .03, .1)}
    for _ in range(400):
        c = np.bincount(rng.integers(0, len(ids), len(ids)), minlength=len(ids)); c = dict(zip(ids, c)); cs = np.array([c[x] for x in bs]); cu = np.repeat(np.arange(len(u)), [c[x] for x in bu])
        for (m, f), v in boot.items(): v.append(share(R[m][0], w * cs, R[m][1][cu], max(1, round(f * len(cu)))))
    print('\nO4c alone: share of simulated weak signals in the best 13 (top 1%), 90% range over resampled 10-day blocks; best 40; best 132')
    for m, (a, b) in R.items(): print(f'  {m:18s} {share(a, w, b, 13):.3f} ({np.quantile(boot[m, .01], .05):.3f}-{np.quantile(boot[m, .01], .95):.3f})  {share(a, w, b, 40):.3f}  {share(a, w, b, 132):.3f}   expected real among 13 if 29 real: {29 * share(a, w, b, 13):.1f}')
    for base in ('highest p_astro', 'sum of p_astro', 'sum of log(1/FAR)'):
        for m in ('forest', 'boosted', 'logistic', 'mean of 3', 'sum of log(1/FAR)'):
            line = []
            for f, k in ((.01, 13), (.03, 40), (.1, 132)): r = np.array(boot[m, f]) / np.maximum(np.array(boot[base, f]), 1e-9); line.append(f'best {k}: {share(R[m][0], w, R[m][1], k) / share(R[base][0], w, R[base][1], k):.2f} ({np.quantile(r, .05):.2f}-{np.quantile(r, .95):.2f})')
            if m != base: print(f'  {m} divided by {base} (90% range):', '; '.join(line))
    T = u[['name', 'superevent', 't', 'n', 'pmax', 'bestfar']].copy()
    for m, (a, b) in R.items(): o = np.argsort(a); cw = np.cumsum(w[o][::-1])[::-1]; i = np.searchsorted(a[o], b, 'left'); T['share_' + m.split(' of ')[-1].replace(' ', '_').replace('log(1/FAR)', 'logfar') if m != 'mean of 3' else 'share_mean'] = np.append(cw, 0)[i]
    T.round(5).to_csv(f'{out}/o4c_alone{"_raw" if raw else ""}.csv', index=False)
    # leak test: clear real events (catalogued, FAR below 1 per year) against simulated ones under the same cut should be hard to tell apart (AUC near 0.5)
    A = pd.concat([L[r][(L[r].bestfar * 365.25 < 1) & (L[r].pmax >= .5) & (L[r].dq != 'DQ_veto')] for r in RUNS], ignore_index=True); B = I[(I.bestfar * 365.25 < 1) & (I.pmax >= .5) & (I.pw > 0)].sample(6000, weights='pw', replace=True, random_state=1).reset_index(drop=True)
    R3, *_ = held_out(B, A, np.ones(len(B)), raw, seeds=(1,)); from sklearn.metrics import roc_auc_score
    print('\nLeak test,', len(A), 'clear events, AUC:', {m: round(roc_auc_score(np.r_[np.ones(len(B)), np.zeros(len(A))], np.r_[a, b]), 2) for m, (a, b) in R3.items()})
    # 2. all three runs together
    v = np.zeros(len(S))
    for r in RUNS: j = (S.run == r).values; v[j] = S.pw[j] / S.pw[j].sum() * N_LVK[r]
    R, *_ = held_out(S, U, v, raw); ru, rs = U.run.values, S.run.values; T = U[['run', 'name', 'superevent', 't', 'n', 'pmax', 'bestfar']].copy(); print('\nAll', len(U), 'triggers of O4a+O4b+O4c together (LVK counts: %.0f, 32, 29 real)' % N_LVK['O4a'])
    for m, (a, b) in R.items():
        o = np.argsort(-b); T['rank_' + m.replace('mean of 3', 'mean')] = b.argsort()[::-1].argsort() + 1; print(' ', m, '| O4c among the best 44:', [(U.name[i], j + 1) for j, i in enumerate(o[:44]) if ru[i] == 'O4c'])
        z = np.where(ru[o] == 'O4c')[0]; line = []
        for k in (1, 3, 5, 6, 7, 8, 10, 13, 20): e = v[(a >= b[o[z[k - 1]]]) & (rs == 'O4c')].sum(); line.append(f'{k}: {e:.1f} ({e / k:.2f})')
        print('     expected real O4c mergers among the best k O4c triggers (chance each):', ', '.join(line))
        for r in RUNS: q = np.argsort(a); cw = np.cumsum((v * (rs == r))[q][::-1])[::-1]; T[f'exp_{r}_{m.replace("mean of 3", "mean")}'] = np.append(cw, 0)[np.searchsorted(a[q], b, 'left')].round(3)
    T.sort_values('rank_mean').to_csv(f'{out}/all_runs{"_raw" if raw else ""}.csv', index=False)
