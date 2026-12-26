"""check_numbers.py: works out every number quoted on the page from the tables in this folder (numpy, pandas)"""
import numpy as np, pandas as pd
mag = lambda f: 23.9 - 2.5*np.log10(f)                       # microjansky to AB magnitude
wm = lambda x: (x.flux_uJy/x.err_uJy**2).sum()/(1/x.err_uJy**2).sum()
z, z2, em, al = (pd.read_csv(f'ztf_{n}.csv') for n in ('images', 'second_fit', 'empty_places', 'alerts'))

print('1. VISIBLE LIGHT, faint state (after 19 June 2024)')
old = {b: wm(z[(z.band == b) & (z.mjd > 58600) & (z.mjd < 59170)]) for b in 'gri'}; old2 = {b: wm(z2[(z2.band == b) & (z2.mjd < 59170)]) for b in 'gri'}
for b in 'gri':
    x = z[(z.band == b) & (z.mjd > 60480)]; f = wm(x); s = em[em.band == b].mean_flux_uJy.std(); y = z2[(z2.band == b) & (z2.mjd > (60480 if b == 'i' else 60670))]; f2 = wm(y)
    print(f'  {b}: fit 1: {len(x)} images, {f:.1f} +- {s:.1f} uJy = {mag(f):.2f} +- {1.0857*s/f:.2f}, before {mag(old[b]):.2f}, faded by {mag(f)-mag(old[b]):.2f} mag, {100*f/old[b]:.0f}% left; fit 2: {len(y)} images, {f2:.1f} uJy = {mag(f2):.2f}, faded by {mag(f2)-mag(old2[b]):.2f} mag')
for a, b_, n in ((60480, 60800, 'Jul 2024 - Feb 2025'), (60800, 60950, 'May - Sep 2025'), (60950, 61150, 'Oct 2025 - Feb 2026'), (61150, 61400, 'June 2026')):
    x = z[(z.band == 'r') & (z.mjd > a) & (z.mjd < b_)]; f = wm(x); e = (1/x.err_uJy**2).sum()**-.5; print(f'  r {n}: {len(x)} images, {mag(f):.2f} (formal +- {1.0857*e/f:.2f})')

x = z[(z.band == 'r') & (z.mjd > 60440) & (z.mjd < 60480)]; print(f'  r 16 May - 10 June 2024: {len(x)} images, {wm(x):.1f} +- {(1/x.err_uJy**2).sum()**-.5:.1f} uJy, {100*wm(x)/old["r"]:.1f}% left; first g image after February 2024:', z[(z.band == 'g') & (z.mjd > 60400)].utc.iloc[0])
x = z[(z.band == 'r') & (z.mjd > 60480)]; bad = ['2024-11-18 06:51', '2024-12-29 04:24', '2025-01-04 04:30']; f = wm(x[~x.utc.isin(bad)]); print(f"  r image of 29 December 2024 (cosmic-ray hit): {100*x[x.utc == bad[1]].flux_uJy.iloc[0]/old['r']:.0f}% of the 2019 light; without the three spoiled r images the faint level is {f:.1f} uJy = {mag(f):.2f}, faded by {mag(f)-mag(old['r']):.2f} mag, {100*f/old['r']:.1f}% left")

print('2. SHORT DIPS BEFORE THE LASTING FADE (share of the 2019 light)')
for d in ('2023-12-09', '2023-12-11', '2023-12-13', '2024-02-11', '2024-02-13', '2024-02-15', '2024-02-18'):
    x = z[z.utc.str.startswith(d) & z.band.isin(['g', 'r'])]
    for r in x.itertuples(): print(f'  {r.utc} {r.band}: {r.flux_uJy:6.1f} +- {r.err_uJy:.1f} uJy, {100*r.flux_uJy/old[r.band]:4.0f} +- {100*r.err_uJy/old[r.band]:.0f}%; {r.field_stars} field stars at {r.field_star_ratio:.2f} of normal')
print('  the same images measured with a second program:'); d2 = pd.read_csv('ztf_dips_second_fit.csv')
for r in d2.itertuples(): print(f'  {r.utc} {r.band}: {r.flux_uJy:6.1f} +- {r.err_uJy:.1f} uJy, {100*r.flux_uJy/old2[r.band]:4.0f} +- {100*r.err_uJy/old2[r.band]:.0f}%')
print('  the same images, plain sum in a 2 arcsec circle:'); d3 = pd.read_csv('ztf_dips_aperture.csv')
for r in d3[d3.date.isin(['2023-12-09', '2023-12-11', '2023-12-13', '2024-02-11', '2024-02-13', '2024-02-15', '2024-02-18'])].itertuples(): print(f'  {r.date} {r.band}: {r.percent_of_2019:4.0f} +- {r.err_percent:.0f}%')
print('  the same nights in the ZTF alerts (software of the survey itself):'); print(al[al.utc.str[:10].isin(['2023-12-09', '2023-12-11', '2023-12-13', '2024-02-11', '2024-02-13', '2024-02-15'])].drop(columns='mjd').to_string(index=False))

print('  dimming in g over dimming in r, both in magnitudes (1.0 = grey, about 1.3 = ordinary interstellar dust):')
for d in ('2023-12-09', '2023-12-13', '2024-02-13'):
    x = z[z.utc.str.startswith(d)].set_index('band'); a = {b: mag(x.flux_uJy[b]) - mag(old[b]) for b in 'gr'}; e = {b: 1.0857*x.err_uJy[b]/x.flux_uJy[b] for b in 'gr'}; q = a['g']/a['r']; print(f"  {d}: {a['g']:.2f} / {a['r']:.2f} = {q:.2f} +- {q*np.hypot(e['g']/a['g'], e['r']/a['r']):.2f}")
f = {b: mag(wm(z[(z.band == b) & (z.mjd > 60480)])) - mag(old[b]) for b in 'gr'}; ge = {b: 1.0857*em[em.band == b].mean_flux_uJy.std()/wm(z[(z.band == b) & (z.mjd > 60480)]) for b in 'gr'}; print(f"  lasting fade: {f['g']:.2f} +- {ge['g']:.2f} / {f['r']:.2f} +- {ge['r']:.2f} = {f['g']/f['r']:.2f} +- {f['g']/f['r']*np.hypot(ge['g']/f['g'], ge['r']/f['r']):.2f}")

print('3. SPHEREx, August 2025 to September 2026, mean over 3.8 to 5.0 micron')
s = pd.read_csv('spherex.csv'); ov = pd.read_csv('other_values.csv').set_index('item')
v = pd.read_csv('wise_visits.csv'); v['jan'] = v.date.str[5:7].astype(int) < 6; v['pre'] = v.date < '2021-09'
q = v[(v.fit == 1) & v.pre & (v.band == 'W2')].groupby(['place', 'jan']).flux_uJy.mean().groupby('place').mean(); w2 = {1: (q[0], q[1:].std()), 3: tuple(ov.loc['wise_w2_before_fit3', ['value', 'error']].astype(float))}; w2[2] = w2[1]   # fit 2 has no WISE level of its own: compared with that of fit 1
for k in (1, 2, 3):
    x = s[(s.fit == k) & (s.from_um > 3.7)]; n = x.from_um.nunique(); t = x[x.kind == 'target'].flux_uJy.mean(); g = x[x.kind == 'empty'].groupby('place').flux_uJy.agg(['mean', 'size']); g = g[g['size'] == n]['mean']; c = x[(x.kind == 'star') & x.place.between(17, 31) & (x.expected_uJy < 1300)].assign(d=lambda y: y.flux_uJy - y.expected_uJy).groupby('place').d.agg(['mean', 'size']); c = c[c['size'] == n]['mean']
    rms = lambda y: np.sqrt((y**2).mean()); S = max(rms(g), c.std() if len(c) else 0) if k < 3 else ov.value['spherex_err_fit3_3.8-4.99']; o, oe = w2[k]; E = [*(E if k > 1 else []), *g]
    print(f'  fit {k}: {t:.0f} +- {S:.0f} uJy ({t/S:.1f} sigma above zero); {len(g)} empty places mean {g.mean():+.0f}, scatter {g.std():.0f}, highest {g.max():+.0f}; ' + (f'{len(c)} known stars, measured minus expected {c.mean():+.0f}, scatter {c.std():.0f}' if len(c) else 'known stars came back at 1.07 to 1.08 of the expected flux, divided out'))
    print(f'         against WISE at 4.6 micron before the fade ({o:.0f} +- {oe:.0f}): {t/o:.1f} times, {(t-o)/np.hypot(S, oe):.1f} sigma; if it had faded like r (to 5%) it would show {.05*o:.0f} uJy')
for k in (1, 2, 3):
    x = s[(s.fit == k) & (s.from_um > 3.7)]; t = x[x.kind == 'target'].flux_uJy.mean(); o, oe = w2[k]; room = o - 115; S = {1: 60, 2: 54, 3: 49}[k]; print(f'  a steady neighbour, fit {k}: WISE before the fade {o:.0f} minus about 115 expected from the star itself leaves {room:.0f} +- {oe:.0f}; the SPHEREx flux is {t - room:.0f} +- {np.hypot(S, oe):.0f} above that ({(t - room)/np.hypot(S, oe):.1f} sigma)')
print(f'  empty places in the three fits together: {len(E)} values, highest {max(E):+.0f} uJy')
c = ov.value[ov.index.str.startswith('wise_w2_star')]; print(f'  WISE 4.6 micron, fit 3: {len(c)} field stars came back at {c.min():.2f} to {c.max():.2f} of the expected flux, median {c.median():.2f}')
t = pd.read_csv('spherex_passes.csv'); t = t[t.kind == 'target'].groupby('pass').agg(f=('flux_uJy', 'mean'), e=('err_uJy', lambda e: np.sqrt((e**2).sum())/len(e))); print('  fit 2, single passes:', '; '.join(f'{i} {r.f:.0f} (formal +- {r.e:.0f})' for i, r in t.iterrows()))
t = pd.read_csv('spherex_position.csv')
for (k, a, b), x in t.groupby(['fit', 'from_um', 'to_um']): m = x.loc[x.formal_sigma.idxmax()]; print(f'  position, fit {k:.0f}, {a} to {b} micron: strongest {m.east_arcsec:+.0f} arcsec east, {m.north_arcsec:+.0f} north of the star (steps of {2 if k == 2 else 3} arcsec)')
q = pd.read_csv('spherex_difference.csv'); q = q[((q.from_um == 3.82) & (q.to_um == 4.42)) | ((q.from_um == 4.42) & (q.to_um == 5.02))]; e = q[q.kind == 'empty'].groupby('place').flux_uJy.mean(); c = q[q.kind == 'star']; print(f"  August minus January images, no halo model: {q[q.kind == 'target'].flux_uJy.mean():.0f} +- {np.sqrt((e**2).mean()):.0f} uJy; {len(e)} other places on the ring, highest {e.max():+.0f}; known stars, found/expected:", ', '.join(f'{a}/{b}' for a, b in zip(c.flux_uJy, c.expected_uJy)))
c = ov.value[ov.index.str.startswith('spherex_difference_no_star')]; print(f'  the same with no other star removed: {c.mean():.0f} uJy')
for k in (1, 2): x = s[(s.fit == k) & (s.from_um > 2.9) & (s.kind == 'target')]; print(f'  fit {k}, wider band 3.0 to 5.0 micron: {x.flux_uJy.mean():.0f} uJy')
x = s[(s.to_um < 1.13)]; print('  below 1.1 micron:', '; '.join(f"fit {k}: {y[y.kind == 'target'].flux_uJy.mean():.0f} uJy of {y[y.kind == 'target'].expected_uJy.mean():.0f}" for k, y in x.groupby('fit')))

print('4. WISE on 17 January 2024, change against the visits of other Januaries before the fade')
for k in (1, 2):
    J = 0
    for b in ('W1', 'W2'):
        x = v[(v.fit == k) & (v.band == b)].pivot(index='place', columns='date', values='flux_uJy'); last = [c for c in x if c.startswith('2024-01')][0]; pre = [c for c in x if c < '2021-09' and int(c[5:7]) < 6]
        ch = x[last] - (x[pre].mean(axis=1) if k == 1 else 0); own = x.loc[0, pre].std(); p = ch[1:]; r = np.sqrt((p**2).mean()); J = J + ch/r; print(f'  fit {k} {b}: {ch[0]:+.0f} uJy; {len(p)} empty places scatter {r:.0f}, highest {p.max():+.0f}; the star itself scattered by {own:.0f} in {len(pre)} earlier Januaries')
    print(f'  fit {k} both bands together: {J[0]/2**.5:.1f}; empty places scatter {(J[1:]/2**.5).std():.1f}, highest {J[1:].max()/2**.5:.1f}')
r = z[(z.band == 'r') & (z.mjd > 60324) & (z.mjd < 60328)]; print('  r on 16 and 18 January 2024: faded by', ', '.join(f'{mag(f)-mag(old["r"]):.2f}' for f in r.flux_uJy), 'mag')

print('5. HOW BRIGHT A STAR IT WAS (Gaia DR4: G 17.727, parallax 0.489 +- 0.068 mas, extinction A_G 0.94)')
for p, n in ((.489, 'parallax as given'), (.489 - 3*.068, '3 sigma smaller')): print(f'  {n}: {1000/p:.0f} pc, absolute G {17.727 - 5*np.log10(100/p) - .94:.1f}')
