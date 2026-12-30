"""recount.py : works out the numbers of the follow-up from the tables beside it and from the page's own tables (plain Python, no packages, a few seconds)."""
import csv, math, os
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(HERE, *['..'] * 4, 'code', 'sdss-j2204-0031-quasar-break')
read = lambda folder, name: list(csv.DictReader(open(os.path.join(folder, name), encoding='utf-8')))
Z = 2.353                                                     # 1 + redshift
curve = {b: [(float(r['wavelength_A']), float(r['response'])) for r in read(HERE, 'decam_gri.csv') if r['filter'] == b] for b in 'gri'}
def through(b, x):
    """how much of the light at x angstroms passes the camera's filter b"""
    c = curve[b]
    if not c[0][0] <= x <= c[-1][0]: return 0
    k = min(int((x - c[0][0]) / 10), len(c) - 2)
    while c[k + 1][0] < x: k += 1
    while c[k][0] > x: k -= 1
    return c[k][1] + (c[k + 1][1] - c[k][1]) * (x - c[k][0]) / (c[k + 1][0] - c[k][0])
SP = read(PAGE, 'spectra.csv'); X = [float(r['wave_vac_A']) for r in SP]; T = {b: [through(b, x) for x in X] for b in 'gri'}
light = lambda day: [float(r['f_' + day]) if r['f_' + day] not in ('', 'nan') else None for r in SP]
def mag(f, b): use = [(y, t, x) for y, t, x in zip(f, T[b], X) if y is not None and t]; return -2.5 * math.log10(sum(y * t * x for y, t, x in use) / sum(t / x for y, t, x in use))
def colors(f): g, r, i = (mag(f, b) for b in 'gri'); return [g - r, g - i]
def depth(f): m = lambda a, b: median(y for y, x in zip(f, X) if y is not None and a < x / Z < b); return -2.5 * math.log10(m(2250, 2450) / m(3150, 3350))
weaker = lambda d: 100 * (1 - 10 ** (-.4 * d)); spread = lambda v: 1.4826 * median(abs(x - median(v)) for x in v)

print("1. DEPTH OF THE BREAK (magnitudes), by the page's rule"); D = {}
for day in ('2000-09-01', '2010-10-11', '2017-10-14', '2021-10-03', '2021-10-20'): D[day] = depth(light(day)); print('  %s  %.3f, light below the break %.0f percent weaker than above' % (day, D[day], weaker(D[day])))
late = (D['2021-10-03'] + D['2021-10-20']) / 2

print('2. THE SPECTRUM OF OCTOBER 2017 AGAINST THE PICTURES'); C = {(r['nights'], r['filter']): r for r in read(HERE, 'camera.csv')}
def pictures(nights): m = {b: float(C[nights, b]['quasar_mag']) - float(C[nights, b]['stars_minus_panstarrs']) for b in 'gri'}; return [m['g'] - m['r'], m['g'] - m['i']]
f = light('2017-10-14'); own, want = colors(f), pictures('October 2017')
print('  spectrum g-r %.3f, g-i %.3f; pictures %.3f, %.3f; spectrum redder by %.3f and %.3f; stars per filter %s' % (*own, *want, own[0] - want[0], own[1] - want[1], ', '.join(C['October 2017', b]['stars'] for b in 'gri')))
P = [r for r in read(HERE, 'spectra_against_camera.csv') if r['plate'] == '9145' and r['g_i_spectrum_minus_camera']]; tie = [float(C['October 2017', 'g']['stars_minus_panstarrs']) - float(C['October 2017', b]['stars_minus_panstarrs']) for b in 'ri']
for k, name in enumerate(('g_r', 'g_i')): v = [float(r[name + '_spectrum_minus_camera']) + tie[k] for r in P]; print('  %s: %d other quasars of the same plate: middle %+.2f, scatter %.2f, from %+.2f to %+.2f' % (name, len(v), median(v), spread(v), min(v), max(v)))

print('3. CORRECTED DEPTH'); u = [math.log(x / 6200) for x in X]
SHAPES = {'a power of the wavelength': [u], 'a parabola': [u, [a * a for a in u]], 'a straight line': None, 'air-like bending (1/wavelength squared, and its square)': [[(5400 / x) ** 2 - 1 for x in X], [((5400 / x) ** 2 - 1) ** 2 for x in X]], 'fault only below 5,300 angstroms': [[math.log(min(x, 5300) / 5300) for x in X]]}
def bend(shapes, goal, s=f):
    """multiply the spectrum by a smooth curve until g-i (one number to choose) or g-r and g-i (two numbers) agree with the pictures; gives the depth and by how much g-r is then off"""
    line = shapes is None; n = 1 if line else len(shapes); p = [0.] * n; at = [1] if n == 1 else [0, 1]
    curved = lambda p: [None if y is None else y * (1 + p[0] * (x - 6200) / 3000 if line else math.exp(sum(a * t[j] for a, t in zip(p, shapes)))) for j, (y, x) in enumerate(zip(s, X))]
    for _ in range(8):
        now = colors(curved(p)); miss = [goal[k] - now[k] for k in at]; J = []
        for j in range(n): q = p[:]; q[j] += .01; c = colors(curved(q)); J.append([(c[k] - now[k]) / .01 for k in at])
        if n == 1: p[0] += miss[0] / J[0][0]
        else: det = J[0][0] * J[1][1] - J[1][0] * J[0][1]; p = [p[0] + (miss[0] * J[1][1] - J[1][0] * miss[1]) / det, p[1] + (J[0][0] * miss[1] - J[0][1] * miss[0]) / det]
    return depth(curved(p)), colors(curved(p))[0] - goal[0]
def middle(got): v = [d for d, off in got.values() if abs(off) < .02]; return (min(v) + max(v)) / 2, (max(v) - min(v)) / 2      # of the curves that make both colors right
got = {name: bend(s, want) for name, s in SHAPES.items()}
for name, (d, off) in got.items(): print('  %-58s %.3f, g-r then off by %+.3f' % (name, d, off))
tied = [bend(SHAPES['a parabola'], [want[0], want[1] + e])[0] for e in (-.03, .03)]; print('  the parabola, if the tie of g-i were off by 0.03: %.3f to %.3f' % tuple(tied))
best, half = middle(got); parts = ((tied[1] - tied[0]) / 2, half, .002); ERROR = .05
print('  middle of the curves that make both colors right %.2f; error: tie %.3f, kind of curve %.3f, noise %.3f, together %.3f; we write %.2f' % (best, *parts, math.sqrt(sum(p * p for p in parts)), ERROR))
print('  known depths, damaged by 0.125 in g-i and corrected the same way: this rule off by, middle of the first two curves off by')
edge = lambda at, soft: [-1 / (1 + math.exp((x - at) / soft)) for x in X]
for name, fault in (('loss growing toward the blue end', edge(4300, 500)), ('loss below 4,500 angstroms', edge(4500, 300)), ('loss below 5,000', edge(5000, 400)), ('loss below 5,500', edge(5500, 400)), ('a power of the wavelength', u), ('a sudden step at 6,000', edge(6000, 60))):
    row = []
    for day in ('2010-10-11', '2021-10-03'):
        s = light(day); true = colors(s); a = .1; hurt = lambda a: [None if y is None else y * math.exp(a * q) for y, q in zip(s, fault)]
        for _ in range(8): a *= .125 / (colors(hurt(a))[1] - true[1])
        back = {n: bend(c, true, hurt(a)) for n, c in SHAPES.items()}; row += [middle(back)[0] - D[day], (back['a power of the wavelength'][0] + back['a parabola'][0]) / 2 - D[day]]
    print('    %-34s 2010: %+.3f, %+.3f; 2021: %+.3f, %+.3f' % (name, *row))
def share(day, a, b, c=7400, d=7900): r = lambda lo, hi: median(p / q for p, q, x in zip(light(day), light('2010-10-11'), X) if p is not None and q is not None and lo < x < hi); return r(a, b) / r(c, d)
print('  light against 2010, same scale at 7,400 to 7,900 angstroms: ' + '; '.join('%s %.2f at 3,700 to 4,100, %.2f at 4,600 to 5,600' % (day, share(day, 3700, 4100), share(day, 4600, 5600)) for day in ('2017-10-14', '2021-10-03', '2021-10-20')))
print('  a step near 6,000? light against 2010, just below it over just above it: ' + '; '.join('%s %.2f' % (day, share(day, 5800, 5950, 6050, 6200)) for day in ('2017-10-14', '2021-10-03', '2021-10-20')) + '; if there were one, depth %.2f' % bend([edge(6000, 60)], want)[0])
print('  other spectra bent to the colors of October 2017 (parabola, air-like): ' + '; '.join('%s %.2f, %.2f' % (day, *(bend(SHAPES[n], want, light(day))[0] for n in list(SHAPES) if n in ('a parabola',) or n.startswith('air'))) for day in ('2010-10-11', '2021-10-03', '2021-10-20')))

print('4. WHAT CHANGED'); b = round(best, 2); print('  2010 to 2017: %.2f; 2017 to 2021: %.2f (%.2f to %.2f), since 2010 %.2f, share after 2017 %.0f percent (%.0f with the lowest value, %.0f with the highest; a steady change: %.0f)' % (D['2010-10-11'] - b, b - late, b - ERROR - late, b + ERROR - late, D['2010-10-11'] - late, *(100 * (b + e - late) / (D['2010-10-11'] - late) for e in (0, -ERROR, ERROR)), 100 * 4 / 11))
print('  light below the break weaker by %.0f, %.0f and %.0f percent; October 2017 to October 2021 is %.1f years for the quasar' % (weaker(D['2010-10-11']), weaker(b), weaker(late), 4 / Z))

print('5. TEST: SPECTRA WHOSE ANSWER IS KNOWN'); O = {(r['spectrum'], r['survey'], r['band']): float(r['to_ps1']) for r in read(PAGE, 'filter_offsets.csv')}; PH = [(r['survey'], r['band'], float(r['mjd']), float(r['mag'])) for r in read(PAGE, 'photometry.csv')]
def picture_color(day, survey, a, b): m = {x: median(v for s, y, t, v in PH if s == survey and y == x and a <= t <= b) + O.get((day, survey, x), 0) for x in 'gri'}; return [m['g'] - m['r'], m['g'] - m['i']]
for day, survey, a, b in (('2010-10-11', 'PS1 mean 2010-2014', 0, 1e6), ('2021-10-03', 'ZTF', 59477, 59538), ('2021-10-20', 'ZTF', 59477, 59538)):
    m = {x: mag(light(day), x) + O[day, 'DECam', x] for x in 'gri'}; q = picture_color(day, survey, a, b); print('  %s against %s: spectrum redder by %+.3f in g-r and %+.3f in g-i' % (day, survey, m['g'] - m['r'] - q[0], m['g'] - m['i'] - q[1]))

own, want = colors(light('2010-10-11')), pictures('September to October 2013'); print('  2010-10-11 against the camera of 2013: spectrum redder by %+.3f in g-r and %+.3f in g-i' % (own[0] - want[0], own[1] - want[1]))
m = {b: float(C['September to November 2018', b]['quasar_mag']) - float(C['September to November 2018', b]['stars_minus_panstarrs']) + O['2017-10-14', 'DECam', b] for b in 'gri'}; q = {b: median(v for s, y, t, v in PH if s == 'ZTF' and y == b and lo <= t <= hi) + O['2017-10-14', 'ZTF', b] for b, lo, hi in (('g', 58415, 58445), ('r', 58363, 58393), ('i', 58363, 58393))}     # within 15 days of the camera's nights
print('  camera of autumn 2018 against ZTF: %+.3f in g-r and %+.3f in g-i' % (m['g'] - m['r'] - q['g'] + q['r'], m['g'] - m['i'] - q['g'] + q['i']))

print('6. WHEN DID IT BEGIN?'); raw = lambda n: [float(C[n, 'g']['quasar_mag']) - float(C[n, b]['quasar_mag']) for b in 'ri']; N = ('September to October 2013', 'August to September 2016', 'October 2017')
for n in N: print('  %-26s g-r %.2f, g-i %.2f' % (n, *raw(n)))
V = read(HERE, 'ordinary_quasars.csv')
for k, name in enumerate(('g_r', 'g_i')): step = raw(N[2])[k] - raw(N[1])[k]; v = [float(r['change_%s_2016_2017' % name]) for r in V if r['change_%s_2016_2017' % name]]; print('  %s from 2016 to 2017: %+.3f; ordinary quasars that became as blue: %d of %d' % (name, step, sum(x <= step for x in v), len(v)))
