"""Works out the measured numbers of the page from the attached tables. Writes curve.csv (share of normal light on every date) and numbers.json.   python measure.py"""
import json
import numpy as np, pandas as pd
st = pd.read_csv('stars.csv').set_index('name'); T = pd.read_csv('light_sums.csv').set_index('image'); N = {}
LIKE = {'r': 'r', 'R': 'r', 'ZTF_r': 'r', 'r.MP9601': 'r', 'Halpha': 'r', 'i': 'i', 'ZTF_i': 'i', 'z': 'z', 'y': 'y', 'g': 'g', 'G': 'g'}   # filter of the image -> Pan-STARRS filter it is compared with
ri = st.r - st.i; k = (abs(ri - ri['star']) < .2) & (st.index != 'star') & st.g.notna()
st.loc['star', 'g'] = st.r['star'] + (st.g - st.r)[k].median()     # the star has one weak g detection only: its normal g from stars of the same colour
N['normal_mag'] = {b: round(float(st.loc['star', b]), 2) for b in 'grizy'}

# 1. images: zero point and colour term of every image from the comparison stars, then the star as a share of its Pan-STARRS level of 2010 to January 2011
R = []
for im, w in T.iterrows():
    b = LIKE[w.band]; v = pd.to_numeric(w[st.index]); c = v[(v.index != 'star') & (v > 12 * w.error) & st[b].notna()].index
    if len(c) < 5: continue
    y = 2.5 * np.log10(v[c].astype(float)) + st.loc[c, b]; A = np.c_[np.ones(len(c)), ri[c] - ri['star']]; ok = np.ones(len(c), bool)
    for _ in range(6): z = np.linalg.lstsq(A[ok], y[ok], rcond=None)[0]; r = y - A @ z; sd = max(1.4826 * np.median(abs(r[ok])), .005); ok = (abs(r) < 3 * sd).values
    full = 10 ** (.4 * (z[0] - st.loc['star', b])); s = v['star'] / full; e = np.hypot(w.error / full, s * sd * np.sqrt(np.linalg.inv(A[ok].T @ A[ok])[0, 0]) / 1.0857)
    R.append((im.split()[0], im, w.band, w.mjd, s, e, int(ok.sum()), sd))
D = pd.DataFrame(R, columns='source image band mjd share error n_stars scatter_mag'.split()); D['year'] = 2000 + (D.mjd - 51544.5) / 365.25; D['date'] = [(pd.Timestamp('1858-11-17') + pd.Timedelta(days=x)).strftime('%Y-%m-%d') for x in D.mjd]
def mean(q): w = 1 / q.error ** 2; m = (w * q.share).sum() / w.sum(); return dict(share=round(float(m), 3), error=round(float(w.sum() ** -.5), 3), images=len(q), first=q.date.min(), last=q.date.max(), chi2=round(float((w * (q.share - m) ** 2).sum()), 1))
P = D[D.source == 'Pan-STARRS']; dark = P[P.year.between(2011.5, 2014.1)]; pre = P[P.year < 2011.3]
N['before'] = {b: mean(pre[pre.band == b]) for b in 'rzy'}
N['dark_panstarrs'] = {**{b: mean(dark[dark.band == b]) for b in 'grizy'}, 'all': mean(dark), 'nights': int(dark.date.nunique())}
red = pd.concat([dark[dark.band != 'g'], D[D.source == 'CFHT']]).sort_values('mjd'); N['dark_all_images'] = mean(pd.concat([dark, D[D.source == 'CFHT']])); t = red.groupby('date').year.first().sort_index(); g = np.diff(t.values); o = np.argsort(-g)[:2]
N['dark_red_and_infrared'] = {**mean(red), 'nights': len(t), 'plain_mean': [round(float(red.share.mean()), 3), round(float(red.share.std() / len(red) ** .5), 3)], 'longest_gaps': [[t.index[i], t.index[i + 1], round(float(g[i]), 2)] for i in o]}
N['dark_highest_single_image'] = round(float(dark[dark.error < .05].share.max()), 3)
for n, q in {'cfht_2011_10_21': D[D.image == 'CFHT 1420937'], 'cfht_2011_11_30': D[D.image == 'CFHT 1500453'], 'palomar_r_2014_01_03': D[(D.source == 'PTF') & (D.band == 'R')], 'palomar_g_2014_01_03': D[(D.source == 'PTF') & (D.band == 'g') & (D.year > 2014)], 'newton_r_2003': D[(D.source == 'INT') & (D.year < 2005) & (D.band == 'r')], 'newton_i_2003': D[(D.source == 'INT') & (D.year < 2005) & (D.band == 'i')],
             'newton_halpha_2003': D[(D.source == 'INT') & (D.year < 2005) & (D.band == 'Halpha')], 'newton_r_2009': D[(D.source == 'INT') & D.year.between(2009, 2010) & (D.band == 'r')], 'newton_r_2014': D[(D.source == 'INT') & (D.year > 2014) & (D.band == 'r')], 'panstarrs_i_2014_12_03': P[P.year > 2014.5]}.items(): N[n] = mean(q)
Z = D[D.source == 'ZTF']; N['ztf'] = {b: mean(Z[Z.band == 'ZTF_' + b]) for b in 'ri'}; r = Z[Z.band == 'ZTF_r']; N['ztf']['r_by_year'] = {int(y): mean(q) for y, q in r.groupby(r.date.str[:4])}

# 2. Gaia
G = pd.read_csv('gaia.csv'); L = pd.read_csv('gaia_like_stars.csv'); a = G[G.day.between(2005, 2030)]; b = G[G.day > 2470]
W = lambda q, x: (lambda w: (round(float((w * q['share_' + x]).sum() / w.sum()), 3), round(float(w.sum() ** -.5), 3)))(1 / q['err_' + x] ** 2)
N['gaia'] = dict(visits=len(G), g_before_october_2016={d: W(q, 'G') for d, q in G[G.day < 2470].groupby('date')}, june_july_2015=dict(G=W(a, 'G'), RP=W(a, 'RP'), visits=len(a)), since_october_2016=dict(visits=len(b), first=b.date.iloc[0], last=b.date.iloc[-1], normal_G=round(float(b.G.median()), 3), scatter_mag=round(float(1.4826 * (b.G - b.G.median()).abs().median()), 3)),
                 like_stars=len(L), like_stars_below_80_percent=int((L.mean_share < .8).sum()), star_same_window=round(float(G[G.day.between(2005, 2230)].share_G.mean()), 3))

# 3. WISE, 4. the control in the Pan-STARRS detection table
w = pd.read_csv('wise.csv'); w1 = w[w.band == 1]; N['wise_3.4_micron'] = {str(q.year): (None if pd.isna(q.share) else [round(q.share, 2), round(q.err, 2)], 'faintest 2% of catalogued sources: below ' + str(round(q.faintest_2pc, 2)) if pd.isna(q.share) else '') for q in w1.itertuples()}
q = w1[(w1.year < 2011) | (w1.year > 2016.5)]; N['wise_normal_epochs_lowest_highest'] = [len(q), round(q.share.min(), 2), round(q.share.max(), 2)]
c = pd.read_csv('panstarrs_detections.csv'); N['control'] = dict(stars=len(c), never_seen_2011_6_to_2014_2=int((c['2011.6_to_2014.2'] == 0).sum()), next_lowest=int(np.sort(c['2011.6_to_2014.2'])[1]), median=float(c['2011.6_to_2014.2'].median()))

# 5. colour of the loss, distance, duration
mag = lambda s: -2.5 * np.log10(s); g16 = W(G[G.date == '2016-02-06'], 'G')[0]; f16 = float(w1[w1.year.between(2016, 2016.3)].share.iloc[0]); N['loss_february_2016_mag'] = dict(gaia_G=round(mag(g16), 2), wise_3_4=round(mag(f16), 2), ratio=round(mag(f16) / mag(g16), 2))
eg = W(G[G.date == '2016-02-06'], 'G')[1]; ef = float(w1[w1.year.between(2016, 2016.3)].err.iloc[0]); dg, df = 1.0857 * eg / g16, 1.0857 * ef / f16; N['loss_february_2016_errors'] = dict(gaia_G_mag=round(dg, 2), wise_mag=round(df, 2), ratio=round(float(mag(f16) / mag(g16) * np.hypot(dg / mag(g16), df / mag(f16))), 2))
N['loss_february_2016_percent'] = dict(gaia_G=[round(100 * (1 - g16)), round(100 * eg)], gaia_RP=[round(100 * (1 - W(G[G.date == '2016-02-06'], 'RP')[0])), round(100 * W(G[G.date == '2016-02-06'], 'RP')[1])], wise_3_4=[round(100 * (1 - f16)), round(100 * ef)]); N['gaia_visits_late_june_2015'] = [round(float(x), 2) for x in G[G.date.isin(['2015-06-29', '2015-06-30'])].share_G]
N['gaia_RP_loss_percent_2016_01_16'] = [round(100 * (1 - W(G[G.date == '2016-01-16'], 'RP')[0])), round(100 * W(G[G.date == '2016-01-16'], 'RP')[1])]; N['gaia_visits_2015_10_14'] = [round(float(x), 2) for x in G[G.date == '2015-10-14'].share_G]
# August 2015: Gaia between its dates in June/July and in October, against WISE of that half year
o = G[G.day.between(2099, 2113)]; wa = w1[w1.year.between(2015.5, 2015.8)].iloc[0]; ga = float(np.interp((wa.mjd_first + wa.mjd_last) / 2 - 55197, [a.day.mean(), o.day.mean()], [W(a, 'G')[0], W(o, 'G')[0]])); N['loss_august_2015_mag'] = dict(gaia_G_between_dates=round(mag(ga), 2), wise_3_4=round(mag(wa.share), 2), ratio=round(float(mag(wa.share) / mag(ga)), 2))
N['loss_mid_2015_mag'] = {x: round(mag(N['gaia']['june_july_2015'][x][0]), 2) for x in ('G', 'RP')}
N['distance_pc'] = [round(1000 / x) for x in (1.7096 + .2833, 1.7096, 1.7096 - .2833)]; N['absolute_G'] = round(19.686 + 5 * np.log10(1.7096 / 100), 1)
y0 = pre.year.max(), dark.year.min(); y1 = G[G.date == '2016-08-03'].year.max(), G[G.date == '2016-10-16'].year.min(); N['duration_years'] = dict(dark_at_least=round(float(dark.year.max() - dark.year.min()), 2), whole_event=[round(float(y1[0] - y0[1]), 1), round(float(y1[1] - y0[0]), 1)], went_out_between=[pre.date.max(), dark.date.min()], back_between=['2016-08-03', '2016-10-16'])

O = [D[['date', 'year', 'share', 'error', 'source', 'band']], G.assign(source='Gaia', band='G').rename(columns={'share_G': 'share', 'err_G': 'error'})[['date', 'year', 'share', 'error', 'source', 'band']]]
O.append(w.assign(source='WISE', band=w.band.map({1: '3.4 micron', 2: '4.6 micron'}), date=[(pd.Timestamp('1858-11-17') + pd.Timedelta(days=x)).strftime('%Y-%m-%d') for x in w.mjd_first]).rename(columns={'err': 'error'})[['date', 'year', 'share', 'error', 'source', 'band']])
pd.concat(O).sort_values('year').round(4).to_csv('curve.csv', index=False); json.dump(N, open('numbers.json', 'w'), indent=1); print(json.dumps(N, indent=1))
