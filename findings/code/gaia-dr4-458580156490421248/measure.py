"""measure.py: every measured number of the page, from the tables in this folder. Prints them and writes results.json.

    uv run --with numpy,pandas python measure.py"""
import json, numpy as np, pandas as pd
R = {}; yr = lambda m: 2000+(np.asarray(m, float)-51544.5)/365.25; mad = lambda v: 1.4826*np.nanmedian(np.abs(np.asarray(v)-np.nanmedian(v)))
import datetime as dt
day = lambda m: (dt.date(1858, 11, 17)+dt.timedelta(days=int(np.floor(m)))).isoformat()
plain = lambda v: [plain(x) for x in v] if isinstance(v, (list, tuple)) else v.item() if hasattr(v, 'item') else v
def put(k, v): R[k] = plain(v); print(f'{k}: {R[k]}')
np.seterr(invalid='ignore')


# 1. NEOWISE (3.4 and 4.6 micron). Mean flux per visit; the common drift of the field stars is divided out
S = pd.read_csv('neowise_star.csv'); v = np.concatenate([[0], np.cumsum(np.diff(S.mjd) > 30)]); mj = S.groupby(v).mjd.mean().values; first, last = S.groupby(v).mjd.min().values, S.groupby(v).mjd.max().values; nv = len(mj); jump = 58600
pre, post = np.where(mj < jump)[0], np.where(mj > jump)[0]; peak = post[0]; rest = post[1:]; put('NEOWISE visits', nv); put('last visit before', [day(first[pre[-1]]), day(last[pre[-1]])]); put('first bright visit', [day(first[peak]), day(last[peak])]); put('last NEOWISE visit', day(mj[-1]))
V = pd.DataFrame(dict(mjd=mj.round(1), year=yr(mj).round(3)))
for b, k, sig in (('w1', 0, 'w1sigmpro'), ('w2', 1, 'w2sigmpro')):
    T = pd.read_csv(f'neowise_field_{b}.csv'); F = T[[str(i) for i in range(nv)]].to_numpy(); L = F/np.nanmedian(F, axis=1)[:, None]; me = np.where(T.name == 'target')[0][0]; other = T.name != 'target'
    drift = np.nanmedian(L[other & T.w1mpro.between(13, 14.5)], axis=0); F = F/drift; ok = S[S.mm.astype(str).str.zfill(2).str[k] == '0'] if S.mm.dtype == object else S[S.mm.astype(str).str.zfill(2).str[k] == '0']; vv = v[ok.index]
    f = np.array([ok[b+'flux'][vv == i].mean() for i in range(nv)])/drift; e = np.array([ok[b+'flux'][vv == i].std()/np.sqrt((vv == i).sum()) for i in range(nv)])/drift
    g = ok[ok[sig].notna() & (ok[b+'flux'] > 0)]; zp = np.median(g[b+'mpro']+2.5*np.log10(g[b+'flux'])); mag = lambda x: zp-2.5*np.log10(x)
    V[b], V['e_'+b] = mag(f).round(3), (1.0857*e/f).round(3); a, ea = f[pre].mean(), f[pre].std(ddof=1)/np.sqrt(len(pre)); z, ez = f[rest].mean(), f[rest].std(ddof=1)/np.sqrt(len(rest))
    dm = lambda x, ex: (round(-2.5*np.log10(x/a), 3), round(1.0857*np.hypot(ex/x, ea/a), 3)); put(b+' level 2014 to Jan 2019', [round(mag(a), 3), round(1.0857*ea/a, 3)]); put(b+' brightest visit', V[b][peak]); put(b+' change at the brightest visit', dm(f[peak], e[peak])); put(b+' change 2020 to 2024', dm(z, ez)); put(b+' Jan 2019 visit against the ten before', [round(-2.5*np.log10(f[pre[-1]]/f[pre[:-1]].mean()), 3), round(1.0857*np.hypot(e[pre[-1]]/f[pre[-1]], f[pre[:-1]].std(ddof=1)/np.sqrt(len(pre)-1)/f[pre[:-1]].mean()), 3)])
    put(b+' scatter of the old visits about their mean, chi2', [round((((f[pre]-a)/e[pre])**2).sum(), 1), len(pre)-1])
    near = other & (T.w1mpro-15.07).abs().lt(.5); D = -2.5*np.log10(np.nanmean(F[:, post], axis=1)/np.nanmean(F[:, pre], axis=1)); t = -2.5*np.log10(f[post].mean()/a); P = -2.5*np.log10(F[:, peak]/np.nanmean(F[:, pre], axis=1))
    put(b+' all visits after against before: star, field stars within 0.5 mag, their scatter, largest change, number changed as much', [round(t, 3), int(near.sum()), round(mad(D[near]), 3), round(np.nanmax(np.abs(D[near])), 3), int((np.abs(D[near]) >= abs(t)).sum())]); put(b+' brightest visit: field stars that rose as much', int((P[near] <= -2.5*np.log10(f[peak]/a)).sum())); put(b+' drift per visit, smallest and largest', [round(drift.min(), 3), round(drift.max(), 3)]); R['_'+b] = (a, ea, f[peak], e[peak], z, ez, zp)
V.to_csv('neowise_visits.csv', index=False)
q = S[S.w1sigmpro.notna()]; 
for n, k in (('before', q.mjd < jump), ('after', q.mjd > jump)): put(f'centre of the 3.4 micron light {n}, arcsec east and north of the star', [round(q[k].dx.mean(), 2), round(q[k].dy.mean(), 2), round(max(q[k].dx.std(), q[k].dy.std())/np.sqrt(k.sum()), 2)])

(x0, y0, _), (x1, y1, s1) = (R[f'centre of the 3.4 micron light {n}, arcsec east and north of the star'] for n in ('before', 'after')); k = 10**(-.4*R['w1 all visits after against before: star, field stars within 0.5 mag, their scatter, largest change, number changed as much'][0]); put('centre of the added 3.4 micron light, arcsec east and north, error', [round((k*x1-x0)/(k-1), 2), round((k*y1-y0)/(k-1), 2), round(np.hypot(k*s1, _)/(k-1), 2)])

# 2. temperature of the added light if it is one black body (Vega zero points of Jarrett et al. 2011); without and with the reddening of A_V 1.7 mag
h = 14387.77; l1, l2, z1, z2 = 3.3526, 4.6028, 309.54, 171.787; B = lambda l, T: 1/l**3/np.expm1(h/l/T); Tg = np.arange(300, 5000, 5.); rat = B(l2, Tg)/B(l1, Tg); rng = np.random.default_rng(1); W1, W2 = R.pop('_w1'), R.pop('_w2')
def temp(i, corr, base2=None):
    n = 40000; j = lambda W, s, k: (rng.normal(W[k], W[k+1], n))*10**(-.4*W[6]); a = z1*(j(W1, 1, i)-j(W1, 1, 0)); b = z2*(j(W2, 2, i)-(j(W2, 2, 0) if base2 is None else 10**(-.4*rng.normal(*base2, n)))); return [int(x) for x in np.percentile(np.interp(-b/a*corr, -rat, Tg), [16, 50, 84])]
red = 10**(.4*1.7*(.045-.06)); put('temperature Aug 2019, no reddening', temp(2, 1)); put('temperature Aug 2019, A_V 1.7', temp(2, red)); put('temperature Aug 2019, A_V 1.7, old 4.6 micron level from CatWISE2020 (15.167 +- 0.031)', temp(2, red, (15.167, .031))); put('temperature 2020 to 2024, A_V 1.7', temp(4, red)); put('temperature 2020 to 2024, no reddening', temp(4, 1)); put('temperature 2020 to 2024, A_V 1.7, old 4.6 micron level from CatWISE2020', temp(4, red, (15.167, .031)))

# 3. visible light: Gaia DR4 and ZTF
g = pd.read_csv('gaia_star.csv'); k = g.mjd < jump; put('Gaia span before', [day(g.mjd.min()), day(g.mjd[k].max())]); put('Gaia G before: transits, median, scatter, largest distance from the median', [int(k.sum()), round(g.G[k].median(), 3), round(g.G[k].std(), 3), round((g.G[k]-g.G[k].median()).abs().max(), 3)]); put('Gaia typical single error', round(g.e_G[k].median(), 3)); put('Gaia G faintest', [round(g.G.max(), 2), day(g.mjd[g.G.idxmax()])])
Z = pd.read_csv('ztf_star.csv'); r = Z[Z.band == 'zr']; put('ZTF span', [day(r.mjd.min()), day(r.mjd.max())]); N = r.assign(n=np.floor(r.mjd)).groupby('n').mag.agg(['median', 'size']); put('ZTF r nights', len(N)); old = N[N.index < 58620]; lev = old['median'].median(); put('ZTF r before 17 May 2019: nights, median, scatter, faintest night', [len(old), round(lev, 3), round(old['median'].std(), 3), round(old['median'].max(), 2)])
new = N[N.index > 58640]; m2 = new[new['size'] >= 2]; put('first night more than 0.3 mag fainter (two exposures or more)', day(m2.index[m2['median']-lev > .3][0])); 
gap = N[(N.index >= 58600) & (N.index < 58665)]; print('  nights around the start:', ' '.join(f'{day(a)[5:]}:{b:.2f}' for a, b in gap['median'].items()))
for n, a, b in (('dip 1', 58640, 58690), ('dip 2', 58690, 58780), ('2024', 60500, 60680), ('last season', 60800, 61100)):
    w = m2[(m2.index >= a) & (m2.index < b)]['median']; put(f'{n}: faintest night of two or more exposures, loss', [day(w.idxmax()), round(w.max(), 2), round(w.max()-lev, 2)]); put(f'{n}: median of its five faintest nights, loss', round(w.nlargest(5).median()-lev, 2))
put('last ZTF nights in the release', [(day(a), round(b, 2)) for a, b in N['median'].tail(6).items()]); put('share of nights since June 2019 more than 0.3 mag fainter', round(((new['median']-lev) > .3).mean(), 2)); w = N[(N.index >= np.floor(first[peak])-7) & (N.index <= last[peak]+7)]['median']; put('ZTF r in the days around the brightest infrared visit, loss', [len(w), round(w.median()-lev, 2)]); after = N[N.index > 58820]['median']; put('median loss Dec 2019 onwards', round(after.median()-lev, 2))
A = pd.read_csv('ztf_alerts.csv'); A = A[(A.band == 'r') & (A.sigmapsf_corr < 1)].assign(n=lambda d: np.floor(d.mjd)).groupby('n').magpsf_corr.median(); both = (A-N['median']).dropna(); put('ZTF alerts against the release, r: common nights, median difference, scatter', [len(both), round(both.median(), 2), round(mad(both), 2)]); w = A[A.index > N.index.max()]-both.median()-lev; put('alert nights after the release', [len(w), day(w.index.min()), day(w.index.max())])
w = w[(w.index >= 61003) & (w.index < 61032)]; put('alerts 24 Nov to 22 Dec 2025: nights, median loss, smallest, largest', [len(w), round(w.median(), 2), round(w.min(), 2), round(w.max(), 2)]); put('last alert night, loss', [day(A.index.max()), round(A.iloc[-1]-both.median()-lev, 2)])
H = pd.read_csv('ztf_field_r.csv').set_index('name'); H = H[(H['r_before_17_May_2019']-lev).abs() < 1]; c = H.drop('target')
for k in ('Aug_to_Oct_2019', 'Sep_to_Oct_2024', 'Aug_to_Oct_2025'): x = H['r_'+k]-H['r_before_17_May_2019']; put(f'ZTF r loss {k}: star, field stars within 1 mag, their median, largest loss', [round(x['target'], 2), len(c), round(x.drop('target').median(), 3), round(x.drop('target').max(), 2)])
x = H['share_of_later_nights_over_0.3_mag_fainter']; put('share of nights since June 2019 over 0.3 mag fainter: star, median and largest of the field stars', [round(x['target'], 2), round(x.drop('target').median(), 3), round(x.drop('target').max(), 2)])
for n, a, b in (('16 to 31 Aug 2019', 58711, 58727), ('Sep to Oct 2024', 60554, 60615), ('Jan 2020 to Jan 2024', 58849, 60341)): w = N[(N.index >= a) & (N.index < b)]['median']; put(f'ZTF r {n}: nights, median loss, faintest night', [len(w), round(w.median()-lev, 2), round(w.max()-lev, 2)])

# 4. H-alpha in IPHAS DR2 (2003-11-04, two pointings)
I = pd.read_csv('iphas_stars.csv')
for n, r_, i_, a_, er, eh in (('pointing 1', 'r', 'i', 'ha', 'rErr', 'haErr'), ('pointing 2', 'r2', 'i2', 'ha2', 'rErr2', 'haErr2')):
    t = I.iloc[0]; q = I[(I.sep > 2) & (I[er] < .1) & (I[eh] < .1) & ((I[r_]-I[i_]-(t[r_]-t[i_])).abs() < .1)]; x = q[r_]-q[a_]; y = t[r_]-t[a_]; put(f'H-alpha {n}: r - Halpha of the star, median of stars of like r - i, their scatter, excess, number, number as high, error of the star', [round(y, 2), round(x.median(), 2), round(mad(x), 3), round(y-x.median(), 2), len(q), int((x >= y).sum()), round(np.hypot(t[er], t[eh]), 3)])

# 5. SPHEREx: flux at 3.0-3.8 micron over the old 3.4 micron level (star: NEOWISE before 2019; comparison stars: AllWISE), then divided by the same ratio of the comparison stars
X = pd.read_csv('spherex.csv'); X['star'] = X.star.astype(str); X['ep'] = np.select([X.mjd < 60950, X.mjd < 61150], ['Aug 2025', 'Jan to Feb 2026'], 'Aug to Sep 2026'); lv = R['w1 level 2014 to Jan 2019'][0]; X['q'] = X.f/(z1*1e6*10**(-.4*np.where(X.star == 'target', lv, X.w1))*(X.lam/l1)**-2); X = X[X.lam < 3.9]
put('SPHEREx dates', [day(X.mjd[X.star == 'target'].min()), day(X.mjd[X.star == 'target'].max())])
for ep in ('all', 'Aug 2025', 'Jan to Feb 2026', 'Aug to Sep 2026'):
    Y = X if ep == 'all' else X[X.ep == ep]; G = Y.groupby('star').q.agg(median='median', size='size', mad=mad); G = G[G['size'] >= 4]; c = G.drop('target')['median']; t = G.loc['target']; put(f'SPHEREx 3.4 micron flux over the old level, {ep}: star after correction, error, comparison stars, their scatter, their largest', [round(t['median']/c.median(), 2), round(1.25*t['mad']/np.sqrt(t['size'])/c.median(), 2), len(c), round(mad(c)/c.median(), 2), round(c.max()/c.median(), 2)])

# 6. clusters: angle to their centres (values in catalogue_values.csv)
for n, a, d in (('UBC 46', 33.672, 57.318), ('NGC 869', 34.741, 57.134)): put(f'arcmin from the centre of {n}', round(60*np.hypot((a-33.9206)*np.cos(np.radians(57.25)), d-57.36256), 1))
put('ages in million years from log age 8.05 and 7.18', [round(10**2.05), round(10**1.18)]); put('distance in kiloparsecs of a giant of absolute magnitude -1 seen at G 19.14 behind 1.70 mag of dust', round(10**((19.14-1.70+1+5)/5)/1000))
json.dump(R, open('results.json', 'w'), indent=1)
