"""Rebuilds the quoted numbers from the tables in this folder:  uv run --with numpy,pandas python check_numbers.py"""
import numpy as np, pandas as pd, os, sys
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H); from wave import average
R = lambda n: pd.read_csv(H + n); rng = np.random.default_rng(1); md = np.median
mad = lambda v: 1.4826*md(np.abs(np.asarray(v) - md(v))); T, N = 4492385055445277312, 4492385059742586240


print('== Gaia G, one visit after another; before = to 11 October 2018, after = from 7 February 2019')
g = R('gaia_visits.csv')
for w in ('star', 'neighbour'):
    q = g[g.who == w]; u, v = q[q.date <= '2018-10-11'].G, q[q.date >= '2019-02-07'].G; print(f'{w}: {len(u)} and {len(v)} visits, {u.median():.3f} -> {v.median():.3f}, change {v.median() - u.median():+.3f} +- {1.2533*np.hypot(mad(u)/len(u)**.5, mad(v)/len(v)**.5):.3f}')
    if w == 'star': print('   medians:', *(f'{a} {b.median():.3f} ({len(b)})' for a, b in (('2014.7-2017.4', q[q.date < '2017-06']), ('Aug 2017-Oct 2018', q[(q.date > '2017-06') & (q.date < '2019')].G) , ('2019', v)) if hasattr(b, 'median') for b in [b.G if hasattr(b, 'columns') else b]), '| last before', q[q.date <= '2018-10-11'].date.max(), 'first after', v.index.size and q[q.date >= '2019-02-07'].date.min())
f = R('gaia_field_changes.csv'); s = u = None; d = g[g.who == 'star']; ch = d[d.date >= '2019-02-07'].G.median() - d[d.date <= '2018-10-11'].G.median(); c = f.change - f.change.median(); print(f'{len(f)} field stars of G {f.G_before.min():.1f} to {f.G_before.max():.1f}: scatter {mad(c):.4f}, largest fade {c.max():.3f}; as large a fade: {int((c >= ch).sum())}, as large a change of either sign: {int((c.abs() >= ch).sum())}')

print('\n== ZTF, mean of a year. Loss = change since 2018, minus the median change of field stars of similar brightness'); z = R('ztf_images.csv'); z['yr'] = 2000 + (z.mjd - 51544.5)/365.25; z['year'] = z.yr.astype(int); c = R('ztf_control_stars.csv'); L = {}; P = {}; Z = {}
for b in 'rg':
    q = z[z.band == b]; w = q[q.year == 2018]; m0, e0 = average(w.star_ujy, w.star_err_ujy); P[b] = m0
    k = c[c.band == b].set_index('source_id').drop(columns='band'); k.columns = k.columns.astype(int); n0 = k[2018][N]; dev = k.sub(k[2018], axis=0); near = k[2018].between(m0 - .7, m0 + 1.4) & (k.index != N); print(f'{b}: {len(q)} pictures; 2018 {m0:.3f} +- {e0:.3f}; {int(near.sum())} field stars of {b} {k[2018][near].min():.1f} to {k[2018][near].max():.1f}')
    for y in range(2018, 2027):
        w = q[q.year == y]; m, e = average(w.star_ujy, w.star_err_ujy); v = dev.loc[near, y]; s = v.median(); l = m - m0 - s; el = np.sqrt(e**2 + e0**2 + mad(v)**2/len(v)); L[b, y] = l, el; Z[b, y] = v - s
        if y > 2018: print(f'   {y}: {len(w):2d} pictures, star {m:.3f}, change {m - m0:+.3f}, field stars {s:+.3f} (scatter {mad(v):.3f}, largest {(v - s).abs().max():.2f}); LOSS {l:.3f} +- {el:.3f} ({100*(1 - 10**(-.4*l)):.0f}%); neighbour 14 arcsec away {k[y][N] - n0 - s:+.3f}')
    d = Z[b, 2026] - Z[b, 2025]; A, B = (average(q[q.year == t].star_ujy, q[q.year == t].star_err_ujy) for t in (2025, 2026)); print(f'   2026 minus 2025: {L[b, 2026][0] - L[b, 2025][0]:+.3f} +- {np.hypot(A[1], B[1]):.3f} (field stars scatter {mad(d):.3f})')
x = np.arange(2018, 2026); print('   mean fall in r from 2018 to 2025: %.3f mag a year; from year to year:' % np.polyfit(x, [L['r', y][0] for y in x], 1)[0], *(f"{L['r', y][0] - L['r', y - 1][0]:+.2f}" for y in range(2019, 2027)))
o = R('other_measurements.csv'); print(o.to_string(index=False))

print('\n== Loss in g over loss in r')
for y in range(2021, 2027): (dg, eg), (dr, er) = L['g', y], L['r', y]; print(f'   {y}: {dg/dr:.2f} +- {dg/dr*np.hypot(eg/dg, er/dr):.2f}')


def dust(l, rv):                                       # Cardelli, Clayton & Mathis 1989, l in micron
    x = 1/l
    if x < 1.1: return .574*x**1.61 - .527*x**1.61/rv
    y = x - 1.82; return np.polyval([.32999, -.77530, .01979, .72085, -.02427, -.50447, .17699, 1], y) + np.polyval([-2.09002, 5.30260, -.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0], y)/rv


for rv in (3.1, 5.5): print(f'   ordinary dust, R_V {rv}: g/r {dust(.485, rv)/dust(.645, rv):.2f}, 3.4 micron/r {dust(3.35, rv)/dust(.645, rv):.3f}')
print('\n== WISE, 3.4 micron, against 2014-18'); w = R('unwise_periods.csv'); print(w.to_string(index=False)); rl = np.mean([L['r', y][0] for y in (2020, 2021, 2022, 2023)])
for l, x, e in zip(w.period, w.star_change_percent, w.field_scatter_percent): print(f'   {l}: {-2.5*np.log10(1 + x/100):+.2f} +- {1.0857*e/(100 + x):.2f} mag')
print(f'   mean loss in r in 2020 to 2023: {rl:.2f} mag, for which ordinary dust takes {100*(1 - 10**(-.4*rl*dust(3.35, 3.1)/dust(.645, 3.1))):.1f} to {100*(1 - 10**(-.4*rl*dust(3.35, 5.5)/dust(.645, 5.5))):.1f}% at 3.4 micron')
print('\n== Pan-STARRS, 2010 to 2014'); p = R('panstarrs.csv'); p['year'] = (2000 + (p.mjd - 51544.5)/365.25).astype(int)
for b, q in p.groupby('band'):
    if b in 'gr': print(b, len(q), 'measurements, median %.3f, scatter %.3f' % (q.mag.median(), q.mag.std()), 'yearly', q.groupby('year').mag.median().round(2).to_dict(), '; ZTF 2018 minus this: %+.3f' % (P[b] - q.mag.median()))
print('\n== Star or quasar'); q = R('quasars.csv'); x = q.motion_over_error; print(f'{len(q)} quasars: motion/error median {x.median():.1f}, largest {x.max():.1f}; the star: {np.hypot(1.3856, 1.2509)/(np.hypot(1.3856*.0812, 1.2509*.0754)/np.hypot(1.3856, 1.2509)):.1f}')
