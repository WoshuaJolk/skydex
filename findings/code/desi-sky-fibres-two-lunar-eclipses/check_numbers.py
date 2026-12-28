"""Recomputes every number on the page from the tables in this folder. usage: uv run --with numpy python check_numbers.py"""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'
rd = lambda f: list(csv.DictReader(open(H+f)))
med = lambda v: float(np.median(v))
ex, xp, ed, pr, dk, sh, oz = [rd(f) for f in ('exposures.csv', 'expected.csv', 'eclipse_dips.csv', 'ordinary_pairs.csv', 'dark_sky_changes.csv', 'line_shifts.csv', 'ordinary_ozone_curve.csv')]
XP = {r['expid']: r for r in xp}; UT = {r['expid']: r['ut_start'] for r in ex}; DARK = ['5_nearest_moonless', 'same_night_totality', '120_moonless']
line = lambda x, y: np.linalg.lstsq(np.vstack([np.ones(len(x)), x]).T, y, rcond=None)[0]
rng = np.random.default_rng(5)

s = [r for r in ex if r['in_shadow'] == 'yes']
print('Exposures inside the shadow (penumbra or umbra):', len(s), {n: sum(r['night'] == n for r in s) for n in ('20211118', '20220515')})
print('\n1. Moonlight left at 600 nm on 2022-05-16, relative to 07:02 UT (median of ten petals; dark sky: ' + ', '.join(DARK) + ')')
for e in ('134913', '134915', '134917', '134918', '134919', '134921', '134922', '134923'):
    print('  ', UT[e], [round(med([float(r['moonlight_left_600nm']) for r in ed if r['expid'] == e and r['dark_sky'] == d]), 3) for d in DARK], 'model', XP[e]['light_left_600nm'])
print('\n2. Dip at 600 nm in percent (against the line through 500 and 750 nm)')
for e in ('134913', '134915'):
    for d in DARK:
        q = [r for r in ed if r['expid'] == e and r['dark_sky'] == d]; v = [100*float(r['dip']) for r in q]
        print('  ', UT[e], d, 'petal 0: %.1f, ten petals: median %.1f, lowest %.1f, highest %.1f; dark sky is %.0f %% of the light' % (v[0], med(v), min(v), max(v), 100*med([float(r['dark_share_600nm']) for r in q])))
    print('      expected from the ozone of the Earth\'s limb %.1f (opaque cloud up to 5 or 12 km: %.1f, %.1f)' % tuple(100*float(XP[e][k]) for k in ('dip', 'dip_cloud_5km', 'dip_cloud_12km')))
print('\n3. Ordinary full-Moon nights, and the 05:28 UT exposure against them')
E5 = [r for r in ed if r['expid'] == '134915']; dX = float(E5[0]['moon_airmass_change'])
AM = {'134915': 1.021, '134924': 1.003}; dT = AM['134915']-AM['134924']; dS = 50.066-53.880   # telescope air mass, distance of the field from the Moon (deg)
for p in '05':
    for d in ('5_nearest_moonless', '120_moonless'):
        q = [r for r in pr if r['petal'] == p and r['dark_sky'] == d]; x, y, t, m = [np.array([float(r[k]) for r in q]) for k in ('moon_airmass_change', 'dip', 'telescope_airmass_change', 'moon_distance_change_deg')]
        n = np.array([r['night'] for r in q]); b = line(x, y); c = (y-b[0]-b[1]*x).std(ddof=2); N = sorted(set(n))
        bs = np.std([line(x[i], y[i])[1] for i in (np.concatenate([np.where(n == z)[0] for z in rng.choice(N, len(N))]) for _ in range(500))])
        A = np.vstack([np.ones(len(x)), x, t, m]).T; g = np.linalg.lstsq(A, y, rcond=None)[0]; c2 = (y-A@g).std(ddof=4); near = (x > .15) & (x < .35)
        print('   petal', p, d, '%d pairs, %d nights: dip per unit of Moon air mass %.2f +- %.2f %%, scatter %.2f %% (%.2f with telescope height and Moon distance)' % (len(x), len(N), 100*b[1], 100*bs, 100*c, 100*c2))
        print('      low Moon at 05:28 (air mass +%.2f): slope alone %.2f %%, line %.2f %%' % (dX, 100*b[1]*dX, 100*(b[0]+b[1]*dX)))
        for w in (d, 'same_night_totality'):
            v = [float(r['dip']) for r in E5 if r['petal'] == p and r['dark_sky'] == w][0]
            print('      eclipse, dark sky %s: %.2f %%, above the line by %.2f scatters (%.2f with both terms); as deep: %d of %d pairs with a similar Moon' % (w, 100*v, (v-b[0]-b[1]*dX)/c, (v-g@[1, dX, dT, dS])/c2, (y[near] >= v).sum(), near.sum()))
print('   pairs outside the plot (extra Moon air mass of 1.05 or more):', sum(float(r['moon_airmass_change']) >= 1.05 for r in pr if r['petal'] == '0' and r['dark_sky'] == '5_nearest_moonless'))
O3 = np.array([1.177e-21, 5.021e-21, 3.968e-22])*300*2.687e16
print('   300 Dobson units would give %.2f %% per unit of air mass' % (100*(1-np.exp(-(O3[1]-.6*O3[0]-.4*O3[2])))))
print('\n4. Ozone above the telescope on ordinary nights: ozone shape plus smooth curve (degree 1, 2, 3) fitted to the change per unit of Moon air mass')
A_ = []
for p in '05':
    for d in ('5_nearest_moonless', '120_moonless'):
        q = [r for r in oz if r['petal'] == p and r['dark_sky'] == d and r['wavelength_nm'] not in ('560', '580', '590', '630')]; w, y, o3 = [np.array([float(r[k]) for r in q]) for k in ('wavelength_nm', 'ln_light_per_moon_airmass', 'ozone_cross_section_cm2')]
        for deg in (1, 2, 3):
            B = np.vstack([((w-560)/120)**j for j in range(deg+1)]+[-o3*2.687e18]).T; c = np.linalg.lstsq(B, y, rcond=None)[0]; r0 = y-B[:, :-1]@np.linalg.lstsq(B[:, :-1], y, rcond=None)[0]
            A_.append(100*c[-1]); print('   petal', p, d, 'degree', deg, '%.0f Dobson units; misfit without ozone %.4f, with %.4f' % (100*c[-1], r0.std(), (y-B@c).std()))
print('   range %.0f to %.0f Dobson units' % (min(A_), max(A_)))
print('\n5. Error from changes of the dark sky within a night (%d nights, petal 0): half the 16-84 %% range of the dip' % len(dk))
for k in ('dip_error_0528', 'dip_error_0449'): v = np.array([100*float(r[k]) for r in dk]); print('  ', k, '%.1f %%' % ((np.percentile(v, 84)-np.percentile(v, 16))/2))
print('\n6. 2021-11-19: dip at 600 nm in percent against 06:40 UT (petal 0; three dark skies)')
for e in ('109340', '109341', '109342', '109344', '109345', '109370', '109374', '109382'): print('  ', UT[e], [round(100*float(r['dip']), 1) for r in ed if r['expid'] == e], 'expected %.1f' % (100*float(XP[e]['dip'])))
print('\n7. Doppler shift of the Ca II lines, km/s')
o = [r for r in sh if r['night'] == '20211118' and {x['expid']: x for x in ex}[r['expid']]['in_shadow'] == 'no']; v = [float(r['shift_km_s']) for r in o]
print('   2021-11-19, exposures outside the shadow (expected 0):', dict(zip([UT[r['expid']] for r in o], v)), 'spread %.1f' % (max(v)-min(v)))
print('   expected in the shadow: %.2f to %.2f' % (min(float(r['line_shift_km_s']) for r in xp if r['night'] == '20211118'), max(float(r['line_shift_km_s']) for r in xp if r['night'] == '20211118')))
r = [r for r in sh if r['expid'] == '134915'][0]; print('   2022-05-16 05:28: %s, expected %s' % (r['shift_km_s'], XP['134915']['line_shift_km_s']))
z = [float(r['shift_km_s']) for r in sh if r['night'] == '20211118' and r not in o]; print('   measured in the shadow: %.2f to %.2f' % (min(z), max(z)))
q = [r for r in sh if r['night'] not in ('20211118', '20220515')]; v = np.array([float(r['shift_km_s']) for r in q]); print('   ordinary nights (%d exposures, %d nights): standard deviation %.2f, middle 68 %% within +-%.2f' % (len(v), len(set(r['night'] for r in q)), v.std(), (np.percentile(v, 84)-np.percentile(v, 16))/2))

def slope(r, X):   # measured shift against expected shift, straight line
    y = np.array([float(q['shift_km_s']) for q in r]); return line(np.array(X), y)[1]
E1 = [r for r in sh if r['night'] == '20211118']; E2 = [r for r in sh if r['night'] == '20220515']; xs = lambda r: [float(XP[q['expid']]['line_shift_km_s']) for q in r]
print('   slope measured / expected: 2021-11-19 %.2f, 2022-05-16 %.2f' % (slope(E1, xs(E1)), slope(E2, xs(E2))))
E3 = [r for r in E2 if r['expid'] != '134915']; print('   2022-05-16 without the 05:28 UT exposure %.2f' % slope(E3, xs(E3)))
tc = np.array([float(r['mjd_start']) for r in E1])*24; xc = np.array(xs(E1)); K = {}
for n in sorted(set(r['night'] for r in q)):           # the 2021 curve laid over every ordinary night, moved in steps of half an hour
    r = [z for z in q if z['night'] == n]
    if len(r) < 8: continue
    t = np.array([float(z['mjd_start']) for z in r])*24
    for t0 in np.arange(t[0]-3, t[-1]-3, .5):
        X = np.interp(t-t0, tc-tc[0], xc, left=0, right=0)
        if np.ptp(X) > 1.2: K.setdefault(n, []).append(slope(r, X))
print('   the same slope on ordinary nights, largest per night:', {n: round(float(max(v, key=abs)), 2) for n, v in K.items()}, len(K), 'nights')
print('\n8. Lamp lines on 2021-11-19 (petal 0), height against the median of 120 moonless exposures')
for r in rd('lamp_lines.csv'): print('   %s nm %s:' % (r['line_nm'], r['source']), ['%.1f times' % (float(r[k])/float(r['moonless_median'])) for k in ('exp_109370', 'exp_109373', 'exp_109374')])
