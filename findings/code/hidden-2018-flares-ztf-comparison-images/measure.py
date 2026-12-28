"""Recomputes the numbers quoted on the page from the tables in this folder. Writes numbers.json."""
import glob, json
import numpy as np, pandas as pd
c = pd.read_csv('catalog.csv').fillna({'earlier_listing': ''}); m = pd.read_csv('light_match.csv'); k = pd.read_csv('listed_transients.csv')
lc = pd.concat([pd.read_csv(f, dtype={'series': int}) for f in sorted(glob.glob('light_curves_*.csv'))]); N = {}
clear = c[c.grade == 'clear']; ids = set(clear.ztf_name)
N['places'] = {g: int(n) for g, n in c.grade.value_counts().items()}; N['places']['all'] = len(c)
N['clear_with_earlier_listing'] = int((clear.earlier_listing != '').sum()); N['clear_in_no_list'] = int((clear.earlier_listing == '').sum())
N['clear_in_meneguzzo_2026'] = int(clear.earlier_listing.str.contains('Meneguzzo').sum())
N['clear_with_gaia_dr4_source'] = int(clear.gaia_dr4_source_id.notna().sum())
N['alerts_at_clear_places'] = dict(fainter=int(clear.fainter_alerts.sum()), brighter=int(clear.brighter_alerts.sum()), places_with_a_brighter_one=int((clear.brighter_alerts > 0).sum()))
N['clear_with_nothing_in_pan_starrs_within_1.5_arcsec'] = int(clear.pan_starrs.str.startswith('nothing').sum())
z = clear[clear.abs_mag.notna()]; N['clear_with_galaxy_redshift'] = dict(n=len(z), abs_mag_10_50_90_percent=[round(float(x), 1) for x in z.abs_mag.quantile([.1, .5, .9])])
N['peak_date_range_clear'] = [clear.peak_date.min(), clear.peak_date.max()]

# light match: light added in the science images during the comparison-image dates against the light later missing in the alerts
m['ratio'] = m.added_ujy / m.missing_ujy; m['ok'] = (m.added_ujy / m.added_err > 5) & m.ratio.between(.5, 2); per = m.groupby(['year', 'ztf_name']).ok.any()
N['light_match'] = {}
for y in sorted(m.year.unique()):
    r = m[m.year == y].ratio; p = per[y]
    N['light_match'][str(y)] = dict(places_compared=len(p), places_that_match=int(p.sum()), measurements=len(r), ratio_16_50_84_percent=[round(float(x), 2) for x in r.quantile([.16, .5, .84])])
o = per[per.index.get_level_values(0) > 2018]; N['light_match_other_years'] = dict(compared=len(o), match=int(o.sum()), distinct_places=int(o.index.get_level_values(1).nunique()))
# how often would the amounts agree by chance? the same test with the missing light swapped at random between places (same band)
q = m[m.year == 2018].reset_index(drop=True); rng = np.random.default_rng(0); hit = lambda r, lo, hi: int((r.between(lo, hi) & (q.added_ujy / q.added_err > 5)).groupby(q.ztf_name).any().sum())
sw = np.array([[hit(r, .5, 2), hit(r, .8, 1.25)] for r in (q.added_ujy / q.groupby('band').missing_ujy.transform(lambda x: rng.permutation(x.to_numpy())) for _ in range(200))])
N['match_with_swapped_places'] = dict(factor_2=dict(real=hit(q.ratio, .5, 2), swapped_mean=round(float(sw[:, 0].mean()))), within_25_percent=dict(real=hit(q.ratio, .8, 1.25), swapped_mean=round(float(sw[:, 1].mean()))))
r = m[(m.year == 2018) & m.ztf_name.isin(ids)].ratio; N['ratio_clear_2018_16_50_84_percent'] = [round(float(x), 2) for x in r.quantile([.16, .5, .84])]

# the 2018 ratios again from the attached nightly light curves
G = {a: b for a, b in lc.groupby(['ztf_name', 'band'])}; d = []
for q in m[m.year == 2018].itertuples():
    x = G.get((q.ztf_name, q.band))
    if x is None: continue
    x = x[(x.level_known == (q.later == 'steady level')) & x.mjd.between(q.comparison_first_mjd - 1, q.comparison_last_mjd + 1)]
    if q.later == 'steady level': x = x[x.groupby('series').mjd.transform('size') >= 3]
    f = x.added_ujy.to_numpy()
    if len(f) >= 10: lo, hi = np.percentile(f, [10, 90]); f = f[(f >= lo) & (f <= hi)]
    if len(f): d.append(f.mean() / q.added_ujy)
N['added_light_from_light_curves_over_table'] = dict(n=len(d), median=round(float(np.median(d)), 3), within_5_percent=int((abs(np.array(d) - 1) < .05).sum()))

# rise and fall in 10-day averages of the better measured band
out = []
for n in clear.ztf_name:
    best = None
    for b in 'rg':
        x = G.get((n, b))
        if x is None or len(x) < 6: continue
        v = [(g.mjd.mean(), g.added_ujy.median(), max(g.err.median(), 1.4826 * (g.added_ujy - g.added_ujy.median()).abs().median()) / len(g) ** .5) for _, g in x.groupby(np.floor(x.mjd / 10)) if len(g) >= 2]
        if len(v) < 3: continue
        v = np.array(v); j = v[:, 1].argmax(); low = (v[:, 1] < .5 * v[j, 1]) & (v[j, 1] - v[:, 1] > 3 * np.hypot(v[:, 2], v[j, 2])); a = np.arange(len(v))
        s = v[j, 1] / v[j, 2]
        if best is None or s > best[0]: best = (s, bool((low & (a < j)).any()), bool((low & (a > j)).any()), 23.9 - 2.5 * np.log10(v[j, 1]))
    if best: out.append(best)
out = np.array(out); N['shape'] = dict(measured=len(out), rise_seen=int(out[:, 1].sum()), fall_seen=int(out[:, 2].sum()), peak_mag_5_50_95_percent=[round(float(x), 1) for x in np.percentile(out[:, 3], [5, 50, 95])])

N['listed_transients'] = dict(n=len(k), only_fainter=int(k.only_fainter.sum())); h = k[k.share_of_dates_covered >= .75]
N['listed_shining_75_percent_of_the_dates'] = dict(n=len(h), only_fainter=int(h.only_fainter.sum()))

# the pair and the example
sky = lambda a, b: 3600 * np.hypot((a.ra_deg - b.ra_deg) * np.cos(np.radians(a.dec_deg)), a.dec_deg - b.dec_deg); C = c.set_index('ztf_name')
N['pair_separation_arcsec'] = round(float(sky(C.loc['ZTF19aabhnmv'], C.loc['ZTF19abfihss'])), 1)
im = pd.read_csv('example_images.csv'); t = im.summer_2018 - im.later; t -= t.median(); s = np.hypot(im.east, im.north) <= 3
a = pd.read_csv('example_alerts.csv').iloc[1:]; e = pd.read_csv('example_light_curve.csv'); e = e[e.band == 'g']; w = m[(m.ztf_name == 'ZTF18abomlyk') & (m.year == 2018) & (m.band == 'g')].iloc[0]
N['example'] = dict(alerts=int(C.at['ZTF18abomlyk', 'fainter_alerts']), light_in_image_difference_ujy=round(float(t[s].sum()), 1), missing_g_2019_to_2026_ujy=[float(a.missing_ujy.min()), float(a.missing_ujy.max())], added_g_during_comparison_dates_ujy=float(w.added_ujy), missing_g_mean_ujy=float(w.missing_ujy))
json.dump(N, open('numbers.json', 'w'), indent=1); print(json.dumps(N, indent=1))
