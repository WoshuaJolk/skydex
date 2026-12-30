"""Rebuilds the numbers on the page and chart.csv from the attached tables. Needs numpy and pandas."""
import os
import numpy as np, pandas as pd
here = os.path.dirname(os.path.abspath(__file__)) + '/'
g = pd.read_csv(here + 'gaia_epochs.csv', dtype={'source_id': str}); s, n = g[g.which == 'star'], g[g.which == 'neighbour']
med = s.g_mag.median(); quiet = s[abs(s.g_mag - med) < .1]; dim = s[s.g_mag - med > .1]
print(f'star: {len(s)} passes, median G {med:.3f}, normal scatter {1.4826*abs(quiet.g_mag-quiet.g_mag.median()).median():.4f}')
print('faint passes (MJD, G):', [(round(a, 2), round(b, 2)) for a, b in zip(dim.mjd, dim.g_mag)])
print(f'deepest drop {s.g_mag.max()-med:.2f} mag = {100*(1-10**(-.4*(s.g_mag.max()-med))):.1f}% of the light')
before, after = quiet.mjd[quiet.mjd < dim.mjd.min()].max(), quiet.mjd[quiet.mjd > dim.mjd.max()].min()
print(f'last normal {before:.1f}, first normal again {after:.1f}: at most {after-before:.0f} d; faint passes span {dim.mjd.max()-dim.mjd.min():.0f} d')
m = n[(n.mjd > before) & (n.mjd < after)]
print(f'neighbour during the event: {len(m)} passes, G {m.g_mag.min():.2f}-{m.g_mag.max():.2f}, usual {n.g_mag.median():.2f}')
seen = [bool((abs(s.mjd - t) < .01).any()) for t in m.mjd]
print('neighbour passes in the event with the star itself missing:', [round(t, 2) for t, q in zip(m.mjd, seen) if not q])
tail = dim[dim.g_mag < 18]; print('colour of the shallow part: BP drop %.2f, RP drop %.2f' % (tail.bp_mag.median() - quiet.bp_mag.median(), tail.rp_mag.median() - quiet.rp_mag.median()))
w = pd.read_csv(here + 'neowise_exposures.csv'); w['frame'] = (w.mjd * 2000).round(); w['visit'] = (w.mjd.diff().abs() > 30).cumsum()
for _, v in w.groupby('visit'):
    t = v[v.sep < 3]; print(f'NEOWISE MJD {v.mjd.mean():.0f}: seen in {t.frame.nunique()} of {v.frame.nunique()} exposures, median W1 {t.w1mpro.median():.2f}')
v = pd.read_csv(here + 'neowise_visits.csv'); yr = lambda t: (2000 + (t - 51544.5) / 365.25).round(3)
c = pd.concat([pd.DataFrame(dict(year=yr(s.mjd), star=s.g_mag)), pd.DataFrame(dict(year=yr(n.mjd), neighbour=n.g_mag)), pd.DataFrame(dict(year=yr(v.mjd), infrared=v.w1))]).sort_values('year')
c[c.year < 2020.2].to_csv(here + 'chart.csv', index=False)
