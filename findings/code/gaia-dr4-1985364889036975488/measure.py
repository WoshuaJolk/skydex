"""Prints the numbers of the page and writes sizes.csv and numbers.json. Runs in seconds."""
import json, sys, numpy as np, pandas as pd, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wave import *
rows, num = [], {}
def show(survey, a, b, p, C, n, note=''):
    A, s, ph, sp = size(p, C); L = limit(p, C); rows.append((survey, note, a, b, round(1e3*A, 2), round(1e3*s, 2), round(1e3*L, 1), round(ph, 3), round(sp, 3), n)); num[f'{survey} {note} {a}-{b}'.replace('  ', ' ')] = [round(1e3*A, 2), round(1e3*s, 2), round(1e3*L, 1), round(ph, 3)]
    print(f'{survey:9s} {note:10s} {a:8.2f} to {b:8.2f}: {1e3*A:5.1f} +- {1e3*s:4.1f} mmag, below {1e3*L:4.1f} at 95%; phase {ph:.2f} +- {min(sp, .5):.2f}; {n} points')
t, m, e = gaia(); y = year(t)
for a, b in ((2014.5, 2017.3), (2014.5, 2017.5), (2014.5, 2015.5), (2015.5, 2016.5), (2016.5, 2017.5), (2017.5, 2018.2), (2018.2, 2018.6), (2018.6, 2019.3), (2019.3, 2020.1)):
    k = (y >= a) & (y < b); k &= abs(m - np.median(m[k])) < .06; T, M, E = t[k], m[k], e[k]; out = 0
    while out < 4:      # single wild visits (over 4 times the usual misfit) are left out one by one
        p, C, r, c = fit(T, M, E); z = abs(r/E); i = z.argmax()
        if z[i] < 4*max(1, 1.4826*np.median(z)): break
        T, M, E = (np.delete(q, i) for q in (T, M, E)); out += 1
    show('Gaia G', a, b, p, C, len(T))
    if (a, b) in ((2014.5, 2017.3), (2015.5, 2016.5)):   # would these visits have shown the wave of 2019?
        q = [1e3*np.hypot(*fit(T, r + .026*np.cos(TAU*(F0*(T - ZERO) - x)), E)[0]) for x in np.linspace(0, 1, 60, endpoint=False)]; print(f'            a wave of 26 mmag planted at these visits, any phase, comes back as {min(q):.1f} to {max(q):.1f} mmag')
d = pd.read_csv(H + 'tess.csv')
for s in d.sector.unique():
    p, C, T = tess_wave(s, d); show('TESS', round(float(year(T[0])), 2), round(float(year(T[-1])), 2), p, C, len(T), f'sector {s}')
d = pd.read_csv(H + 'asassn.csv'); S = {'V': [2015.3, 2016.3, 2017.3, 2018.2, 2019.2], 'g': [2018.2, 2019.2, 2020.2, 2021.2, 2022.2, 2023.2, 2024.2, 2025.2, 2026.2, 2027.2]}
def seasons(d, name, show):
    for b in ('V', 'g'):
        v = visits(d[d.band == b]); Y = year(v.t.values)
        for a, q in zip(S[b][:-1], S[b][1:]):
            k = v[(Y >= a) & (Y < q)]; O = pd.get_dummies(k.camera).values.astype(float); p, C, _, _ = fit(k.t.values, k.y.values, k.e.values, O)
            if show: globals()['show']('ASAS-SN', a, q, p, C, len(k), b)
            yield b, a, np.hypot(*p), np.sqrt(np.trace(C)/2), p, C
for _ in seasons(d, '', True): pass
for cam in ('bA', 'bq'):        # the two ASAS-SN telescopes that see this star, each alone
    v = visits(d[(d.band == 'g') & (d.camera == cam)]); Y = year(v.t.values); o = []
    for a in (2019.2, 2020.2, 2021.2, 2023.2, 2025.2, 2026.2): k = v[(Y >= a) & (Y < a + 1)]; A, s_, ph, sp = size(*fit(k.t.values, k.y.values, k.e.values)[:2]); o.append(f'{a:.1f}: {1e3*A:.0f} +- {1e3*s_:.0f} phase {ph:.2f} +- {min(sp, .5):.2f}')
    print(f'            camera {cam} alone, seasons from ' + '; '.join(o))
v = visits(d[d.band == 'g']); Y = year(v.t.values); o = []      # the rhythm left free in every season (within 0.004 per day)
for a in S['g'][:-1]:
    k = v[(Y >= a) & (Y < a + 1)]; O = pd.get_dummies(k.camera).values.astype(float); q = []
    for x in np.arange(-20, 21)*.0002: p, C, r, _ = fit(k.t.values, k.y.values, k.e.values, O, F0 + x); q.append((((r/k.e.values)**2).sum(), x, *size(p, C)[:2]))
    _, x, A, s_ = min(q); o.append(f'{a:.1f}: {1e3*A:.0f} +- {1e3*s_:.0f} at {x:+.4f} per day')
print('            ASAS-SN g with the rhythm left free, seasons from ' + '; '.join(o))
c = pd.read_csv(H + 'asassn_comparison.csv'); z = [(A/s, i, b, a, A) for i, x in c.groupby('star') for b, a, A, s, _, _ in seasons(x, i, False)]; z.sort(reverse=True)
print(f'three comparison stars in ASAS-SN, {len(z)} seasons: the largest wave at this rhythm is {z[0][0]:.1f} times its error ({z[0][4]*1e3:.0f} mmag, star {z[0][1]}, {z[0][2]} from {z[0][3]})')
d = pd.read_csv(H + 'ztf.csv')
for b, a, q in (('zg', 2019.2, 2020.2), ('zr', 2019.2, 2020.2), ('zg', 2023.2, 2024.4)):
    k = d[d.filtercode == b]; k = k[(year(k.bjd_tdb) >= a) & (year(k.bjd_tdb) < q)]; O = pd.get_dummies(k.oid).values.astype(float); g = np.ones(len(k), bool)
    for _ in range(2): p, C, r, _ = fit(k.bjd_tdb.values[g], k.mag.values[g], np.hypot(k.magerr.values[g], .01), O[g][:, O[g].sum(0) > 0]); x = np.zeros(len(k)); x[g] = r; g &= abs(x) < 4*1.4826*np.median(abs(r))
    show('ZTF', a, q, p, C, int(g.sum()), b)
pd.DataFrame(rows, columns=['survey', 'band_or_sector', 'from_year', 'to_year', 'half_size_mmag', 'error', 'below_at_95_percent', 'phase_of_least_light_cycles', 'phase_error', 'points']).to_csv(H + 'sizes.csv', index=False, lineterminator='\n')
# smallest size of the star: Gaia DR4 parallax 0.143 +- 0.013 mas, taken 5 errors and 0.05 mas (zero point) too small, no dust, 10,000 K; and the shortest orbit or spin a star of that size and 2 solar masses allows
dist = 1000/(.1428 + 5*.0130 + .05); L = 10**(-.4*(14.763 - 5*np.log10(dist/10) - .3 - 4.74)); R = np.sqrt(L)/(10000/5772)**2; print(f'distance at least {dist:.0f} pc: radius at least {R:.1f} Suns; nothing can circle it, nor can it spin, in under {.11587*np.sqrt(R**3/2)*1440:.0f} minutes')
for T, c, bc, M in ((6750, .51, 0, 1.6), (9700, 0, -.25, 2.4), (12500, -.12, -.75, 3.4)):      # the same with the dust that its colour (BP-RP 0.51) needs at each temperature; c, bc, M: rough colour, bolometric correction and mass of such a star
    L = 10**(-.4*(14.763 - 5*np.log10(dist/10) - 2*(.51 - c) + bc - 4.74)); R = np.sqrt(L)/(T/5772)**2; print(f'  {T} K: radius at least {R:.1f} Suns, no orbit or spin under {.11587*np.sqrt(R**3/M)*1440:.0f} minutes')
json.dump(num, open(H + 'numbers.json', 'w'), indent=1)
