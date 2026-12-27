"""Recomputes the numbers of the entry from the attached tables (about a minute). Run: uv run --with numpy,pandas,scipy python check_numbers.py"""
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from shares import *

d = read()


def show(label, r):
    a, m = r['normal'], r['massive']
    print(f"  {label:34s} normal {a['strong']}/{a['stars']}: {100*a['raw']:.1f}% (outside {100*a['outside']:.1f}%)  massive {m['strong']}/{m['stars']}: {100*m['raw']:.1f}% (outside {100*m['outside']:.1f}%)"
          f"  corrected {100*a['share']:.1f} +- {100*a['err']:.1f} and {100*m['share']:.1f} +- {100*m['err']:.1f}%  RATIO {r['ratio']:.2f} (95% {r['range95'][0]:.2f}-{r['range95'][1]:.2f}; uncorrected {r['raw_ratio']:.2f})")


print('AVERAGE SHARE OF STARS VARYING BY 12 MMAG OR MORE, 10,000-13,200 K; corrected = minus the share among stars outside the strip')
for label, lo, hi in (('all, G < 18.5', 0, 18.51), ('G < 18', 0, 18), ('G 18 to 18.5', 18, 18.51)):
    print(label)
    for m in METHODS: x = measured(d, m); show(m, compare(x[(x.g >= lo) & (x.g < hi)]))
print('window widened to 13,600 K')
for m in METHODS: show(m, compare(measured(d, m), high=13600))

print('\nSHARE OUTSIDE THE STRIP, massive stars: cool side (7,500-9,600 K) and hot side (13,800-20,000 K)')
for m in METHODS: g = group(measured(d, m), MASSIVE); c, h = g[g.teff.between(7500, 9600)], g[g.teff.between(13800, 20000)]; print(f'  {m}: {c.strong.sum()}/{len(c)} = {100*c.strong.mean():.1f}%, {h.strong.sum()}/{len(h)} = {100*h.strong.mean():.1f}%')

print('\nSUBTRACTION from hotter or from cooler comparison stars only')
for side in ('hot', 'cool'):
    for m in METHODS: show(f'{m}, {side} side only', compare(measured(d, m), side=side))
for side in ('hot', 'cool'):
    for m in METHODS: x = measured(d, m); show(f'{m}, G < 18, {side} side only', compare(x[x.g < 18], side=side))
for m in METHODS:
    g = group(measured(d, m), MASSIVE); print(f'  {m}, massive stars next to the strip: ' + ', '.join(f'{a:,}-{b:,} K {(q := g[(g.teff >= a) & (g.teff < b)]).strong.sum()}/{len(q)}' for a, b in ((10000, 10800), (13200, 13600))))

print('\nOTHER LIMITS: ratio (uncorrected ratio; massive stars above the limit)')
for limit in (8, 10, 12, 15, 20, 30):
    r = [compare(measured(d, m, limit), draws=10) for m in METHODS]; print(f'  {limit:2d} mmag: ' + '   '.join(f"{q['ratio']:.2f} ({q['raw_ratio']:.2f}; {q['massive']['strong']})" for q in r))

print('\nMEAN EXTRA VARIANCE (mmag^2), massive over normal; single stars limited to +-20 or +-40 mmag')
for m in METHODS:
    x = measured(d, m); t = []
    for cap in (400, 1600):
        v = []
        for ms in (NORMAL, MASSIVE):
            g = group(x, ms); e = np.clip(np.sign(g.excess) * g.excess**2, -cap, cap); bins = [e[(g.teff >= a) & (g.teff < a + STEP)].mean() for a in range(T_LOW, T_HIGH, STEP)]; v.append(np.mean(bins) - e[outside(g).index].mean())
        t.append(f'{v[1]/v[0]:.2f}')
    print(f'  {m}: {t[0]} and {t[1]}')

print('\nSHARE BY MASS, not corrected (G < 18.5; then G < 18)')
edges = np.round(np.arange(.45, .951, .05), 2)
for m in METHODS:
    x = measured(d, m); print(f'  {m}: ' + '  '.join(f'{a:.2f}: {100*average_share(group(x, (a, a+.05))):.0f}' for a in edges[:-1]) + '   |   ' + '  '.join(f'{100*average_share(group(x[x.g < 18], (a, a+.05))):.0f}' for a in edges[:-1]))
print('above 0.95 solar masses, not corrected: ' + ', '.join(f'{m} {k.sum()}/{n.sum()}, average {100*np.mean(k/n):.0f}%' for m in METHODS for n, k in [by_temperature(group(measured(d, m), (.95, 1.31)))]))
g = group(measured(d, 'method 1'), NORMAL); g = g[(g.teff >= 11200) & (g.teff < 11600)]; print(f'middle bin, 11,200-11,600 K, normal mass (method 1): {g.strong.sum()}/{len(g)} = {100*g.strong.mean():.0f}%')
s = d[(d.teff >= T_LOW) & (d.teff < T_HIGH)]
print('median mass error of the massive stars:', '  '.join(f'G {a}-{b}: {group(s[(s.g >= a) & (s.g < b)], MASSIVE).mass_err.median():.3f}' for a, b in ((12, 17.5), (17.5, 18), (18, 18.25), (18.25, 18.51))))
rng = np.random.default_rng(2); x = measured(d, 'method 3'); x = x[(x.g < 17.5) & x.teff.between(T_LOW, T_HIGH - .01)]
for sigma in (0, .03, .054):
    r = [average_share(group(y, MASSIVE)) / average_share(group(y, NORMAL)) for y in (x.assign(mass=x.mass + rng.normal(0, 1, len(x)) * sigma) for _ in range(1 if sigma == 0 else 200))]
    print(f'  extra mass error of {sigma} added to stars with G < 17.5 (method 3, uncorrected): ratio {np.mean(r):.2f}')

print('\nSAME BRIGHTNESS: normal-mass share after weighting to the brightness of the massive stars (method 3)')
x = measured(d, 'method 3'); gb = [0, 17, 17.5, 18, 18.25, 18.51]; tot = 0
for a in range(T_LOW, T_HIGH, STEP):
    n, m = (group(x[(x.teff >= a) & (x.teff < a + STEP)], q) for q in (NORMAL, MASSIVE)); w = np.histogram(m.g, gb)[0] / len(m); tot += sum(w[i] * n[(n.g >= gb[i]) & (n.g < gb[i+1])].strong.mean() for i in range(5) if w[i] > 0) / 8
print(f'  {100*tot:.1f}% against {100*average_share(group(x, NORMAL)):.1f}% without weighting')

print('\nTWO HALVES OF THE SKY (north and south of the Milky Way)')
for m in ('method 1', 'method 2'):
    x = measured(d, m)
    for n, l in ((1, 'north'), (0, 'south')): show(f'{m}, {l}', compare(x[(x.north == n) | outside(x).index.to_series().reindex(x.index).notna()]))

print('\nTEMPERATURES AND MASSES FROM DESI SPECTRA')
for m in ('method 1', 'method 2'): x = measured(d[d.desi_mass > 0], m); show(m, compare(x, mass='desi_mass', teff='desi_teff'))
for m in ('method 1', 'method 2'):
    x = measured(d[d.desi_mass > 0], m); print(f'  {m}, by DESI mass, not corrected: ' + '  '.join(f'{a:.2f}: {k.sum()}/{n.sum()} = {100*np.mean(k/np.maximum(n, 1)):.0f}%' for a in (.55, .60, .65, .70, .75, .80) for n, k in [by_temperature(group(x, (a, round(a + .05, 2)), 'desi_mass'), teff='desi_teff')]))
x = measured(d[d.desi_mass > 0], 'method 1'); x = x[(x.desi_teff >= T_LOW) & (x.desi_teff < T_HIGH)]; g = group(x, MASSIVE, 'desi_mass'); print(f'  DESI mass minus catalogue mass, median: {(x.desi_mass - x.mass).median():.3f}; DESI-massive stars with a catalogue mass below 0.65: {(g.mass < .65).sum()} of {len(g)}')
print('\nCATALOGUE TEMPERATURE AND MASS, ONLY STARS WITH A DESI SPECTRUM OF TYPE DA')
for m in METHODS: x = measured(d, m); show(m, compare(x[(x.desi_type == 'DA') | x.index.isin(outside(x).index)]))
print('\nTEMPERATURES AND MASSES OF VINCENT ET AL. 2024')
for m in METHODS: show(m, compare(measured(d[d.vincent_teff > 0], m), mass='vincent_mass', teff='vincent_teff'))
print('\nTYPES')
g = group(s, MASSIVE); g = g[g.excess1.notna() | g.excess3.notna()]; print(f'  massive strip stars with a DESI type: {g.excess1.notna().sum()} in method 1, of which typed by DESI {(g.excess1.notna() & g.desi_type.notna()).sum()}')
t = g[g.desi_type.notna() & g.excess3.notna()].desi_type; print('  DESI types of the massive strip stars of method 3, which took the type from Gaia spectra alone:', t.value_counts().to_dict())
for label, faint in (('G < 18.5', 18.51), ('G < 18', 18)):
    f = []
    for q in (NORMAL, MASSIVE): y = group(s[s.excess3.notna() & (s.g < faint)], q); k = y.desi_type.dropna(); f.append((k == 'DAH').mean() * y.desi_type.isna().mean()); print(f'  magnetic by DESI, {label}, {q[0]}-{q[1]}: {(k == "DAH").sum()} of {len(k)}; {y.desi_type.isna().sum()} of {len(y)} stars without DESI spectrum')
    print(f'    same share among stars without DESI spectrum, none pulsating: ratio times {(1 - f[0]) / (1 - f[1]):.2f}')
print('\nHIDDEN FIELDS OF 50-1000 kG IN THE H-ALPHA CORES OF DESI SPECTRA (field_test.csv)')
t = pd.read_csv('field_test.csv'); da, big, strip = t.desi_type == 'DA', t.mass >= .70, t.strip_place.between(-.1, 1.1); p = np.linspace(0, 1, 201)
for label, k in (('0.55-0.65', da & ~big), ('0.70-1.30', da & big), ('0.70-1.30, in the strip, quiet', da & big & strip & (t.excess1 < 6)), ('0.70-0.95, in the strip, quiet', da & big & (t.mass < .95) & strip & (t.excess1 < 6)), ('0.70-1.30, in the strip, varying', da & big & strip & (t.excess1 >= 6) & (t.score1 > 2)), ('known magnetic stars', t.desi_type == 'DAH')):
    l = np.log(1 - p[:, None] + p[:, None] * np.exp(t.ln_field[k].values) + 1e-300).sum(1); c = np.cumsum(np.exp(l - l.max())); c /= c[-1]; print(f'  {label:32s} {k.sum():3d} stars: share with a field {p[l.argmax()]:.2f} (68% {p[np.searchsorted(c, .16)]:.2f}-{p[np.searchsorted(c, .84)]:.2f}, 95% below {p[np.searchsorted(c, .95)]:.2f})')

print('\nZTF (green light, 12 mmag or more, 10,000-12,500 K in steps of 500 K)')
z = d[d.ztf_excess.notna() & d.excess1.notna() & (d.g < 17.85)]; r = []
for q in (NORMAL, MASSIVE):
    g = group(z, q); y = (g.ztf_excess >= 12) & (g.ztf_score > 2.5); f = y[g.teff.between(13300, 17100)].mean(); v = [y[(g.teff >= a) & (g.teff < a + 500)] for a in range(10000, 12500, 500)]; r.append((np.mean([i.mean() for i in v]) - f, np.sqrt(sum(i.mean() * (1 - i.mean()) / len(i) for i in v)) / 5, sum(map(len, v))))
print(f'  normal {100*r[0][0]:.0f} +- {100*r[0][1]:.0f}% of {r[0][2]}, massive {100*r[1][0]:.0f} +- {100*r[1][1]:.0f}% of {r[1][2]}: ratio {r[1][0]/r[0][0]:.2f} +- {r[1][0]/r[0][0]*np.hypot(r[0][1]/r[0][0], r[1][1]/r[1][0]):.2f}')

print('\nPLANTED PULSATION, the same strip and strengths at every mass (method 1)')
p = pd.read_csv('planted_stars.csv').rename(columns={'teff_planted': 'teff'}); p['strong'] = (p.excess1 >= 12) & (p.score1 > 3); a, m = (group(p, q) for q in (NORMAL, MASSIVE)); r = average_share(m) / average_share(a)
rng = np.random.default_rng(3); (n1, k1), (n2, k2) = by_temperature(a), by_temperature(m); v = [np.mean(rng.binomial(n2, k2 / n2) / n2) / np.mean(rng.binomial(n1, k1 / n1) / n1) for _ in range(2000)]
print(f'  share recovered: normal {100*average_share(a):.1f}%, massive {100*average_share(m):.1f}%, ratio {r:.2f} (95% {np.percentile(v, 2.5):.2f}-{np.percentile(v, 97.5):.2f})')

print('\nSTARS WITH FAST PHOTOMETRY FROM OTHER AUTHORS')
q = pd.read_csv('published_stars.csv'); k = q.source.str.contains('Guidry')
for n in (1, 2, 3):
    e, sc = f'excess{n}', f'score{n}'; ok = q[e].notna(); y = (q[e] >= 12) & ((q[sc] > (3 if n == 1 else 2.5)) if n < 3 else True)
    print(f'  method {n}: strong in {(y & k).sum()} of {(ok & k).sum()} known pulsators, {(y & ~k).sum()} of {(ok & ~k).sum()} stars not seen to vary; rank correlation with the published strength {spearmanr(q.published_rms_mmag[ok & k], q[e][ok & k]).statistic:.2f}')

print('\nLATER CHECK: a fourth analysis from the raw transits, other data cuts, strength by maximum likelihood (later_check_strip.csv, later_check_outside.csv)')
L = pd.concat([pd.read_csv('later_check_strip.csv'), pd.read_csv('later_check_outside.csv')], ignore_index=True); L['strong'] = (L.strength >= 12) & (L.gain > 4.5); H = L[L.p_hydrogen >= .9]
show('all', compare(H)); show('hot side only', compare(H, side='hot')); show('cool side only', compare(H, side='cool'))
show('G < 18, hot side only', compare(H[H.g < 18], side='hot')); show('G < 18, cool side only', compare(H[H.g < 18], side='cool'))
for label, k in (('G < 18', H.g < 18), ('G 18 to 18.5', H.g >= 18), ('mass error below 0.04', H.mass_err < .04), ('within 150 parsecs', H.distance < 150), ('within 100 parsecs', H.distance < 100), ('35 or more pairs of looks', H.pairs >= 35), ('fewer than 35 pairs', H.pairs < 35)): show(label, compare(H[k]))
k = H.gaia_dr4.map(d.set_index('gaia_dr4').desi_type) == 'DA'; show('hydrogen type confirmed by DESI', compare(H[k | H.index.isin(outside(H).index)]))
show('hydrogen probability 0.5 or more', compare(L)); show('hydrogen probability 0.99 or more', compare(L[L.p_hydrogen >= .99]))
for limit in (8, 20): show(f'limit {limit} mmag', compare(H.assign(strong=(H.strength >= limit) & (H.gain > 4.5))))
t = d.merge(H[['gaia_dr4', 'strength']], on='gaia_dr4'); print('  rank correlation of the strengths with methods 1 to 3:', ', '.join(f"{spearmanr(t.strength, t[f'excess{i}'], nan_policy='omit').statistic:.2f}" for i in (1, 2, 3)))
for m in METHODS: x = measured(d, m); k = x.gaia_dr4.isin(H.gaia_dr4[H.strong]); b = x.gaia_dr4.isin(H.gaia_dr4); y = x.strong & b & x.teff.between(T_LOW, T_HIGH); print(f'  strong in {m} and measured here: {y.sum()}, of which strong here too: {(y & k).sum()}')
