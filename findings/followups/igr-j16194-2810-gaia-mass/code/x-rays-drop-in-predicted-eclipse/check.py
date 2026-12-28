"""The numbers of the page, from the tables in this folder. Needs numpy only; about a minute."""
import csv, json, sys, numpy as np
from eclipse import *
def tab(f):
    r = list(csv.reader(open(f))); a = np.array([[float(x) if x else np.nan for x in l] for l in r[1:]]); return dict(zip(r[0], a.T))
B, X, F = tab('bat_bins.csv'), tab('maxi_box_bins.csv'), tab('maxi_fit_chunks.csv')
def bat(b): k = np.isfinite(B['rate_' + b]); w = 1 / B['err_' + b][k] ** 2; return B['mjd'][k], w * B['rate_' + b][k], w, w
def box(b): return X['mjd'], X['counts_' + b], X['exposure'], X['var_' + b]
fit = (F['mjd'], F['source_counts'], F['counts_in_field'], F['err'] ** 2)
cut = lambda d, m: tuple(q[m(d[0])] for q in d)
N24 = (192.73, 60037.56 + 192.73 / 2)       # Nagarajan et al. 2024: neutron star in front at JD 2460038.06
SETS = {'BAT 14-50 keV': bat('14_50'), 'BAT 14-195 keV': bat('14_195'), 'BAT 14-24 keV': bat('14_24'), 'BAT 24-50 keV': bat('24_50'),
        'MAXI 4-10 keV, box': box('4_10'), 'MAXI 4-10 keV, image fit': fit, 'MAXI 2-4 keV, box': box('2_4')}
OUT = {}
def line(name, d, n=200000, **kw):
    a = ratio(*d, **kw); R, k = shifted(d[0], d[1], d[2], n, **kw)
    OUT[name] = dict(ratio=round(a['R'], 3), err=round(a['eR'], 3), err_from_cycles=round(a['boot'], 3), cycles=a['cycles'], random_sets_as_low=k, random_sets=n, first_mjd=round(d[0].min()), last_mjd=round(d[0].max()))
    print(f"{name:34s} inside/outside {a['R']:6.3f} +- {a['eR']:.3f} (from cycles {a['boot']:.3f}), {a['cycles']} eclipses, random sets as low {k} of {n}", flush=True)
print('== predicted window: 16.7 d, P 192.588 d, mid-eclipse MJD 59748.7 (Mathur 2026 v2)')
for s, d in SETS.items(): line(s, d)
print('== MAXI after BAT ends (MJD 58120): eclipses that BAT did not see')
for s in ('MAXI 4-10 keV, box', 'MAXI 4-10 keV, image fit'): line(s + ', after 58120', cut(SETS[s], lambda t: t > 58120))
print('== the first, undecided try: ephemeris of Nagarajan et al. 2024')
for s in ('BAT 14-195 keV', 'BAT 14-50 keV'): line(s + ', N24', SETS[s], p=N24[0], t0=N24[1])
print('== window slid around the whole orbit: where is the lowest flux?')
for s in ('BAT 14-50 keV', 'MAXI 4-10 keV, box', 'MAXI 4-10 keV, image fit'):
    d = SETS[s]; off = np.arange(-96, 96.1, .5); q = []
    for x in off: i = np.abs((d[0] - T0 - x + P / 2) % P - P / 2) < HALF; q.append(d[1][i].sum() / d[2][i].sum() / (d[1][~i].sum() / d[2][~i].sum()))
    q = np.array(q); far = np.abs(off) > 2 * HALF; OUT[s]['lowest_window_at_day'] = float(off[q.argmin()]); OUT[s]['lowest_window_elsewhere'] = round(float(q[far].min()), 3)
    print(f'{s:26s} lowest at {off[q.argmin()]:+.1f} d (ratio {q.min():.2f}); lowest that does not overlap the prediction {q[far].min():.2f} at {off[far][q[far].argmin()]:+.1f} d')
print('== leaving out one eclipse at a time')
for s in ('BAT 14-50 keV', 'MAXI 4-10 keV, box', 'MAXI 4-10 keV, image fit'):
    d = SETS[s]; c = np.round((d[0] - T0) / P); i = np.abs((d[0] - T0 + P / 2) % P - P / 2) < HALF; q = [ratio(*cut(d, lambda t: ~(i & (c == u))))['R'] for u in np.unique(c[i])]
    OUT[s]['leave_one_out'] = [round(min(q), 3), round(max(q), 3)]; print(f'{s:26s} {min(q):.3f} to {max(q):.3f}')
print('== quarters of the window, and the 4.2 d on either side'); e = HALF / 2 * np.arange(-3, 4)
for s in ('BAT 14-50 keV', 'MAXI 4-10 keV, box', 'MAXI 4-10 keV, image fit'):
    q = [ratio(*SETS[s], lo=a, hi=b) for a, b in zip(e[:-1], e[1:])]; OUT[s]['by_quarter_and_neighbours'] = [[round(x['R'], 2), round(x['eR'], 2)] for x in q]
    print(f'{s:26s} ' + '  '.join(f"{a:+.1f}..{b:+.1f} {x['R']:.2f}+-{x['eR']:.2f}" for a, b, x in zip(e[:-1], e[1:], q)))
print('== control tables (made by bat_tables.py, maxi_blanks.py, bat_zero.py)')
for r in csv.DictReader(open('bat_controls.csv')):
    if r['band_keV'] == '14-50': print('BAT 14-50 keV %-13s inside/outside %6.3f +- %.3f (from cycles %.3f), random sets as low %s of %s' % (r['source'], float(r['ratio']), float(r['err']), float(r['err_cycle_scatter']), r['sets_as_low'], r['sets']))
for f in ('maxi_blanks.csv', 'bat_zero.csv'): print(f + '\n' + open(f).read().strip())
json.dump(OUT, open('results.json', 'w'), indent=1)
if len(sys.argv) > 1:      # table behind the figure
    w = 2 * HALF / 3; e = w * (np.arange(-17, 18) - .5); L = ['series,day,ratio,error']
    for s in ('BAT 14-50 keV', 'MAXI 4-10 keV, box', 'MAXI 4-10 keV, image fit'):
        for a, b in zip(e[:-1], e[1:]): x = ratio(*SETS[s], lo=a, hi=b); L.append(f"\"{s}\",{(a + b) / 2:.2f},{x['R']:.3f},{x['ein'] / x['out']:.3f}")
    open(sys.argv[1], 'w').write('\n'.join(L) + '\n')
