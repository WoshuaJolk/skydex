"""How far the order moves, and two more checks (made after the entry's first draft).

usage: stability.py <O4a table> <O4b table> <O4c table> <injections.parquet> <output folder> <part>
part: base (one shuffle at a time; PyCBC stand-in on both sides), mix (other mass mixes), balance (without the H1/L1 balance), outside (42 O4a events judged from strain by
Williams and Williams, arXiv:2611.16985; needs outside_test.csv next to this file)
"""
import os, sys
import numpy as np, pandas as pd
from combine import BLOCK, RUNS, N_LVK, population, prepare, features, fit_score, held_out, share
SIX = 'GW250813_063746 GW250726_141553 GW251014_102243 GW251011_213636 GW251017_063031 GW251011_094556'.split()
MIXES = {'power law only': (1, 0, 0), 'more at 10 solar masses': (.2, .75, .05), 'twice the peak at 34': (.36, .52, .12), 'heavy': (.6, .25, .15), 'equal thirds': (1 / 3, 1 / 3, 1 / 3)}

def report(tag, R, s, u, w):
    for m, (a, b) in R.items():
        o = pd.Series(b, index=u.name).rank(ascending=False, method='min').astype(int)
        print(f'  {tag:26s} {m:16s} best 13: {100 * share(a, w, b, 13):4.1f}%  best 40: {100 * share(a, w, b, 40):4.1f}%   places of the six: {[int(o[n]) for n in SIX]}', flush=True)

if __name__ == '__main__':
    L, I, U, S, standin = prepare(sys.argv[1:4], sys.argv[4]); part = sys.argv[6]
    s, u = S[S.run == 'O4c'].reset_index(drop=True), U[U.run == 'O4c'].reset_index(drop=True); w = s.pw.values / s.pw.sum(); base = lambda w: {'highest p_astro': (s.pmax.values, u.pmax.values), 'sum log(1/FAR)': (s.lfar.values, u.lfar.values)}
    if part == 'base':
        print('Order of the six:', ', '.join(SIX)); k = u.pycbc_far.notna(); q = u.copy(); q.loc[k, 'pycbc_p'] = standin(u[k]); lo = lambda p: np.log(p.clip(1e-4, 1 - 1e-4) / (1 - p.clip(1e-4, 1 - 1e-4)))
        print(f'PyCBC p_astro stand-in against the listed value, {k.sum()} O4c triggers: correlation of the logits {np.corrcoef(lo(q.pycbc_p[k]), lo(u.pycbc_p[k]))[0, 1]:.2f}'); b = q[[p + '_p' for p in ('cwb', 'gstlal', 'mbta', 'pycbc')]].max(axis=1).values
        print('highest p_astro, stand-in on both sides: best 13 %.1f%%, best 40 %.1f%%' % tuple(100 * share(s.pmax.values, w, b, k) for k in (13, 40)))
        report('as in the entry', held_out(s, u, w, False)[0], s, u, w)
        for sd in range(1, 7): report(f'one shuffle, number {sd}', held_out(s, u, w, False, seeds=(sd,))[0], s, u, w)
    if part == 'mix':
        for name, mix in MIXES.items(): w = population(s, mix); w = w / w.sum(); report(name, {**held_out(s, u, w, False)[0], **base(w)}, s, u, w)
    if part == 'balance':                              # MBTA's O4b and O4c tables often list a second LIGO detector below SNR 3.5, the injection file hardly ever
        for tag, d, c in (('O4c list', u, np.ones(len(u))), ('weak simulated signals', s, w)):
            k = d.mbta_far.notna().to_numpy(); z = d[['mbta_H', 'mbta_L']].astype(float).min(axis=1).to_numpy(); low = k & (z > 0) & (z < 3.5); print(f'  MBTA triggers with a second LIGO SNR below 3.5, {tag}: {100 * c[low].sum() / c[k].sum():.1f}%')
        import combine; full = combine.features; combine.features = lambda d, raw: full(d, raw).drop(columns=['gstlal_b', 'mbta_b', 'pycbc_b']); report('without H1/L1 balance', held_out(s, u, w, False)[0], s, u, w)
    if part == 'outside':
        from sklearn.metrics import roc_auc_score as auc
        t = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outside_test.csv')); e = L['O4a'].set_index('name').loc[t.name].reset_index(); v = np.zeros(len(S))
        for r in RUNS: j = (S.run == r).values; v[j] = S.pw[j] / S.pw[j].sum() * N_LVK[r]
        XS, XU, XE = (features(d, False) for d in (S, U, e)); bs, bu, be = ((d.t // BLOCK).astype(int).values for d in (S, U, e)); ids = np.unique(np.r_[bs, bu, be]); y = (t.verdict == 'pass').values; c = (t.verdict != 'unclear').values
        for kind in ('forest', 'boosted', 'logistic'):
            z = np.zeros(len(e))
            for sd in (1, 2):
                fold = dict(zip(ids, np.random.default_rng(sd).permutation(len(ids)) % 6)); a, b, g = (np.array([fold[x] for x in k]) for k in (bs, bu, be))
                for j in range(6):
                    if (g == j).any(): z[g == j] += fit_score(kind, XS[a != j], v[a != j], XU[b != j], [XE[g == j]])[0] / 2
            t['score_' + kind] = z.round(3); r = np.random.default_rng(3); A = auc(y[c], z[c]); print(f'{kind}: AUC {A:.2f}, one-sided permutation p {np.mean([auc(r.permutation(y[c]), z[c]) >= A - 1e-12 for _ in range(5000)]):.3f}', flush=True)
        t.to_csv(f'{sys.argv[5]}/outside_test_scored.csv', index=False)
