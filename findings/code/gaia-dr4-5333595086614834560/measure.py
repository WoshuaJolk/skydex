"""Recomputes the numbers of the page from the tables in this folder: python measure.py"""
import json
import numpy as np, pandas as pd
T = 5333595086614834560; out = {}
def plain(v): return [plain(q) for q in v] if isinstance(v, (list, tuple)) else v.item() if hasattr(v, 'item') else v
def put(k, v): out[k] = plain(v); print(f'{k}: {out[k]}')

# 1. Harvard plates. Rows: the star first, then isolated field stars. Values: signal in units of 0.1 (1 = scatter of empty places)
S = pd.read_csv('harvard_signals.csv'); P = pd.read_csv('harvard_plates.csv'); M = S[P.plate].values.astype(float).T/10; B = S.blue.values; F = S.gaia_dr4.values != T; j = int(np.flatnonzero(~F)[0]); yr = P.year.values
seen16 = np.array([np.nanmean(np.where(np.isfinite(m[F & (abs(B - 16) < .25)]), m[F & (abs(B - 16) < .25)] > 3, np.nan)) for m in M]); good = seen16 >= .85


def blue(i):  # blue magnitude of the 25 field stars whose signal on this plate is closest to that of the star
    k = np.flatnonzero(F & (M[i] > 1.5)); k = k[np.argsort(abs(np.log(M[i, k]/M[i, j])))[:25]]; m = np.median(B[k]); return round(m, 1), round(1.4826*np.median(abs(B[k] - m)), 1)


def mean(u): n = np.isfinite(M[u]).sum(0); return np.where(n >= .8*u.sum(), np.nanmean(M[u], 0), np.nan)


for a, b in ((1897, 1898), (1902, 1903), (1904, 1905), (1924, 1925), (1925, 1926), (1926, 1927)):
    put(f'Harvard {a}, plate: signal, blue magnitude, scatter', [(P.plate[i], round(yr[i], 2), round(M[i, j], 1), *blue(i)) for i in np.flatnonzero((yr >= a) & (yr < b) & (M[:, j] > (4 if a > 1920 else 0)))])
print('light centre against the Gaia place of the star, arcsec (east, north), plates with a signal over 8:', [(P.plate[i], float(-P.dx_arcsec[i]), float(P.dy_arcsec[i])) for i in np.flatnonzero(M[:, j] > 8)])
late = good & (yr > 1931.2) & (yr < 1952); early = good & (yr < 1927) & ~((yr > 1903) & (yr < 1907)); e, l = mean(early), mean(late)
put('good plates 1931-1951', int(late.sum())); put('first and last', [round(yr[late].min(), 2), round(yr[late].max(), 2)]); put('of these with the star over 3', int((M[late, j] > 3).sum())); put('mean signal of the star, before 1927 and 1931-51', [round(e[j], 2), round(l[j], 2)])
u = (yr > 1928) & (yr < 1952); put('all plates 1928-1951, highest signal of the star', [int(u.sum()), round(np.nanmax(M[u, j]), 1)])
like = F & (abs(e - e[j]) < 1.2) & np.isfinite(l) & (B < 17.5); r = l[like]/e[like]; put('field stars as strong as the star before 1927', int(like.sum())); put('their later/earlier signal: median, lowest; the star', [round(np.median(r), 2), round(r.min(), 2), round(l[j]/e[j], 2)])
s = (M[late][:, like] > 3).mean(0); put('share of the 1931-51 plates that show them: median, lowest', [round(np.median(s), 2), round(s.min(), 2)])
for a, b in ((17.0, 17.4), (17.4, 17.6), (17.6, 17.8), (17.8, 18.0), (18.0, 18.2)): k = F & (B >= a) & (B < b) & np.isfinite(l); put(f'share of field stars of blue {a}-{b} with a mean signal as low as the star, 1931-51', f'{(l[k] <= l[j]).mean():.3f} of {k.sum()}')
u = (yr > 1928) & (yr < 1931.2); m = mean(u); k = F & (B > 16) & (B < 16.6) & np.isfinite(m); put('thinner plates 1928-31: number, mean signal of the star, median and lowest of field stars of blue 16.0-16.6', [int(u.sum()), round(m[j], 2), round(np.median(m[k]), 2), round(m[k].min(), 2)])

# 2. Guide Star Catalog 2.3 against Gaia (light of all Gaia stars within 4 arcsec added up)
g = pd.read_csv('gsc_field.csv')
for c, b in (('gsc_red_1998', 'gaia_R'), ('gsc_V', 'gaia_V')):
    q = g[g[c].notna() & g[b].between(16.3, 18.3)]; d = q[b] - q[c]; d = d - d.median(); t = q.gaia_dr4 == T; put(f'{c}: stars, brighter than Gaia by (star), next largest, scatter', [len(q), round(d[t].iloc[0], 2), round(d[~t].max(), 2), round(1.4826*d.abs().median(), 2)])
v = g[g.gsc_V.notna() & g.gsc_red_1998.isna()]; put('date of the V plate, from field stars seen only on it', sorted(set(v.epoch)))

# 3. Gaia
G = pd.read_csv('gaia.csv'); n = G[G.which == 'neighbour']; G = G[G.which == 'star']
f = G[G.year < 2015.35]; put('Gaia faint level 2014.65-2015.34: G, BP, RP', [round(f[c].median(), 2) for c in ('G', 'BP', 'RP')])
for a, b in ((2017.0, 2017.1), (2018.15, 2018.3)): q = G[G.year.between(a, b)]; k = q.loc[q.G.idxmin()]; put(f'peak near {k.year:.2f}: G, rise in G, BP, RP', [round(k.G, 2)] + [round(f[c].median() - q[c].median(), 2) for c in ('G', 'BP', 'RP')])
put('faintest G between the two peaks', round(G[G.year.between(2017.2, 2018.1)].G.max(), 2)); put('last Gaia value', [round(G.year.max(), 2), round(G.sort_values('year').G.iloc[-1], 2)]); put('neighbour G, 5% to 95%', [round(float(a), 2) for a in np.percentile(n.G.dropna(), [5, 95])])

# 4. All dates on one scale: magnitudes brighter than Gaia's level of 2014-15 (level per band from G 17.80, BP-RP 1.14; light of the neighbour taken out where the image does not separate it)
x, x2 = 1.14, 2.125; lev = lambda G, x: dict(B=G + .01448 + .6874*x + .3604*x**2 - .06718*x**3 + .006061*x**4, V=G + .02704 - .01424*x + .2156*x**2 - .01426*x**3, R=G + .02275 - .3961*x + .1243*x**2 + .01396*x**3 - .003775*x**4, I=G - .01753 - .76*x + .0991*x**2)
L, NB = lev(17.80, x), lev(17.82, x2); L['J'] = 17.80 - 1.49; NB['J'] = 17.82 - 2.80   # G-J of field stars of the same colour
O = pd.read_csv('other_dates.csv'); alone = lambda m, b, w: -2.5*np.log10(10**(-.4*m) - 10**(-.4*NB[b])) if w and 10**(-.4*m) > 10**(-.4*NB[b]) else m
for c, k in (('brighter_by', 'mag'), ('at_least', 'high'), ('at_most', 'low')): O[c] = [round(L[b] - alone(m, b, w), 2) for m, b, w in zip(O[k], O.band, O.with_neighbour)]
put('level of 2014-15 in blue, V, red, I, J', [round(L[b], 2) for b in 'BVRIJ']); print(O[['date', 'band', 'mag', 'brighter_by', 'at_least', 'at_most', 'image']].to_string(index=False))
i = O[(O.band == 'I') & (O.with_neighbour == 0)].set_index('date').mag; put('fall in I from 1999-01-31 to 2006-03-08, and to the mean of 2021-12 to 2025-06', [round(i['2006-03-08'] - i['1999-01-31'], 1), round(O[(O.year > 2021.9)].mag.mean() - i['1999-01-31'], 1)])
O.to_csv('all_dates_one_scale.csv', index=False); json.dump(out, open('numbers.json', 'w'), indent=1)
