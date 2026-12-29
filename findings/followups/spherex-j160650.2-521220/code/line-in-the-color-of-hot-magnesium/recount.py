"""recount.py : counts the numbers of the follow-up again from the attached tables and from the finder's own table (plain Python, no packages)."""
import csv, datetime, math, os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
FINDER = os.path.join(HERE, '..', '..', '..', '..', 'code', 'spherex-j160650.2-521220', 'measurements.csv')
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
day = lambda text: datetime.date.fromisoformat(text).toordinal() - 678576            # as a Modified Julian Date
date = lambda mjd: datetime.date.fromordinal(int(float(mjd)) + 678576).isoformat()
median = statistics.median


# ---- 1. The line at 4.49 micrometers, by the same fit as in the text ----
# Each visit: a level with a slope, and three lines: magnesium, argon, hydrogen. All visits of a place share one shift and one width.
LINES = (4.4859, 4.5282, 4.6525)                    # as SPHEREx's own color map shows them
SHAPES = ((0.0145, 3.07), (0.020, 2.5), (0.026, 2.0))   # the color filter; two broader lines
profile = lambda x, width, power: math.exp(-0.5 * abs(x / width) ** power)


def solve(rows, right):
    """least squares: returns the values and their variances"""
    n = len(rows[0]); M = [[sum(r[i] * r[j] for r in rows) for j in range(n)] + [sum(r[i] * y for r, y in zip(rows, right))] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(n):
            if k != i: M[k] = [a - M[k][i] * b for a, b in zip(M[k], M[i])]
    return [M[i][n] for i in range(n)], [M[i][n + 1 + i] for i in range(n)]


def one_visit(L, shift, shape):
    w, f, e0 = [r[1] for r in L], [r[2] for r in L], [r[3] for r in L]; N = range(len(L))
    G = [[profile(x - c - shift, *shape) for x in w] for c in LINES]
    J = [[abs(profile(x - c - shift + 1e-4, *shape) - g) / 1e-4 for x, g in zip(w, G[i])] for i, c in enumerate(LINES)]
    far = [k for k in N if max(G[0][k], G[1][k]) < 0.05]; keep = [i for i in range(3) if max(G[i]) > 0.3]
    B = [[1, (w[k] - 4.53) / 0.1] + [G[i][k] for i in keep] for k in N]; flank = [0.0] * len(L); extra = 0.0
    own = [math.hypot(e0[k], 0.05 * f[k]) for k in N]
    for turn in range(4):   # error: the picture's own, 5 in 100 of the light, 0.002 micrometers of color, and the scatter beside the line
        e = [math.sqrt(own[k] ** 2 + flank[k] ** 2 + extra ** 2) for k in N]
        x, var = solve([[b / e[k] for b in B[k]] for k in N], [f[k] / e[k] for k in N])
        r = [f[k] - sum(a * b for a, b in zip(x, B[k])) for k in N]; beside = far if len(far) >= 3 else list(N); m = median([r[k] for k in beside])
        flank = [0.002 * sum(abs(x[2 + n]) * J[i][k] for n, i in enumerate(keep)) for k in N]
        extra = math.sqrt(max((1.4826 * median([abs(r[k] - m) for k in beside])) ** 2 - median([own[k] for k in beside]) ** 2, 0))
    bad = sum(min((r[k] / e[k]) ** 2, 100) for k in N) + 2 * sum(math.log(v) for v in e)
    found = [(x[2 + n], math.sqrt(var[2 + n]), max(G[i])) for n, i in enumerate(keep) if i < 2 and max(G[i]) > 0.5]
    return bad, max(found, key=lambda h: h[0] / h[1]) if found else None, x[0] + x[1] * (4.5 - 4.53) / 0.1, len(far)


def visits(name):
    L = sorted((day(r['date']), float(r['color_micrometers']), float(r['light_millijansky']), float(r['error'])) for r in read('measurements.csv') if r['candidate'] == name)
    out = [[L[0]]]
    for r in L[1:]:
        if r[0] - out[-1][-1][0] > 25: out.append([])
        out[-1].append(r)
    return out


print('1. THE LINE AT 4.49 MICROMETERS, millijansky (measurements.csv)')
FIT = {}
for name in ('J160650', 'J173431', 'J165243', 'J182553'):
    V = [v for v in visits(name) if len(v) >= 5]
    best = min(([one_visit(v, k * 0.002, s) for v in V] for k in range(-6, 7) for s in SHAPES), key=lambda R: sum(r[0] for r in R))
    for v, (_, line, beside, far) in zip(V, best):
        FIT[name] = line
        if line and far >= 3: print('  %s, %s to %s: beside the line %.1f, in the line %.1f +- %.1f' % (name, date(v[0][0]), date(v[-1][0]), beside, line[0], line[1]))
    for v in visits(name):
        if len(v) < 5: print('  %s, %s: only %s micrometers, nothing near the line' % (name, date(v[0][0]), ' and '.join(str(r[1]) for r in v)))
late = [r for r in read('measurements.csv') if r['candidate'] == 'J160650' and r['date'] > '2026-07']
top = [float(r['light_millijansky']) for r in late if abs(float(r['color_micrometers']) - 4.487) < 0.013]; off = [float(r['light_millijansky']) for r in late if 4.42 < float(r['color_micrometers']) < 4.44 or 4.55 < float(r['color_micrometers']) < 4.60]
print('  without any fit, August 2026: pictures in the line', top, 'beside it', off, '-> %.0f more' % (sum(top) / len(top) - median(off)))

print('   WHICH ATOM? The eleven pictures of August 2026 from 4.42 to 4.60, free width, argon beside it (measurements.csv)')
A8 = [(float(r['color_micrometers']), float(r['light_millijansky']), float(r['error'])) for r in read('measurements.csv') if r['candidate'] == 'J160650' and r['date'][:7] == '2026-08' and 4.41 < float(r['color_micrometers']) < 4.61]
slope = lambda x: 50 * abs(profile(x - 4.486 + 1e-4, 0.0145, 3.07) - profile(x - 4.486, 0.0145, 3.07)) / 1e-4


def misfit(center, width):
    """chi squared of a level with a slope, one line at this color and argon. SPHEREx's map shows a line 0.0012 below its laboratory color"""
    err = [math.sqrt(e * e + (0.05 * f) ** 2 + (0.002 * slope(w)) ** 2) for w, f, e in A8]
    for argon in (True, False):
        B = [[1, (w - 4.53) / 0.1, profile(w - center + 0.0012, width, 3.07)] + ([profile(w - 4.5283, 0.0145, 3.07)] if argon else []) for w, f, e in A8]
        x, _ = solve([[b / s for b in row] for row, s in zip(B, err)], [f / s for (w, f, e), s in zip(A8, err)])
        if min(x[2:]) >= 0: break        # light can't be negative
    return sum(((f - sum(a * b for a, b in zip(x, row))) / s) ** 2 for (w, f, e), row, s in zip(A8, B, err))


for atom, center in (('magnesium, three electrons lost', 4.4867), ('aluminum, eight lost', 4.4802), ('carbon', 4.4993), ('magnesium, one lost', 4.5250)):
    c2, width = min((misfit(center, k * 0.0001), k * 0.0001) for k in range(145, 601))
    print('  %s, %.4f: chi squared %.1f at width %.4f (%d pictures)' % (atom, center, c2, width, len(A8)))

print("2. THE FINDER'S OWN TABLE")
F = [r for r in csv.DictReader(open(FINDER)) if r['left_out'] == '0']
near = lambda c, a, b, first, last: [r for r in F if a < abs(float(r['wavelength_um']) - c) < b and first < date(r['mjd']) < last]
for first, last in (('2025-08', '2025-09'), ('2026-07', '2026-08-31')):
    for r in near(4.487, -1, 0.015, first, last): print('  %s: %.1f at %.3f, quality flag %s' % (date(r['mjd']), float(r['flux_mjy']), float(r['wavelength_um']), r['quality_flag']))
b = [float(r['flux_mjy']) for r in F if '2026-07' < date(r['mjd']) < '2026-08-31' and (4.41 < float(r['wavelength_um']) < 4.44 or 4.55 < float(r['wavelength_um']) < 4.625)]
print('  beside it, 4.41 to 4.44 and 4.55 to 4.63, July and August 2026: %.1f to %.1f (%d pictures)' % (min(b), max(b), len(b)))
for r in read('measurements.csv'):
    if (r['candidate'], r['date'], r['color_micrometers']) in (('J160650', '2025-08-05', '4.5012'), ('J160650', '2026-08-03', '4.4921')): print('  our measurement of the picture of %s at %s without its broken pixels: %s +- %s' % (r['date'], r['color_micrometers'], r['light_millijansky'], r['error']))

print('3. HYDROGEN AT 4.05, above the light beside it')
def bump(rows, c): return max(v for w, v in rows if abs(w - c) < 0.013) - median([v for w, v in rows if 0.05 < abs(w - c) < 0.09])
finder = lambda first, last: [(float(r['wavelength_um']), float(r['flux_mjy'])) for r in F if first < date(r['mjd']) < last]
march, august = bump(finder('2026-02', '2026-03-31'), 4.04), bump(finder('2026-07', '2026-09-30'), 4.04)
O = [r for r in read('j160650-colors.csv') if r['season'] == 'after the flare']; ours = bump([(float(r['color_micrometers']), float(r['light_millijansky'])) for r in O], 4.04)
print("  the finder's table: March %.0f, August %.1f, so %.0f-fold; with our %.1f for August %.0f-fold" % (march, august, march / august, ours, march / ours))

print('4. THE SECOND LINE, 3.03 MICROMETERS (j160650-colors.csv)')
KNOWN = [2.4833, 3.0279, 3.2067, 3.6597, 3.9357, 4.1594, 4.6847, 2.9045, 4.4871, 4.5295, 4.0523, 4.6538]
half = lambda v: 0.5 * v / (35 if v < 3.82 else 112 if v < 4.42 else 128)     # half the width of the color filter
T = [(float(r['color_micrometers']), float(r['light_millijansky']), float(r['error'])) for r in O if float(r['color_micrometers']) > 2.42]
empty = [k for k, t in enumerate(T) if all(abs(t[0] - l) > 1.35 * half(l) for l in KNOWN)]
beside = lambda k: median([T[j][1] for j in sorted((j for j in empty if j != k), key=lambda j: abs(T[j][0] - T[k][0]))[:4]])
q = [T[k][1] - beside(k) for k in empty]; m = median(q); scatter = 1.4826 * median([abs(v - m) for v in q])
k = min(range(len(T)), key=lambda k: abs(T[k][0] - 3.0279)); up = T[k][1] - beside(k); err = math.sqrt(T[k][2] ** 2 + (0.05 * T[k][1]) ** 2 + scatter ** 2)
print('  at %.4f: %.1f +- %.1f above %.1f, or %.1f errors' % (T[k][0], up, err, beside(k), up / err))
B = [abs(float(r['light_millijansky']) / float(r['error'])) for r in read('j160650-colors.csv') if r['season'] == 'before the flare']
print("  the finder's table, 11 August 2026:", ', '.join('%.1f at %.3f' % (float(r['flux_mjy']), float(r['wavelength_um'])) for r in F if date(r['mjd']) == '2026-08-11' and 2.9 < float(r['wavelength_um']) < 3.1), '| 18 August:', ', '.join('%.1f at %.3f' % (float(r['flux_mjy']), float(r['wavelength_um'])) for r in F if date(r['mjd']) == '2026-08-18' and 3.0 < float(r['wavelength_um']) < 3.15))
print('  before the flare, August 2025: %d pictures from 2.45 to 5.00 micrometers, none above %.1f errors' % (len(B), max(B)))

print('5. THE MEASUREMENT WITHOUT NAMES (nameless-answers.csv)')
A = read('nameless-answers.csv'); K = [r for r in A if r['as_known']]
a = next(r for r in A if r['name'] == 'J160650'); print('  %d cases. J160650: line "%s", %s +- %s, %s arcseconds from our place' % (len(A), a['line'], a['light3'], a['err3'], a['arcsec_from_our_place']))
right = [r['name'] for r in K if {'yes': 'yes', 'not yes': 'no'}[r['known_answer']] == r['line']]; print("  known cases: %d, right: %d %s, can't tell: %d" % (len(K), len(right), right, sum(r['line'] == "can't tell" for r in K)))

print('6. TEST PLACES (words.csv)')
Q = read('words.csv'); LOOKS = list(Q[0])[-1]; hit = ('hot gas seen', 'hint')
for kind in ('place by lot', 'cool changing star', 'known nova'):
    G = [r for r in Q if r['kind'] == kind]; print('  %s: %d, with a line: %s, too bright to say: %d' % (kind, len(G), [r['place'] for r in G if r['word'] in hit], sum(r['word'] == 'hidden' for r in G)))
for n, start in (('V4371Oph', '2025-09-05'), ('V7992Sgr', '2025-01-29')):     # first seen on
    look = [l.strip().split(': ', 1) for l in next(r for r in Q if r['place'] == n)[LOOKS].split('|')]
    print('  %s, months after its eruption:' % n, ', '.join('%.1f (%s)' % ((day(d) - day(start)) / 30.44, v.split('; ')[1]) for d, v in look if day(d) > day(start)))
p, s = [next(r for r in Q if r['place'] == n) for n in ('J160650-lot6', 'J160650')]
print('  J160650-lot6 lies %.0f arcseconds from J160650' % (3600 * math.hypot((float(p['ra']) - float(s['ra'])) * math.cos(math.radians(float(s['dec']))), float(p['dec']) - float(s['dec']))))

print('7. KNOWN NOVAE 5 TO 14 MONTHS AFTER THEIR ERUPTION (novae-of-that-age.csv)')
Z = read('novae-of-that-age.csv'); names = sorted({r['nova'] for r in Z}); faint = [n for n in names if any(r['nova'] == n and float(r['beside_line_millijansky']) < 30 for r in Z)]
seen = {n: sorted({r['line_micrometers'] for r in Z if r['nova'] == n and r['glow_seen'] == 'yes'}) for n in names}
print('  %d novae, %d visits; below 30 beside the line on a visit: %d' % (len(names), len(Z), len(faint)))
print('  of these with a line: %d' % sum(bool(seen[n]) for n in faint), {n: seen[n] for n in faint if seen[n]})
print('  of these without: %d' % sum(not seen[n] for n in faint), {n: [r['remark'] for r in Z if r['nova'] == n] for n in faint if not seen[n]})
print('  the brighter ones: %d, with a line: %d' % (len(names) - len(faint), sum(bool(seen[n]) for n in names if n not in faint)))
h, s, _ = FIT['J173431']; print('  J173431 in August 2026: %.1f + 3 x %.1f = %.0f could hide' % (h, s, h + 3 * s))

print('8. THE COLD CLOUD (clouds.csv)')
C = [(float(r['distance_arcsec']), float(r['width_arcsec'])) for r in read('clouds.csv')]; area = math.pi * 900 ** 2
print('  %d clouds within 15 arcminutes; the nearest is %.1f arcseconds away and %.0f wide' % (len(C), C[0][0], C[0][1]))
print('  a place by chance: so near to a middle 1 in %.0f, inside a cloud 1 in %.0f' % (area / (len(C) * math.pi * C[0][0] ** 2), area / sum(math.pi * (w / 2) ** 2 for _, w in C)))

print('9. WHEN')
for d in ('2025-08-19', '2026-02-21'): print('  from %s to 3 August 2026: %.1f months' % (d, (day('2026-08-03') - day(d)) / 30.44))
M = {(r['date'][:7] < '2026', r['color_micrometers'], r['light_millijansky'], r['error']) for r in read('measurements.csv') if r['candidate'] == 'J160650'}; H = read('chart.csv')
print('  chart.csv: %d points, all in measurements.csv: %s' % (len(H), all((r['visit'].startswith('August 2025'), r['color_micrometers'], r['light_millijansky'], r['error']) in M for r in H)))
