"""Recomputes the numbers of the page from the attached tables. Run: uv run --with numpy,pandas,scipy python check_numbers.py"""
import numpy as np, pandas as pd
from scipy.stats import fisher_exact
from rule import judge

a = pd.read_csv('all_2851.csv')
s = pd.read_csv('stars.csv')
v = pd.concat([pd.read_csv('visits_1.csv'), pd.read_csv('visits_2.csv')])
h = pd.read_csv('sdss_halpha.csv')
z = pd.read_csv('ztf.csv')

print('hot stars that pass the rule:', len(a), '| Magellanic Clouds', (a.outcome == 'Magellanic Clouds').sum(), '| Milky Way', (a.outcome != 'Magellanic Clouds').sum())
print(a.outcome.value_counts().to_string())

ok = 0
for i, t in v.groupby('star'):
    r = judge(t[['days', 'g', 'bp', 'rp', 'ebp', 'erp']].to_numpy(), int(s.source_id[s.star == i].iloc[0]) % 2 ** 31)
    ok += r['redder']
print('\nstars on the list:', len(s), '| rule passed again here from the attached visits:', ok)
print('types', s.gaia_type.value_counts().to_dict(), '| G', s.g_mag.min(), 'to', s.g_mag.max(), '| visits, median', s.n_visits.median())
print('brightness range: median', round(s.range_g.median(), 2), '| 10% to 90%', s.range_g.quantile([.1, .9]).round(2).tolist())
print('slope: median', round(s.slope.median(), 2), '| 10% to 90%', s.slope.quantile([.1, .9]).round(2).tolist())
print('not in the AAVSO variable star index:', s.vsx_type.isna().sum())
print('another star within 5 arcsec, at most 1 mag fainter:', s.similar_star_arcsec.notna().sum(), '| of the stars with net H-alpha emission:', (s.similar_star_arcsec.notna() & (s.sdss_net_emission == True)).sum())
print('Gaia DR4 variability class:', s.gaia_dr4_variable_class.fillna('none').value_counts().to_dict())

print('\nH-alpha in SDSS DR20 (signal to noise 8 or better)')
g = h[(h.sn >= 8) & h.ew_A.notna()].groupby(['group', 'source_id']).agg(net=('net_emission', 'any'), ew=('ew_A', 'median'), rix=('rix2026_ew_A', 'first')).reset_index()
t = {}
for n, q in g.groupby('group'):
    t[n] = [q.net.sum(), (~q.net).sum()]
    print(f'  {n:10s} net emission {q.net.sum()} of {len(q)} ({q.net.mean():.0%}); median width {q.ew.median():.1f} A; in the table of Rix et al. {q.rix.notna().sum()}, of which below -0.5 A {(q.rix < -.5).sum()}')
print('  chance of such a difference (Fisher):', f"{fisher_exact([t['list'], t['comparison']])[1]:.1g}")
hot = h.drop_duplicates('source_id').set_index('source_id').rix2026_teff_K
g['teff'] = g.source_id.map(hot)
print('  median temperature of Rix et al.:', g.groupby('group').teff.median().to_dict(), '| comparison stars below 13,000 K:', ((g.group == 'comparison') & (g.teff < 13000)).sum())
w = {n: [q.net.sum(), (~q.net).sum()] for n, q in g[g.teff > 13000].groupby('group')}
print('  above 13,000 K only: list', w['list'][0], 'of', sum(w['list']), '| comparison', w['comparison'][0], 'of', sum(w['comparison']), '| chance', f"{fisher_exact([w['list'], w['comparison']])[1]:.1g}")
q = g[g.rix.notna()]
q = q[q.group == 'list']
print('  our widths against Rix et al., list stars: correlation', round(np.corrcoef(q.ew, q.rix)[0, 1], 3), 'median difference', round((q.ew - q.rix).median(), 2), 'A, stars', len(q))
q = h[h.line_kms.notna()].groupby('source_id').agg(w=('line_kms', 'median'), i=('instrument_kms', 'median'), n=('nii_6585_ew_A', 'median'))
print('  emission lines of the list: stars', len(q), '| wider than 230 km/s:', (q.w > 230).sum(), '| the others:', q.w[q.w <= 230].round().tolist(),
      '| instrument', round(q.i.min()), 'to', round(q.i.max()), 'km/s | [N II] emission below -0.5 A:', (q.n < -.5).sum())
e = s.gaia_dr4_ha_ew_nm / s.gaia_dr4_ha_ew_err_nm
print("Gaia DR4's own H-alpha width: emission at 3 errors", (e < -3).sum(), 'of', e.notna().sum(), '| absorption', (e > 3).sum())
r = s.rix2026_ha_ew_A < -.5
print('H-alpha width in emission in a public table: Gaia DR4 at 3 errors', (e < -3).sum(), '| Rix et al. below -0.5 A', r.sum(), '| either', ((e < -3) | r).sum())
k = s[(s.rix2026_teff_K.notna())]
print('temperature of Rix et al.: stars', len(k), 'median', k.rix2026_teff_K.median(), 'K, lowest', k.rix2026_teff_K.min())

print('\nZTF (6 or more common visits):', len(z), 'stars | same direction', (z.rank_correlation > 0).sum(), '| rank correlation above 0.7:', (z.rank_correlation > .7).sum(),
      '| paired with another star of the list:', (z.rank_correlation_other_star > .7).sum(), 'of', z.rank_correlation_other_star.notna().sum())
