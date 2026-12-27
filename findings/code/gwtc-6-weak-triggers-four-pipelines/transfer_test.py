"""Do template spin, mass ratio, chirp mass and detector balance behave in real mergers as in simulated ones?

usage: transfer_test.py <O4a table> <O4b table> <O4c table> <injections.parquet>
Trees learn weak simulated signals against the real below-threshold lists from what the best template pipeline (lowest FAR of GstLAL, MBTA, PyCBC)
says about the shape of a trigger. FAR, SNR and the number of pipelines are not used. The score is then applied to clear real events
(FAR below 1 per year, p_astro of 0.5 or more) and to simulated signals under the same cut. Nothing is scored by a model that saw its 10-day block.
"""
import sys
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from combine import BLOCK, N_LVK, PIPES, RUNS, prepare

def shape(d, names):
    T = PIPES[1:]; far = d[[p + '_far' for p in T]].astype(float).to_numpy(); have = np.isfinite(far).any(1); j = np.where(np.isfinite(far), far, np.inf).argmin(1)
    best = lambda c: d[[f'{p}_{c}' for p in T]].astype(float).to_numpy()[np.arange(len(d)), j]; r = lambda x, h: (x / h).round() * h; H, L = best('H'), best('L'); two = (H > 0) & (L > 0)
    X = pd.DataFrame({'spin': r(best('chi'), .1), 'mass ratio': r(np.log(best('q')), .2), 'chirp mass': r(np.log(best('mc')), .1), 'balance': r(np.log(np.where(two, H, 1) / np.where(two, L, 1)), .1)}); X.loc[~two, 'balance'] = np.nan
    return X[names], have

if __name__ == '__main__':
    L, I, U, S, _ = prepare(sys.argv[1:4], sys.argv[4]); clear = lambda d: (d.bestfar * 365.25 < 1) & (d.pmax >= .5)
    C = pd.concat([L[r][clear(L[r]) & (L[r].dq != 'DQ_veto')].assign(run=r) for r in RUNS], ignore_index=True); G = I[clear(I) & (I.pw > 0)].reset_index(drop=True); D = dict(list=U, real=C, weak=S, simulated=G)
    W = {k: np.ones(len(d)) for k, d in D.items()}
    for k, count in (('weak', N_LVK), ('simulated', C.run.value_counts())):
        for r in RUNS: q = (D[k].run == r).to_numpy(); W[k][q] = D[k].pw[q] / D[k].pw[q].sum() * count[r]
    B = {k: (d.t // BLOCK).astype(int).to_numpy() for k, d in D.items()}; ids = np.unique(np.concatenate(list(B.values())))
    for names in (['spin', 'mass ratio', 'chirp mass', 'balance'], ['spin', 'mass ratio', 'balance'], ['spin', 'mass ratio', 'chirp mass'], ['spin', 'mass ratio']):
        X = {k: shape(d, names) for k, d in D.items()}; Z = {k: np.zeros(len(d)) for k, d in D.items()}
        for sd in (1, 2, 3):
            fold = dict(zip(ids, np.random.default_rng(sd).permutation(len(ids)) % 5)); F = {k: np.array([fold[x] for x in b]) for k, b in B.items()}
            for i in range(5):
                a, b = (F['weak'] != i) & X['weak'][1], (F['list'] != i) & X['list'][1]; w = np.r_[W['weak'][a] / W['weak'][a].sum() * b.sum(), np.ones(b.sum())]
                m = HistGradientBoostingClassifier(max_iter=100, max_depth=3, learning_rate=.05, min_samples_leaf=40, l2_regularization=20, random_state=sd).fit(pd.concat([X['weak'][0][a], X['list'][0][b]]), np.r_[np.ones(a.sum()), np.zeros(b.sum())], sample_weight=w)
                for k in D: q = F[k] == i; Z[k][q] += m.decision_function(X[k][0][q]) / 3
        Z = {k: z[X[k][1]] for k, z in Z.items()}; W2 = {k: w[X[k][1]] for k, w in W.items()}; rng = np.random.default_rng(1); print(f"inputs: {', '.join(names)}; {len(Z['real'])} clear real events")
        for f in (.3, .1, .03):
            cut = np.quantile(Z['list'], 1 - f); s = {k: 100 * W2[k][Z[k] > cut].sum() / W2[k].sum() for k in Z}; b = np.quantile([100 * (rng.choice(Z['real'], len(Z['real'])) > cut).mean() for _ in range(2000)], [.05, .95])
            print(f"  above the level that {100 * f:.0f}% of the list exceeds: clear real {s['real']:.0f}% (90% range {b[0]:.0f} to {b[1]:.0f}), clear simulated {s['simulated']:.0f}%, weak simulated {s['weak']:.0f}%; real / simulated {s['real'] / s['simulated']:.2f}", flush=True)
