"""Recomputes the numbers of the entry from the tables in this folder.   uv run --with numpy --with pandas python check_numbers.py"""
import numpy as np, pandas as pd
R = lambda f: pd.read_csv(f, dtype={'gaia_dr4_id': str}, keep_default_na=True)
e, k0, t, s = R('emission_pairs.csv'), R('control_pairs.csv'), R('truth_cases.csv'), pd.read_csv('single_stars.csv', dtype={'id': str})
m, k = e[e.measured == 1], k0[k0.clean == 1]
ang = lambda a, b: abs((a - b + 180) % 360 - 180)
count = lambda x: x.value_counts().to_dict()
HD, HEN = '5258349561694308096', '5980805834434317184'
LIMIT = k0.b1[abs(k0.z1) > 4].abs().max()   # set by the Be star that was in the control list by mistake; kept because it is the stricter one

print('--- sample')
print(len(e), 'emission pairs;', len(m), 'measured, G %.1f to %.1f' % (m.g.min(), m.g.max()))
a, n = m[m.catalogue_class == 'pair'], m[m.catalogue_class != 'pair']
print('separations: %d pairs at %.0f to %.0f mas, %d near the floor listed at %.1f to %.1f mas' % (len(a), a.sep_mas.min(), a.sep_mas.max(), len(n), n.sep_mas.min(), n.sep_mas.max()), '| warnings', count(m.catalogue_warning.dropna()))
c = e.bp_rp; print('by colour: BP-RP < 1.2: %d, 1.2 to 1.7: %d, redder: %d' % ((c < 1.2).sum(), ((c >= 1.2) & (c < 1.7)).sum(), (c >= 1.7).sum()), '| redder than 1.7 among the measured:', (m.bp_rp > 1.7).sum(), list(m[m.bp_rp > 1.7].stronger.unique()))

print('--- shift along the pair beyond 4 sigma, analyses 1, 2, 4')
for j in '124':
    q = k[abs(k['z' + j]) > 4]
    print('  %s: emission %d of %d, no emission %d of %d (largest %.4f)' % (j, (abs(e['z' + j]) > 4).sum(), len(e), len(q), len(k), q['b' + j].abs().max()), '| pair turned by 90 degrees: emission', (abs(e['turned_z' + j]) > 4).sum(), 'no emission', (abs(k['turned_z' + j]) > 4).sum())
print('  first analysis at false places 5 and 9 samples redder than H-alpha:', (abs(e.false_place5_z) > 4).sum(), (abs(e.false_place9_z) > 4).sum())
print('  emission-line stars without a listed pair, made-up geometry (analysis 2):', (abs(s.z) > 4).sum(), 'of', len(s))

print('--- the rule')
big = k.b1[abs(k.z1) > 4].abs().max()
for L, nm in ((LIMIT, 'limit used'), (big, 'limit from the clean controls')):
    q = e[(abs(e.z1) > 4) & (abs(e.turned_z1) < 4) & (e.b1.abs() > L)]; w = q[~q.gaia_dr4_id.isin([HD, HEN])]
    print('  %s %.4f: %d pairs, %d without HD 87643 and Hen 3-1121 (%d toward the brighter, %d toward the fainter)' % (nm, L, len(q), len(w), (w.b1 < 0).sum(), (w.b1 > 0).sum()), '| same side in analyses 2 and 4:', ((np.sign(w.b1) == np.sign(w.b2)) & (np.sign(w.b1) == np.sign(w.b4))).sum())
for i in (HD, HEN):
    r = e[e.gaia_dr4_id == i].iloc[0]; print('  taken out', i, r.note[:20], '| along the pair', r.z1, r.z2, r.z4, '| across', r.turned_z1, r.turned_z2, r.turned_z4)
print('  over 3 sigma: analysis 2: %d, analysis 4: %d, both: %d, neither: %d' % ((abs(m.z2) > 3).sum(), (abs(m.z4) > 3).sum(), ((abs(m.z2) > 3) & (abs(m.z4) > 3)).sum(), ((abs(m.z2) <= 3) & (abs(m.z4) <= 3)).sum()), '| slope below 0.010:', (m.b1.abs() < .01).sum())
r = k[(abs(k.z1) > 3) & (abs(k.z2) > 3) & (abs(k.z4) > 3)]; print('  pairs without emission over 3 sigma in all three:', len(r), 'largest slopes', r.loc[r.b1.abs().idxmax(), ['b1', 'b2', 'b4']].tolist(), r.loc[r.b4.abs().idxmax(), ['b1', 'b2', 'b4']].tolist())

print('--- which star')
print(' ', m.groupby(['order', 'stronger']).size().to_dict(), '| listed 0.6 mag or more apart:', count(m[-2.5 * np.log10(m.flux_ratio) >= .6].stronger))
f = m[m.stronger == 'fainter'].copy(); q0 = f.flux_ratio / (1 + f.flux_ratio); d = f.b1 / (q0 * (1 - q0)); f['H_bright'] = f.height1 - q0 * d; f['H_faint'] = f.height1 + (1 - q0) * d; f['light_faint_to_bright'] = f.flux_ratio * f.H_faint / f.H_bright
print(f[['gaia_dr4_id', 'sep_mas', 'delta_g', 'order_chi2', 'z1', 'z2', 'z4', 'stronger_pa', 'free_pa1', 'free_pa2', 'free_pa4', 'H_bright', 'H_faint', 'light_faint_to_bright']].round(2).to_string(index=False))
print('  (H: rough line heights of the two stars, each relative to its own light; negative ones mean the scale fails there)')
o, p = R('order_test/resolved_pairs.csv'), pd.read_csv('order_test/planted_pairs.csv')
for nm, col in (("Marquart's", 'delta_g_marquart'), ("Gaia's", 'delta_g_gaia')):
    for lab, q in (('0.6 mag or more', o[o[col] >= .6]), ('below 0.6 mag', o[o[col] < .6])): h = q[q.order_chi2 > 100]; print("  order test, split by %s brightness difference, %s: %d of %d reversed; with order_chi2 over 100: %d of %d" % (nm, lab, q.reversed.sum(), len(q), h.reversed.sum(), len(h)))
u = p[(p.flux_ratio > .575) & (p.order_chi2 > 100)]; v = p[(p.flux_ratio > .575) & (p.order_chi2 <= 25)]; print('  planted companions within 0.6 mag: order_chi2 over 100: %d of %d reversed; up to 25: %d of %d' % (u.reversed.sum(), len(u), v.reversed.sum(), len(v)))

print('--- the same line on both stars (equal_lines): false shift over measured shift, analyses 1, 2, 4')
w = m.set_index('gaia_dr4_id').join(pd.read_csv('equal_lines/twins2.csv', dtype={'id': str}).set_index('id')[['twin1', 'twin2']]).join(pd.read_csv('equal_lines/twins.csv', dtype={'id': str}).set_index('id').b_twin4)
h = pd.DataFrame({'1': w.twin1 / w.b1, '2': w.twin2 / w.b2, '4': w.b_twin4 / w.b4}); V1016 = '2072769054079863040'; x = h.drop(V1016).max(axis=1)
print('  median', h.median().round(3).tolist(), '| below 0.25 in all three:', (x < .25).sum(), '| more in at least one:', (x >= .25).sum(), 'largest %.2f' % x.max(), '| V1016 Cyg', h.loc[V1016].round(2).tolist())
print('  false shift toward the brighter star, all 112:', [int((w[c] < 0).sum()) for c in ('twin1', 'twin2', 'b_twin4')], '| pairs over 80 mas:', [int((w[c][w.sep_mas > 80] < 0).sum()) for c in ('twin1', 'twin2', 'b_twin4')], 'of', (w.sep_mas > 80).sum())

print('--- direction found without the pair table, all selected pairs')
for j in '124':
    g = e[e['free_chi2_' + j] > 20]; d = abs((g['free_pa' + j] - g.pa_deg + 90) % 180 - 90); w = m[m['free_chi2_' + j] > 20]; print('  analysis', j, ':', len(g), 'pairs, median %.1f deg from the listed axis, within 20 deg %d' % (d.median(), (d < 20).sum()), '| measured ones within 45 deg of the listed star with the stronger line: %d of %d' % ((ang(w['free_pa' + j], w.stronger_pa) < 45).sum(), len(w)))

print('--- known systems (degrees from the published direction, analyses 1, 2, 3, 4)')
for r in t.itertuples():
    g = (lambda a: min(ang(a, r.published_pa), ang(a + 180, r.published_pa))) if r.system == 'beta Cep' else (lambda a: ang(a, r.published_pa)); print('  %-9s' % r.system, *['%4.0f' % g(x) if x == x else '   -' for x in (r.pa1, r.pa2, r.pa3, r.pa4)])

print('--- third analysis, seven pairs')
th = R('third_analysis/seven_pairs.csv').merge(e, on='gaia_dr4_id'); print('  same side as the first', (np.sign(th.on_axis) == np.sign(th.b1)).sum(), 'of', len(th), '(%d fainter, %d brighter)' % ((th.b1 > 0).sum(), (th.b1 < 0).sum()), '| sigma %.0f to %.0f' % (abs(th.on_axis / th.on_axis_err).min(), abs(th.on_axis / th.on_axis_err).max()), '| turned at most %.1f sigma' % abs(th.turned / th.turned_err).max())

print('--- second analysis refitted from the per-visit values (visits_*.csv), errors from 4,000 shuffles (the table has 400: counts near 4 sigma can differ by one or two)')
rng = np.random.default_rng(1)
def refit(T, file):
    V = pd.read_csv(file); o = []
    for n, g in V.groupby('row'):
        p, a = g['shift'].values, np.radians(g.scan_deg.values); r = T.iloc[n]; u = p - np.median(p); j = abs(u) < 8 * 1.48 * np.median(abs(u)); p, a = p[j], a[j]
        X = np.c_[np.ones(len(p)), r.sep_mas * np.cos(a - np.radians(r.pa_deg)), r.sep_mas * np.sin(a - np.radians(r.pa_deg))]; w = np.ones(len(p))
        for _ in range(6): c = np.linalg.lstsq(X * w[:, None], p * w, rcond=None)[0]; q = p - X @ c; w = 1 / np.sqrt(1 + (q / (3 * 1.48 * np.median(abs(q)) + 1e-12)) ** 2)
        H = np.linalg.pinv(X * w[:, None])[1]; o.append((n, c[1], c[1] / np.std((rng.permuted(np.tile(q, (4000, 1)), axis=1) * w) @ H)))
    return pd.DataFrame(o, columns=['row', 'b', 'z']).set_index('row')
x = refit(e, 'visits_emission.csv').reindex(range(len(e))); y = refit(k0, 'visits_control.csv').reindex(range(len(k0)))[(k0.clean == 1).values]; i = (e.measured == 1).values; g = np.sign(x.b[i].values) == np.sign(m.b1.values)
print('  same side', g.sum(), 'of', i.sum(), '| over 3 sigma', (g & (abs(x.z[i].values) > 3)).sum(), '| pairs without emission beyond 4 sigma', (abs(y.z) > 4).sum(), 'of', len(y))
