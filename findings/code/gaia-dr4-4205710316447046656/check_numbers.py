"""Rebuilds the quoted numbers from the tables in this folder:  uv run --with numpy,pandas python check_numbers.py"""
import numpy as np, pandas as pd, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda n: pd.read_csv(H + n); rng = np.random.default_rng(1); md = np.median
mad = lambda v: 1.4826*md(np.abs(np.asarray(v) - md(v))); mag = lambda f: 23.9 - 2.5*np.log10(f)


def level(f): f = np.asarray(f); return mag(md(f)), 1.0857*md(rng.choice(f, (2000, len(f))), axis=1).std()/md(f)       # median and its error, in magnitudes


print('== Gaia G, one visit after another')
g = R('gaia_visits.csv'); s = g[g.who == 'star']; a, b = s[s.date <= '2018-08-24'], s[s.date > '2019-08-01']
print(f'to 24 August 2018: {len(a)} visits, median {a.G.median():.3f}, {a.G.min():.3f} to {a.G.max():.3f}')
print('24 August to 11 October 2018:', *(f'{d} {m:.3f}' for d, m in zip(s.date, s.G) if '2018-08-20' < d < '2018-10-12'))
print('19 November 2018: median %.3f' % s[s.date == '2018-11-19'].G.median(), '; earlier visits within 0.05 mag of the median:', int(((a.G - a.G.median()).abs() < .05).sum()), 'of', len(a))
for w in ('star', 'neighbour'):
    q = g[(g.who == w) & (g.date <= '2018-08-24')]; k = q.G_error <= .04; print(f'{w}: scatter to 24 August 2018 {q.G[k].std():.3f} ({k.sum()} visits with errors up to 0.04 mag; all {len(q)}: {q.G.std():.3f})')
for w in ('star', 'neighbour'):
    q = g[g.who == w]; u, v = q[q.date <= '2018-08-24'].G, q[q.date > '2019-08-01'].G; print(f'{w}: change to August-November 2019 {v.median() - u.median():+.3f} +- {1.2533*np.hypot(mad(u)/len(u)**.5, mad(v)/len(v)**.5):.3f}')
v = R('gaia_field_changes.csv').change; print(f'{len(v)} field stars of G 17.3 to 18.9: scatter {mad(v):.4f}, largest fade {v.max():.3f}')

print('\n== Pan-STARRS, 2010 to 2014'); p = R('panstarrs.csv'); p['year'] = (2000 + (p.mjd - 51544.5)/365.25).astype(int)
for b, q in p[p.who == 'star'].groupby('band'): y = q.groupby('year').mag.median(); print(b, len(q), 'measurements, median %.3f, scatter %.3f' % (q.mag.median(), q.mag.std()), 'yearly', y.round(2).to_dict())

f = R('field_stars.csv').set_index('source_id'); T, N = 4205710316447046656, 4205710320763031424; q = f[(f.G < 19.2) & f[['ps_g', 'ps_r', 'ps_i']].notna().all(axis=1)].drop([T, N]); c, y = q.ps_g - q.ps_i, q.G - q.ps_r; k = c.between(.6, 2.4)
for _ in range(5): h = np.polyfit(c[k], y[k], 2); e = y - np.polyval(h, c); k = c.between(.6, 2.4) & (e.abs() < 3*1.4826*e[k].abs().median())
print('Gaia G expected from the Pan-STARRS colours: star %.3f, neighbour %.3f (scatter of %d field stars %.3f)' % (*(f.ps_r[i] + np.polyval(h, f.ps_g[i] - f.ps_i[i]) for i in (T, N)), k.sum(), e[k].std()))
o = a.G.median() - f.ps_r[T] - np.polyval(h, f.ps_g[T] - f.ps_i[T]); k = c.between(.6, 2.4); print(f'   star seen before the fade {o:+.3f} against that; {int((e[k] >= o).sum())} of all {k.sum()} field stars are off by as much in the same sense')

print('\n== ZTF, medians of a year; loss counted from the level before 24 August 2018')
z = R('ztf_images.csv'); z['yr'] = 2000 + (z.mjd - 51544.5)/365.25; z['year'] = z.yr.astype(int); c = R('ztf_control_stars.csv'); L = {}; P = {}
for b in 'rg':
    q = z[z.band == b]; pre = q[q.mjd < 58354.5]; m0, e0 = level(pre.star_ujy); n0 = level(pre.neighbour_ujy)[0]; P[b] = m0; print(f'{b}: {len(q)} pictures; before the fade {m0:.3f} +- {e0:.3f} ({len(pre)} pictures); neighbour {n0:.3f}')
    k = c[c.band == b].set_index('source_id').drop(columns='band'); k.columns = k.columns.astype(int); dev = k.sub(k.median(axis=1), axis=0); near = k.median(axis=1).between(m0 - .4, m0 + 1.2)
    for y in range(2018, 2027):
        w = q[(q.year == y)]; m, e = level(w.star_ujy); n, en = level(w.neighbour_ujy); L[b, y] = m - m0, np.hypot(e, e0)
        print(f'   {y}: {len(w):3d} pictures, star {m:.3f} +- {e:.3f}, loss {m - m0:+.3f} ({100*(1 - 10**(-.4*(m - m0))):.0f}%), neighbour {n - n0:+.3f} +- {en:.3f}; {int(near.sum())} control stars scatter {mad(dev.loc[near, y]):.3f}')
    ps = f['ps_' + b]; o = (k[2018] - ps.reindex(k.index))[ps.reindex(k.index).between(ps[T] - .6, ps[T] + .6)].dropna(); print(f'   before the fade against Pan-STARRS {m0 - ps[T]:+.3f}; {int((o >= m0 - ps[T]).sum())} of {len(o)} stars of similar brightness are off by as much in the same sense')
    d = (k[2026] - k[2025])[near]; A, B = q[(q.yr > 2025.29) & (q.yr < 2025.815)], q[(q.yr > 2026.29) & (q.yr < 2026.815)]; u, v, x, y = level(A.star_ujy), level(B.star_ujy), level(A.neighbour_ujy), level(B.neighbour_ujy)
    print(f'   2026 minus 2025, mid-April to late October only: star {v[0] - u[0]:+.3f} +- {np.hypot(u[1], v[1]):.3f}, neighbour {y[0] - x[0]:+.3f} +- {np.hypot(x[1], y[1]):.3f}, control stars scatter {mad(d):.3f}, largest {d.abs().max():.2f}')
    if b == 'r':
        for t in (2025, 2026): w = q[q.year == t]; mo = ((w.yr % 1)*12).astype(int) + 1; print(f'   {t} by month:', {int(i): round(float(mag(md(v))), 2) for i, v in w.groupby(mo).star_ujy if len(v) > 2})

print('\n== Start of the fade'); z['day'] = z.image.astype(str).str[:8].astype(int)
for u, v in ((20180604, 20180721), (20180804, 20180818)): q = z[(z.band == 'r') & z.day.between(u, v)]; (m, e), (n, en) = level(q.star_ujy), level(q.neighbour_ujy); print(f'   ZTF r, {u} to {v}: {len(q)} pictures, star {m:.3f} +- {e:.3f}, neighbour {n:.3f} +- {en:.3f}')
D = [(q.mjd, mag(q.star_ujy), e) for b, e in (('r', .03), ('g', .06)) for q in [z[(z.band == b) & (z.day < 20181101)]]] + [(q.jd - 2400000.5, q.G, .024) for q in [s[(s.date < '2018-11-01') & (s.G_error <= .04)]]]; days = np.arange(58200, 58373)


def misfit(t0, p):                                     # constant level in each band, then a decline common to all, as (t - t0)^p
    M = np.vstack([np.c_[np.eye(3)[[i]*len(t)], np.clip(t - t0, 0, None)**p]/e for i, (t, _, e) in enumerate(D)]); y = np.concatenate([m/e for _, m, e in D]); return ((y - M @ np.linalg.lstsq(M, y, rcond=None)[0])**2).sum()


for p, n in ((1, 'straight'), (2, 'curved')): x = np.array([misfit(t, p) for t in days]); w = days[x < x.min() + 4]; print(f'   constant, then a {n} decline (Gaia G, ZTF r and g to October 2018): start', *(str(np.datetime64('1858-11-17') + np.timedelta64(int(d), 'D')) for d in (days[x.argmin()], w[0], w[-1])), '(best, 2 sigma range)')

print('\n== Loss in g over loss in r')
for y in range(2019, 2027): (dg, eg), (dr, er) = L['g', y], L['r', y]; print(f'   {y}: {dg/dr:.2f} +- {dg/dr*np.hypot(eg/dg, er/dr):.2f}')
t = R('planted_copies.csv').pivot_table(index=['copy', 'year'], columns='band', values=['planted', 'recovered'])
for y in (2025, 2026):
    d = t.xs(y, level='year') - t.xs(2018, level='year'); q = d.recovered.g/d.recovered.r; print(f'   planted copies, {y}: true {(d.planted.g/d.planted.r).iloc[0]:.2f}, recovered {q.min():.2f} to {q.max():.2f}, median {q.median():.2f}, scatter {q.std():.2f}; r loss planted {d.planted.r.iloc[0]:.2f}, recovered {d.recovered.r.min():.2f} to {d.recovered.r.max():.2f}')


def dust(l, rv):                                       # Cardelli, Clayton & Mathis 1989, l in micron
    x = 1/l
    if x < 1.1: return .574*x**1.61 - .527*x**1.61/rv
    y = x - 1.82; return np.polyval([.32999, -.77530, .01979, .72085, -.02427, -.50447, .17699, 1], y) + np.polyval([-2.09002, 5.30260, -.62251, -5.38434, 1.07233, 2.28305, 1.41338, 0], y)/rv


for rv in (3.1, 5.5): print(f'   ordinary dust, R_V {rv}: g/r {dust(.485, rv)/dust(.645, rv):.2f}, 3.4 micron/r {dust(3.35, rv)/dust(.645, rv):.3f}')

print('\n== Without separating the stars: light missing from a circle of 4.5 pixels around the star, as a share of its light before the fade')
a = R('aperture_seasons.csv'); a = a[a.radius_px == 4.5]
for b in 'rg': F = 10**(-.4*(P[b] - 23.9)); q = a[a.band == b]; print('  ', b, {int(y): f'{100*m/F:.0f} +- {100*e/F:.0f}% (star by star {100*(1 - 10**(-.4*L[b, y][0])):.0f}%)' for y, m, e in zip(q.year, q.missing_ujy, q.error_ujy)})
print('\n== Two other fits, loss in magnitudes'); o = R('other_fits.csv').pivot_table(index='method', columns=['band', 'year'], values='loss_mag')[['r', 'g']]; print(o.round(2).to_string()); print('   g over r, 2025 and 2026:', (o['g']/o['r'])[[2025, 2026]].round(2).to_dict('index')); o = (o['g']/o['r'])[range(2019, 2025)]; y = [L['g', t][0]/L['r', t][0] for t in range(2019, 2025)]; print(f'   g over r, 2019 to 2024, all three fits: {min(o.min().min(), *y):.2f} to {max(o.max().max(), *y):.2f}')

print('\n== WISE, star and neighbour together, against 2014-17'); w = R('unwise_periods.csv'); print(w.to_string(index=False))
v = w[(w.band == 'W1') & (w.period == '2021-24')].iloc[0]; x = v.pair_change_percent/100; q = z[(z.band == 'r') & (z.year >= 2021) & (z.mjd < 60409)]; rl = q.groupby('year').star_ujy.median(); rl = float((mag(rl) - P['r']).mean())
print(f'3.4 micron, 2021-24: loss of the star {-2.5*np.log10(1 + x):.2f} mag if it gave all the light of the pair, {-2.5*np.log10(1 + x/.71):.2f} if it gave 71%, as at 2.1 micron; mean loss in r in the same years {rl:.2f} mag, for which ordinary dust takes {rl*dust(3.35, 3.1)/dust(.645, 3.1):.2f} to {rl*dust(3.35, 5.5)/dust(.645, 5.5):.2f} mag')
