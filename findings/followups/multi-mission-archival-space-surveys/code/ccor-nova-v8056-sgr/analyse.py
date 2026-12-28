"""The measured numbers of the page, from the tables in this folder. Run: uv run --with numpy python analyse.py"""
import csv, json
import numpy as np
rd = lambda f: list(csv.DictReader(open(f)))
F = rd('fluxes.csv'); num = {}; comp = {}
OFF = {'CCOR-1': .211, 'CCOR-2': .212}                       # colour term: camera magnitude = V - k (BP-RP)
daily = []; cmp = []
for cam in ('CCOR-1', 'CCOR-2'):
    R = [r for r in F if r['camera'] == cam]; days = sorted({r['date'] for r in R}); stars = sorted({r['star'] for r in R} - {'nova'})
    cat = {r['star']: float(r['gaia_v']) - OFF[cam] * float(r['bp_rp']) for r in R if r['star'] != 'nova'}
    M = {(r['date'], r['star']): -2.5 * np.log10(float(r['flux'])) for r in R if float(r['flux']) > 0}
    d26 = [d for d in days if d > '2026']
    dev = {s: np.median([M[d, s] - cat[s] for d in d26 if (d, s) in M]) for s in stars if sum((d, s) in M for d in d26) > 2}
    zp = np.median(list(dev.values())); good = [s for s in dev if abs(dev[s] - zp) < .4]          # one constant offset per star, so that a star leaving the field does not shift the scale
    for d in days:
        r = np.array([M[d, s] - cat[s] - dev[s] for s in good if (d, s) in M]); z = np.median(r); n = [x for x in R if x['date'] == d and x['star'] == 'nova'][0]
        for a in good:
            if (d, a) in M and '2026-12-15' <= d <= '2026-12-25': comp.setdefault(a, {}).setdefault(float(d[-2:]), []).append(M[d, a] - cat[a] - dev[a] - z)
        cmp += [[cam, d, a, '%.3f' % (M[d, a] - dev[a] - z)] for a in good if (d, a) in M and d > '2026']
        fl = float(n['flux']); mag = -2.5 * np.log10(fl) - zp - z if fl > 0 else np.nan
        daily.append(dict(camera=cam, date=d, mag=mag, scatter=1.48 * np.median(abs(r - z)), n=len(r), flux10=fl / 10 ** (-.4 * (10 + zp + z)), pictures=int(n['pictures']), sun=float(n['deg_from_sun'])))
print('camera   date        mag   scatter  stars  pictures  degrees from the Sun')
for q in daily:
    if q['date'] > '2026': print(q['camera'], q['date'], '%.2f  %.2f     %2d     %2d        %.1f' % (q['mag'], q['scatter'], q['n'], q['pictures'], q['sun']))
use = [q for q in daily if '2026-12-15' <= q['date'] <= '2026-12-25']
m = np.array([q['mag'] for q in use]); t = np.array([float(q['date'][-2:]) for q in use])
print('\n15 to 25 December 2026: %d daily values, median %.2f, from %.2f to %.2f, scatter %.2f' % (len(m), np.median(m), m.min(), m.max(), np.std(m)))
for cam in ('CCOR-1', 'CCOR-2'): print('  ', cam, 'median %.2f' % np.median([q['mag'] for q in use if q['camera'] == cam]))
S2 = [r for r in rd('second_reduction.csv') if '2026-12-15' <= r['date'] <= '2026-12-25']; m2 = np.array([float(r['mag']) for r in S2]); t2 = np.array([float(r['date'][-2:]) for r in S2])
print('second reduction: %d values, median %.2f, from %.2f to %.2f' % (len(m2), np.median(m2), m2.min(), m2.max()))
rng = np.random.default_rng(1)
for nm, a, b in (('first', t, m), ('second', t2, m2)):
    days = np.unique(a); y = np.array([b[a == d].mean() for d in days]); p = np.polyfit(days, y, 1)[0]
    bt = [np.polyfit(days[i], y[i], 1)[0] for i in (rng.integers(0, len(days), len(days)) for _ in range(4000)) if len(set(i)) > 2]
    print('trend, %s reduction: %+.3f +- %.3f mag a day (%d days)' % (nm, p, np.std(bt), len(days)))
    num['trend_' + nm] = [round(p, 3), round(float(np.std(bt)), 3)]
for nm, f in (('first', daily), ('second', rd('second_reduction.csv'))):
    D = {}; [D.setdefault(float(q['date'][-2:]), []).append(float(q['mag'])) for q in f if '2026-12-15' <= q['date'] <= '2026-12-26']; k = sorted(D)
    num['trend_with_26_' + nm] = round(float(np.polyfit(k, [np.mean(D[x]) for x in k], 1)[0]), 3); print('trend with 26 December, %s reduction: %+.3f mag a day; that day %.2f' % (nm, num['trend_with_26_' + nm], D[26.][0]))
sl = np.array([np.polyfit(list(v), [np.mean(x) for x in v.values()], 1)[0] for v in comp.values() if len(v) > 8]); print('the same trend for %d constant comparison stars seen on 9 or more of these days: middle %+.3f, scatter %.3f; %d of them as steep as the nova or steeper' % (len(sl), np.median(sl), np.std(sl), (abs(sl) >= num['trend_first'][0]).sum())); num['trend_comparison_scatter'] = round(float(np.std(sl)), 3)
l = np.array([q['flux10'] for q in daily if q['date'] < '2026']); s = np.std(l, ddof=1); print('December 2025, CCOR-1: light at the place on %d days, in units of a magnitude 10 star: mean %.3f, scatter %.3f; mean plus 3 errors = magnitude %.1f; brightest single day plus 3 scatters = %.1f' % (len(l), l.mean(), s, 10 - 2.5 * np.log10(max(l.mean(), 0) + 3 * s / len(l) ** .5), 10 - 2.5 * np.log10(l.max() + 3 * s)))
num.update(median_first=round(float(np.median(m)), 2), range_first=[round(float(m.min()), 2), round(float(m.max()), 2)], median_second=round(float(np.median(m2)), 2), range_second=[float(m2.min()), float(m2.max())])
P = {}
for r in list(csv.reader(open('cutouts.csv')))[1:]: P.setdefault(r[0], []).append([float(x) for x in r[2:]])
for k in ('ccor1_2026', 'ccor2_2026'):                                    # the catalogued place (268.5785, -27.6099) lies 0.17 pixels in longitude and -1.34 in latitude from the centre of the cutout
    a = np.array(P[k]); b = a[50:57, 51:58] - np.median(a[39:69, 39:69]); g, h = np.mgrid[-3:4, -3:4]; w = np.clip(b, 0, None) * (np.hypot(g, h) <= 3); x, y = (w * h).sum() / w.sum() - .17, (w * g).sum() / w.sum() - 1 + 1.34; print('light centre of the nova against the catalogued place, %s: %.1f and %.1f arcsec' % (k, 20 * x, 20 * y)); num['offset_' + k] = [round(20 * x, 1), round(20 * y, 1)]
print('\nSources brighter than 10 in one December that changed by more than 1 mag')
f = lambda x: float(x.replace('>', ''))
for r in rd('changed_sources.csv'):
    ok = []
    for k in ('first', 'second'):
        a, o = f(r['dec2025_' + k]), [f(r['dec2026_ccor1_' + k]), f(r['dec2026_ccor2_' + k])]; ok.append(min([a] + o) < 10 and all(abs(a - x) > 1 for x in o))
    print('  %-10s %-5s %s' % (r['name'], r['class'], 'counts in both reductions' if all(ok) else 'just too faint' if not any(ok) else 'only one'))
    num.setdefault('changed', []).append([r['name'], r['class'], all(ok)])
print('\nPlanted stars of constant brightness (in the single pictures of one December only)')
P = rd('planted_constant.csv'); mg = np.array([float(r['mag']) for r in P]); D, A, B = [np.array([int(r[k]) for r in P]) for k in ('detected', 'changed_1mag', 'changed_1mag_2days')]
for a, b in ((8, 9.5), (10, 10), (10.5, 10.5), (11, 11)):
    k = (mg >= a) & (mg <= b); print('  mag %.1f-%.1f: planted %d, detected %d, counted as changed %d (%.2f), the same on 2 or more days in both years %d (%.2f)' % (a, b, k.sum(), D[k].sum(), A[k].sum(), A[k].mean(), B[k].sum(), B[k].mean()))
    num['planted_%s_%s' % (a, b)] = [int(k.sum()), int(A[k].sum()), int(B[k].sum())]
print('Planted novae that rise and fade (in the finished daily maps), found on 2 or more days')
N = rd('planted_novae.csv')
for cam in ('CCOR-1', 'CCOR-2'):
    for a, b in ((8, 10), (10, 10.5), (10.5, 11), (11, 11.5)):
        k = [int(r['days_found']) > 1 for r in N if r['camera'] == cam and a <= float(r['brightest_shown']) < b]; print('  %s mag %.1f-%.1f: %d of %d (%.2f)' % (cam, a, b, sum(k), len(k), np.mean(k))); num['novae_%s_%s_%s' % (cam, a, b)] = [int(sum(k)), len(k)]
json.dump(num, open('numbers.json', 'w'), indent=1)
with open('daily.csv', 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['camera', 'date', 'mag', 'scatter_of_comparison_stars', 'comparison_stars', 'pictures', 'degrees_from_sun'])
    for q in daily:
        if q['date'] > '2026': w.writerow([q['camera'], q['date'], '%.2f' % q['mag'], '%.2f' % q['scatter'], q['n'], q['pictures'], q['sun']])
with open('comparison_daily.csv', 'w', newline='') as h: csv.writer(h).writerows([['camera', 'date', 'star', 'mag']] + cmp)
