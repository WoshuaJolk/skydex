"""Prints the counts and shares on the page from the tables in this folder. Needs numpy and pandas, no network."""
import numpy as np, pandas as pd
c = pd.read_csv('counts.csv'); s = pd.read_csv('short_signals.csv'); w = pd.read_csv('wrong_star_signals.csv', dtype={'neighbour_GaiaDR4': str})
p = pd.read_csv('pixel_check.csv'); k = pd.read_csv('sky_check.csv')

print('SIGNALS TESTED WITH GAIA DR4 LIGHT CURVES')
b = c[[f'borrowed_{i}' for i in range(1, 6)]]; c['chance'] = b.mean(axis=1)
c['share'] = 100*(c.neighbour - c.chance)/c.tested; c['error'] = 100*np.sqrt(c.neighbour + c.chance/5)/c.tested
print(c[['period_d', 'tested', 'neighbour', 'chance', 'share', 'error', 'listed_star']].round(2).to_string(index=False))
print('tested in all', c.tested.sum(), '| catalogue has 94,933 signals:', f'{c.tested.sum()/94933:.0%}')
print('5-14 d with each set of borrowed periods:', b.iloc[5].tolist())
u = c.iloc[:4]; print('up to 2 d:', u.neighbour.sum(), 'of', u.tested.sum(), 'by chance', round(u.chance.sum(), 1))
u = c.iloc[:5]; print('up to 5 d (the list):', u.neighbour.sum(), 'by chance', round(u.chance.sum(), 1), '| rows in the list', len(w))

print('\n0.1 TO 0.3 DAYS'); t = s[s.gaia != 'not tested']; g = t.gaia.value_counts(); print(g.to_dict(), 'of', len(t)); u = t[t.gaia == 'undecided']; print('undecided and too weak for Gaia (under 5 sigma, or no light curve):', (~(u.gaia_snr >= 5)).sum())
v = s.vsx_neighbour.notna(); x = t[t.vsx_neighbour.notna()]; print('VSX matches in the tested part:', len(x), '| Gaia finds the rhythm on the listed star instead:', (x.gaia == 'listed star').sum()); print('VSX alone, whole catalogue:', v.sum(), 'of', len(s), f'{v.mean():.1%}', '| Gaia or VSX, tested part:', ((t.gaia == 'neighbour') | t.vsx_neighbour.notna()).sum(), f"{((t.gaia == 'neighbour') | t.vsx_neighbour.notna()).mean():.1%}")
cool = (s.Teff < 6500) & s.semi_amp_ppm.between(300, 3000); q = t[cool.loc[t.index]]
print('cooler than 6,500 K and 300-3,000 ppm: Gaia', (q.gaia == 'neighbour').sum(), 'of', len(q), f"{(q.gaia == 'neighbour').mean():.1%}", q.gaia.value_counts().to_dict(), '| VSX', (cool & v).sum(), 'of', cool.sum(), f'{v[cool].mean():.1%}')
n = cool & (s.gaia == 'not tested'); print('   the part of the sky not opened with Gaia: VSX', (n & v).sum(), 'of', n.sum(), f'{v[n].mean():.0%}'); e = s[cool]; print('   listed error of the frequency, median:', (e.eP/e.P_listed**2).median().round(4), 'per day; allowed difference 0.3 of it:', (.3*e.eP/e.P_listed**2).median().round(4))
f = 1/s.P_listed
for tol in (.0007, .003, .007):
    d = np.minimum((1/s.vsx_P - f).abs(), (2/s.vsx_P - f).abs()) < tol; print(f'   VSX, same group, only matches closer than {tol} per day: {(d & cool).sum()} of {cool.sum()} = {(d & cool).sum()/cool.sum():.0%}')

print('\nTIME OF MAXIMUM (cycles between the catalogue and the neighbour in Gaia)')
for n, m in (('0.1-0.3 d', w.P_listed.between(.1, .3)), ('up to 2 d', w.P_listed <= 2)):
    x = w[m]; print(n, x.sense.value_counts().to_dict(), 'of', len(x), '| within 0.1 cycle of 0 or 1/2:', ((x.phase.abs() < .1) | (x.phase.abs() > .4)).sum())
x = w[w.P_listed <= 2]; r = pd.cut(x.sep_arcsec, [0, 42, 63, 84, 126]); print(pd.crosstab(r, x.sense)); print('upside down beyond 63 arcsec:', ((x.sense == 'upside down') & (x.sep_arcsec > 63)).sum(), 'of', (x.sense == 'upside down').sum())

print('\nTHE LIST'); z = w.drop_duplicates('neighbour_GaiaDR4')
print('signals', len(w), 'listed stars', w.TIC.nunique(), 'neighbours', len(z), 'of them in VSX', z.vsx.notna().sum(), '| distance: median', w.sep_arcsec.median(), 'arcsec; neighbour fainter by (G - T, median)', round((w.neighbour_G - w.Tmag).median(), 1))
o = pd.read_csv('listed_star_check.csv'); print('listed stars on which Gaia would show the rhythm at 5 sigma or better:', len(o))
for n, m in (('10 sigma or more', o.expected_sigma >= 10), ('5 to 10 sigma', o.expected_sigma < 10)):
    x = o[m]; print('  ', n, len(x), '| largest L', x.L.max(), 'and amplitude', x.amplitude_ratio.max(), 'of the listed one |', '; '.join(f'L > {k}: {(x.L > k).sum()} found, {(x[f"shifted_L_over_{k}"]/x.shifted_periods).sum():.1f} expected from shifted periods' for k in (3, 4)))

q = w[w.P_listed.between(.1, .3)]; y = q.vsx_type.fillna('').str.split('[|/+:]', regex=True).str[0].isin(['E', 'EA', 'EB', 'EC', 'ED', 'ESD', 'EW'])
print('0.1-0.3 d: neighbour is an eclipsing pair in VSX', y.sum(), 'and its orbit is twice the listed period', (y & ((q.vsx_P/q.P_listed - 2).abs() < .02)).sum(), 'of', len(q))
print(w[w.TIC == 383715654][['TIC', 'P_listed', 'semi_amp_ppm', 'sep_arcsec', 'vsx', 'vsx_type', 'vsx_P', 'phase']].to_string(index=False))

print('\nTESS PIXELS'); m = p.snr > 6; q = p[m]; print(len(p), 'random cases,', m.sum(), 'clear; nearer to the neighbour than to the listed star:', (q.to_neighbour_arcsec < q.to_listed_arcsec).sum(), '| medians', q.to_neighbour_arcsec.median().round(1), q.to_listed_arcsec.median().round(1), 'arcsec | first analysis', p.first_analysis.value_counts().to_dict())
for g, n in (('inverted', 'upside-down'), ('in phase', 'in-step')):
    i = k[k.group == g]; a = (i.sky_phase.abs() < .15) & (i.sky_phase_second.abs() < .15); print(f'sky level in {n} cases:', len(i), 'files, sky in step with the neighbour', a.sum(), 'and above 5 sigma in both measurements', (a & (i.sky_snr > 5) & (i.sky_snr_second > 5)).sum())
