"""A second look in new code: own mass mix, own PyCBC stand-in, own models. Which inputs carry the gain?

usage: fresh_check.py <O4c table> <injections.parquet> <O4a table> <O4b table>
Prints the share of simulated weak O4c signals that score as high as the best 13 and best 40 real triggers, 90% range over resampled 10-day blocks.
"""
import sys, warnings
import h5py, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsRegressor
warnings.filterwarnings('ignore'); P = ['cwb', 'gstlal', 'mbta', 'pycbc']; T = P[1:]

def table(path):
    f = h5py.File(path, 'r'); s = f['search_summary'][:]; D = pd.DataFrame(dict(t=s['gps_time'].astype(float), dq=[x.decode() for x in s['dq_status']]), index=[x.decode() for x in s['gw_name']])
    for key in f:
        p = key.lower()
        if p not in P: continue
        t = f[key][:]; g = lambda c: t[c].astype(float); far = g('combined_far') * 86400; q = dict(far=far, p=g('p_Astro'), mc=g('mchirp'), H=g('snr_H1'), L=g('snr_L1'), V=g('snr_V1'))
        if p != 'cwb': a, b = g('mass1'), g('mass2'); q.update(q=np.minimum(a, b) / np.maximum(a, b), chi=(a * g('spin1z') + b * g('spin2z')) / (a + b))
        for c, v in q.items(): D[f'{p}_{c}'] = pd.Series(np.where(far < 2, v, np.nan), index=[x.decode() for x in t['gw_name']])
    return D

def weight(d):
    """35% power law m^-3.2 from 5, 60% peak at 10, 5% peak at 35 solar masses; mass ratio density rising with q; rate (1+z)^3; low spins"""
    m, m2, z = d.m1.values, d.m2.values, d.z.values; g = lambda u, s: np.exp(-.5 * ((m - u) / s)**2) / s / 2.50663
    pm = .35 * np.where((m > 5) & (m < 250), 2.2 / (5**-2.2 - 250**-2.2) * m**-3.2, 0) + .6 * g(10, 1.2) + .05 * g(35, 5); pq = np.where((m2 > 3) & (m2 <= m), 2 * m2 / (m**2 - 9).clip(1e-9), 0)
    x = np.linspace(0, 4, 2000); E = np.sqrt(.31 * (1 + x)**3 + .69); dc = np.r_[0, np.cumsum((1 / E[1:] + 1 / E[:-1]) / 2 * np.diff(x))]; pz = np.interp(z, x, dc**2 / E * (1 + x)**2)
    ps = np.exp(-.5 * (d.a1**2 + d.a2**2) / .09) * np.sqrt((1 - d.c1**2) * (1 - d.c2**2)); return d.w.values * pm * pq * pz * ps.values / np.exp(d.lnp_m + d.lnp_z + d.lnp_s).values

def inputs(d, level):
    r = lambda x, h: (x.astype(float) / h).round() * h; o = pd.DataFrame(index=d.index)
    for p in P: o[p + 'f'] = r(-np.log10(d[p + '_far'].clip(1e-6)), .02); o[p + 's'] = r(np.sqrt(sum(d[f'{p}_{x}'].fillna(0)**2 for x in 'HLV')).where(d[p + '_far'].notna()), .05)
    m = np.log(d[[p + '_mc' for p in T]].astype(float)); o['m'] = r(m.mean(axis=1), .1); o['dm'] = r(m.max(axis=1) - m.min(axis=1), .1).where(m.notna().sum(axis=1) > 1); o['n'] = d.n; o['lf'] = d.lfar
    if level > 0:
        for p in T: o[p + 'x'] = r(d[p + '_chi'], .2); o[p + 'x2'] = o[p + 'x']**2; o[p + 'q'] = r(np.log(d[p + '_q'].astype(float)), .4); o[p + 'm'] = r(np.log(d[p + '_mc'].astype(float)), .15)
        for a in (12, 25, 50): o[f'k{a}'] = np.maximum(o.m - np.log(a), 0)
        for k in (2, 3, 4): o[f'n{k}'] = (d.n >= k) * 1.
    if level > 1:
        R = pd.concat([d[p + '_H'] / d[p + '_L'] for p in P], axis=1); o['hl'] = r(np.log(R.where((R > 0) & np.isfinite(R)).median(axis=1)), .1); o['mw'] = r(np.log(d.cwb_mc.astype(float)), .1)
        for p in T: a, b = d[[p + '_H', p + '_L']].min(axis=1), d[[p + '_H', p + '_L']].max(axis=1); o[p + 'b'] = r((a / b).where(a > 0), .1)
    return o.astype(float)

def fit(kind, XS, w, XU, E, seed):
    X = pd.concat([XS, XU]); y = np.r_[np.ones(len(XS)), np.zeros(len(XU))]; ww = np.r_[w / w.sum() * len(XU), np.ones(len(XU))]
    if kind == 'trees': m = HistGradientBoostingClassifier(max_iter=120, max_depth=4, learning_rate=.05, min_samples_leaf=40, l2_regularization=20, random_state=seed).fit(X, y, sample_weight=ww); return [m.decision_function(e) for e in E]
    f = lambda x: np.c_[x.fillna(0).values, x.notna().values]; mu, sd = f(X).mean(0), f(X).std(0) + 1e-9; m = LogisticRegression(C=.05, max_iter=3000).fit((f(X) - mu) / sd, y, sample_weight=ww); return [m.decision_function((f(e) - mu) / sd) for e in E]

share = lambda a, w, b, k: 100 * w[a >= np.sort(b)[-k]].sum() / w.sum()
if __name__ == '__main__':
    U, A, B = table(sys.argv[1]), table(sys.argv[3]), table(sys.argv[4]); I = pd.read_parquet(sys.argv[2]); I = I[I.run == 'O4c'].drop(columns=['chi'], errors='ignore').rename(columns={f'{p}_snr{x}': f'{p}_{x}' for p in P for x in 'HLV'}).reset_index(drop=True)
    for p in P: I.loc[~(I[p + '_far'] < 2), [c for c in I if c.startswith(p + '_')]] = np.nan
    N = pd.concat([A, B]); N = N[N.pycbc_far.notna()]; X = lambda d: np.c_[np.log10(d.pycbc_far), 2 * np.log(d.pycbc_mc)]; k = I.pycbc_far.notna(); I['pycbc_p'] = np.nan; I.loc[k, 'pycbc_p'] = KNeighborsRegressor(12, weights='distance').fit(X(N), N.pycbc_p).predict(X(I[k])); I['pw'] = weight(I)
    for d in (I, U): d['pmax'] = d[[p + '_p' for p in P]].max(axis=1); F = d[[p + '_far' for p in P]]; d['n'] = F.notna().sum(axis=1); d['lfar'] = np.log10(2 / F).fillna(0).sum(axis=1)
    S = I[(I.pmax < .5) & (I.pw > 0)].reset_index(drop=True); U = U[(U.pmax < .5) & (U.dq != 'DQ_veto')]; w = S.pw.values / S.pw.sum(); bs, bu = ((d.t // 864000).astype(int).values for d in (S, U)); ids = np.unique(np.r_[bs, bu]); print(len(U), 'triggers,', len(S), 'simulated weak signals')
    R = {'highest p_astro': (S.pmax.values, U.pmax.values), 'sum of log(1/FAR)': (S.lfar.values, U.lfar.values)}
    for level, tag in enumerate(('FAR, SNR, chirp mass', 'and spin, mass ratio', 'and H1/L1 balance, cWB mass')):
        XS, XU = inputs(S, level), inputs(U, level)
        for kind in ('trees', 'linear'):
            a, b = np.zeros(len(S)), np.zeros(len(U))
            for sd in (11, 12, 13):
                fold = dict(zip(ids, np.random.default_rng(sd).permutation(len(ids)) % 5)); fs, fu = (np.array([fold[x] for x in v]) for v in (bs, bu))
                for j in range(5): p, q = fit(kind, XS[fs != j], w[fs != j], XU[fu != j], [XS[fs == j], XU[fu == j]], sd); a[fs == j] += p / 3; b[fu == j] += q / 3
            R[f'{kind}: {tag}'] = (a, b)
    rng = np.random.default_rng(5); V = {(m, k): [] for m in R for k in (13, 40)}
    for _ in range(300):
        c = dict(zip(ids, np.bincount(rng.integers(0, len(ids), len(ids)), minlength=len(ids)))); cs = np.array([c[x] for x in bs]); cu = np.repeat(np.arange(len(U)), [c[x] for x in bu])
        for (m, k), v in V.items(): v.append(share(R[m][0], w * cs, R[m][1][cu], max(1, round(k * len(cu) / len(U)))))
    for m, (a, b) in R.items(): print(f'  {m:44s}', '   '.join(f'best {k}: {share(a, w, b, k):4.1f}% ({np.quantile(V[m, k], .05):.0f} to {np.quantile(V[m, k], .95):.0f})' for k in (13, 40)), f'  real among 13 if 29 are real: {.29 * share(a, w, b, 13):.1f}', flush=True)
