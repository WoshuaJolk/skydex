"""Recomputes every number of the page that rests on the colour lead, from the tables in this folder (about 20 seconds; the test of the matching is in null_test.py).

lead = how far the blue (BP) light curve of a beat runs ahead of the red (RP) one, in degrees of that beat's cycle (360 = one cycle).
For each star with a second beat, the ordinary stars nearest to it in period, dust-free colour, size of the swing, dust and brightness
give the lead that an ordinary star would have there (weighted straight-line fit to the 80 nearest)."""
import numpy as np, pandas as pd
FLOOR = 3.0      # star-to-star scatter of the lead in degrees, added to each error when averaging
K = 80
rng = np.random.default_rng(1)

def mean(x, e, floor=FLOOR):
    w = 1 / (np.asarray(e)**2 + floor**2); return float((np.asarray(x) * w).sum() / w.sum())
def show(x, e, floor=FLOOR):
    """weighted mean, with the error from drawing the stars again 4,000 times"""
    x, e = np.asarray(x, float), np.asarray(e, float); n = len(x); b = [mean(x[i], e[i], floor) for i in rng.integers(0, n, (4000, n))]
    return mean(x, e, floor), float(np.std(b)), n
def say(name, r): print(f'{name:58s} {r[0]:+.2f} +- {r[1]:.2f} degrees   ({r[2]} stars)')
def place(d, size='size_mag'):
    return np.column_stack([d.period_d / .012, d.BP_RP_0 / .035, d[size] / .015, np.log(d.A0.clip(lower=.02)), d.G / 1.5])
def expected(d, O, size='size_mag'):
    X, Y, W, ids = place(O), O.lead_deg.to_numpy(), 1 / (O.lead_err.to_numpy()**2 + FLOOR**2), O.gaia_dr4_source_id.to_numpy(); out = []
    for x, sid in zip(place(d, size), d.gaia_dr4_source_id.to_numpy()):
        q = ((X - x)**2).sum(1); q[ids == sid] = np.inf; i = np.argpartition(q, K)[:K]; w = W[i] * (1 - (q[i] / q[i].max())**1.5)**3 + 1e-9
        A = np.column_stack([np.ones(K), X[i] - x]); N = (A * w[:, None]).T @ A + np.diag([0] + [.3 * w.sum()] * 5); out.append(np.linalg.solve(N, (A * w[:, None]).T @ Y[i])[0])
    return np.array(out)
def nearest(d, O):
    """for each star of d the nearest ordinary star, none used twice"""
    X, used, L = place(O), set(), []
    for x in place(d):
        for i in np.argsort(((X - x)**2).sum(1)):
            if i not in used: used.add(i); L.append(i); break
    return O.iloc[L].copy()

if __name__ == '__main__':
    O = pd.concat([pd.read_csv('ordinary_stars_1.csv'), pd.read_csv('ordinary_stars_2.csv')], ignore_index=True); A = pd.read_csv('two_beat_stars.csv'); T = A[A.used == 1].copy()
    print(f'RRc stars with a close second beat: {len(A)}; colour lead measured to better than 6 degrees at G < 17.5: {len(T)}; ordinary stars measured the same way: {len(O)}\n')
    say('ordinary stars, lead of the only beat', show(O.lead_deg, O.lead_err)); say('stars with a second beat, lead of the main beat', show(T.lead_deg, T.lead_err))
    T['less'] = T.lead_deg - expected(T, O); say('  the same minus ordinary stars of the same kind', show(T.less, T.lead_err)); T['total'] = T.size_mag + T.size2_mag; T['less_total'] = T.lead_deg - expected(T, O, 'total'); say('  compared at equal size of both beats together', show(T.less_total, T.lead_err))
    C = nearest(T, O); say('control: the nearest ordinary stars, treated alike', show(C.lead_deg - expected(C, O), C.lead_err))
    q = T.size2_mag / T.size_mag; m = T.period_d * 1440 / 360; f = q >= .45; print(f'in minutes: expected lead {mean((T.lead_deg - T.less) * m, T.lead_err):.1f}, shorter by {-mean(T.less * m, T.lead_err):.1f}; second beat at least 0.45 of the main one: shorter by {-mean((T.less * m)[f], T.lead_err[f]):.1f}')
    say('lead expected from ordinary stars', show(T.lead_deg - T.less, T.lead_err))
    print('\nby the size of the second beat relative to the main one')
    for a, b in ((0, .2), (.2, .45), (.45, 1.1)): k = (q >= a) & (q < b); say(f'  {a} to {b}', show(T.less[k], T.lead_err[k]))
    k = T.sawtooth_second == 1; say('  second beat the more saw-toothed one', show(T.less[k], T.lead_err[k])); say('  all others', show(T.less[~k], T.lead_err[~k])); j = ~k & (q >= .2); say('  all others, second beat at least 0.2 of the main one', show(T.less[j], T.lead_err[j]))
    s, o = T[k], T[~k & (q >= .15)]; X = lambda d: np.column_stack([d.size2_mag / d.size_mag / .15, d.period_d / .015, d.BP_RP_0 / .05, d.size_mag / .03]); Y = X(o); L, E = o.lead_deg.to_numpy(), o.lead_err.to_numpy()
    e = np.array([l - mean(L[i], E[i]) for l, i in zip(s.lead_deg, (np.argsort(((Y - x)**2).sum(1))[:8] for x in X(s)))]); say('  more saw-toothed ones minus the 8 nearest others', show(e, s.lead_err))
    print('\nsplits (each minus ordinary stars of the same kind)')
    for n, k in (('G < 15.5', T.G < 15.5), ('G > 15.5', T.G >= 15.5), ('galactic latitude above 20', T.gal_lat.abs() > 20), ('galactic latitude below 20', T.gal_lat.abs() <= 20), ('main period below 0.28 d', T.period_d < .28), ('main period above 0.28 d', T.period_d >= .28), ('second beat faster', T.period2_d < T.period_d), ('second beat slower', T.period2_d > T.period_d)): say('  ' + n, show(T.less[k], T.lead_err[k]))
    for h in ('early', 'late'):
        k = (T['err_' + h] < 12) & (T['lead_' + h].abs() < 60); c = (C['err_' + h] < 12) & (C['lead_' + h].abs() < 60); a, b = show((T['lead_' + h] - T.lead_deg + T.less)[k], T['err_' + h][k]), show((C['lead_' + h] - expected(C, O))[c], C['err_' + h][c]); say(f'  {h} half of the visits only', a); say(f'     control stars', b)
    print('\nordinary stars in tenths of each property: smallest and largest mean lead')
    for c in ('period_d', 'BP_RP_0', 'size_mag', 'G', 'A0'): v = [mean(g.lead_deg, g.lead_err) for _, g in O.groupby(pd.qcut(O[c], 10))]; print(f'  {c:10s} {min(v):+.2f} to {max(v):+.2f}')
    k, c = T.lead_err < 2.5, C.lead_err < 2.5; print(f'\nstars measured to better than 2.5 degrees whose lead is below zero: {(T.lead_deg[k] < 0).sum()} of {k.sum()} with a second beat, {(C.lead_deg[c] < 0).sum()} of {c.sum()} matched ordinary stars')
    k = T.lead2_err < 20; print(); say('lead of the second beat itself', show(T.lead2_deg[k], T.lead2_err[k])); say('  what ordinary stars of the same kind have', show((T.lead_deg - T.less)[k], T.lead2_err[k]))
    r = T[T.lead_err < 3]; print(f'BP over RP size of the main beat, {len(r)} stars measured to better than 3 degrees: {r.BP_over_RP.min():.2f} to {r.BP_over_RP.max():.2f} (middle 98%: {r.BP_over_RP.quantile(.01):.2f} to {r.BP_over_RP.quantile(.99):.2f})')
    P = pd.read_csv('planted.csv'); print('\nplanted second beats in ordinary stars')
    for v, g in P.groupby('planted_lead'): g = g[(g.lead_err < 12) & (g.lead2_err < 20)]; say(f'  lead of the main beat, after minus before', show(g.lead_after - g.lead_before, g.lead_err)); say(f'  second beat planted with {v:+.1f}, found', show(g.lead2_found, g.lead2_err))
    Z = pd.read_csv('ztf.csv'); print('\nZTF: lead of g over r')
    for n, k in (('new list (stars and rule fixed before the data were fetched)', Z.list == 'new'), ('first list', Z.list == 'first')):
        z = Z[k & (Z.lead_err < 8)]; t, o = z[z.kind == 'second beat'], z[z.kind == 'ordinary']; a, b = show(t.lead_deg, t.lead_err, 1.5), show(o.lead_deg, o.lead_err, 1.5); print(' ', n); say('    with a second beat', a); say('    ordinary', b); print(f'    difference {a[0] - b[0]:+.2f} +- {np.hypot(a[1], b[1]):.2f}')
        if n[0] == 'n': u = t[t.size_ratio >= .45]; say('    second beat at least 0.45 of the main one', show(u.lead_deg, u.lead_err, 1.5)); w = z[(z.kind == 'second beat') & (z.lead2_err < 12)]; say('    the second beat itself', show(w.lead2_deg, w.lead2_err, 1.5))
    print('\nZTF, new list, difference with other choices (the choice made beforehand: lead of the two-year stretches, 1.5 degrees allowed for star-to-star scatter)')
    for c, e, n in (('lead_deg', 'lead_err', 'two-year stretches'), ('lead_all', 'err_all', 'one fit to all years')):
        z = Z[(Z.list == 'new') & (Z[e] < 8)]
        for fl in (0, 1.5, 3): a, b = (show(g[c], g[e], fl) for g in (z[z.kind == 'second beat'], z[z.kind == 'ordinary'])); d, u = a[0] - b[0], np.hypot(a[1], b[1]); print(f'    {n}, {fl} degrees allowed: {d:+.2f} +- {u:.2f} ({abs(d / u):.1f} errors)')
