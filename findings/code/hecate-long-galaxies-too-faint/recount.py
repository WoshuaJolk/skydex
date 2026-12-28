"""Counts the main numbers of the entry again from spirals.csv. Python 3 alone, a few seconds.

python3 recount.py
Ends with an error if a number doesn't fit. Which numbers it leaves out stands in README.md.
"""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
PART = {'3': 0.001, '12': 0.016, '22': 0.013}      # table B1 of Kyritsis and others 2026, values from ellipses: magnitudes per arcsecond of half length
EXACT = {'3': 0.00151, '12': 0.01673, '22': 0.01374}      # what the listed values themselves show
bad = []


def check(what, value, printed, allowed=0.5):
    ok = abs(value - printed) <= allowed + 1e-9
    print('%-4s %-86s %6.1f  (entry: %s)' % ('ok' if ok else 'NO', what, value, printed))
    if not ok:
        bad.append(what)


def middle(v):
    v = sorted(v)
    n = len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2


def less(dex):
    """powers of ten -> percent fainter"""
    return 100 * (1 - 10**-dex)


R = []
with open(os.path.join(HERE, 'spirals.csv'), newline='') as f:
    for r in csv.DictReader(f):
        q = {k: (float(v) if v else None) for k, v in r.items()}
        q['group'] = 0 if q['tilt'] < 40 else 1 if q['tilt'] < 75 else 2       # from above, between, edge-on
        R.append(q)


def listed(q, band):
    return q['listed_' + band]


MIDDLE = middle([q['half_length'] for q in R])


def undone(q, band):
    """Without the part of the formula that grows with the length. A galaxy of middle length keeps its value,
    so that the few values that aren't from ellipses, and stay as listed, can still be compared."""
    m = q['listed_' + band]
    return m if m is None or not q['ellipse'] else m - PART[band] * (q['half_length'] - MIDDLE)


def exact(q, band):
    """the same with the exact numbers"""
    m = q['listed_' + band]
    return m if m is None or not q['ellipse'] else m - EXACT[band] * (q['half_length'] - MIDDLE)


print('%d spirals, %d of them with values from ellipses\n' % (len(R), sum(q['ellipse'] for q in R)))
print('1. What the formula does by itself')
check('12 micrometers: half length 60 against 30 arcseconds, percent fainter', less(0.4 * EXACT['12'] * 30), 37)
check('22 micrometers: the same', less(0.4 * EXACT['22'] * 30), 32)
check('12 micrometers: each 10 arcseconds, percent fainter', less(0.4 * PART['12'] * 10), 14)

print('\n2. IRAS at 12 micrometers against the list, by half length (at least 2 jansky at 60 micrometers)')
B = [q for q in R if q['ellipse'] and q['iras_60'] and q['iras_60'] >= 2 and q['iras_12']]
check('galaxies', len(B), 612, 0)
STEPS = ((10, 28), (28, 40), (40, 55), (55, 75), (75, 110), (110, 200))
for name, light, want in (('as listed', listed, (0, 0.05, 0.10, 0.18, 0.32, 0.64)), ('formula undone', undone, (0, -0.03, -0.06, -0.10, -0.11, -0.10))):
    m = [middle([math.log10(q['iras_12']) + 0.4 * light(q, '12') for q in B if lo <= q['half_length'] < hi]) for lo, hi in STEPS]
    for (lo, hi), v, w in zip(STEPS, m, want):
        n = sum(lo <= q['half_length'] < hi for q in B)
        fits = abs(v - m[0] - w) <= 0.0051
        print('%-4s %-86s %6.1f' % ('ok' if fits else 'NO', '%s, %d to %d arcseconds (%d galaxies): percent missing' % (name, lo, hi, n), less(v - m[0])))
        if not fits:
            bad.append('%s, %d to %d arcseconds' % (name, lo, hi))


def solve(M, y):
    n = len(y)
    A = [row[:] + [y[i]] for i, row in enumerate(M)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i:
                c = A[k][i] / A[i][i]
                A[k] = [a - c * b for a, b in zip(A[k], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


def line(X, y):
    """straight line in several terms; far-off galaxies count less"""
    w = [1.0] * len(y)
    for _ in range(40):
        n = len(X[0])
        M = [[sum(v * x[i] * x[j] for v, x in zip(w, X)) for j in range(n)] for i in range(n)]
        p = solve(M, [sum(v * x[i] * t for v, x, t in zip(w, X, y)) for i in range(n)])
        e = [abs(t - sum(a * b for a, b in zip(x, p))) for x, t in zip(X, y)]
        s = 1.48 * middle(e)
        w = [1 / max(v / s, 1) for v in e]
    return p


few = [q for q in B if q['half_length'] < 60]
p = line([[1, q['half_length'] / 10, q['group'] == 1, q['group'] == 2, q['k_mag'], math.log10(q['distance'])] for q in few],
         [math.log10(q['iras_12']) + 0.4 * listed(q, '12') for q in few])
check('up to 60 arcseconds (%d galaxies), same tilt, brightness, distance: percent per 10 arcseconds' % len(few), less(p[1]), 13)

print('\n3. How much light seems to be missing edge-on, against from above: percent')
JUDGES = (('IRAS at 12', '12', lambda q: q['iras_12'], 603, 26, 4), ('60 micrometers', '12', lambda q: q['iras_60'] if q['iras_60'] and q['iras_60'] >= 0.36 else None, 1350, 24, 5),
          ('radio light', '12', lambda q: q['radio'] if q['radio'] and q['radio'] >= 3.5 else None, 1095, 30, 12),
          ('22 micrometers against 60', '22', lambda q: q['iras_60'] if q['iras_60'] and q['iras_60'] >= 0.36 else None, 1350, 14, 3))
for name, band, judge, n, *want in JUDGES:
    T = [q for q in R if q['group'] != 1 and judge(q) and q['listed_' + band] is not None]
    check('%s: galaxies' % name, len(T), n, 0)
    for how, light, w in (('as listed', listed, want[0]), ('formula undone', undone, want[1])):
        v = [middle([math.log10(judge(q)) + 0.4 * light(q, band) for q in T if q['group'] == g]) for g in (0, 2)]
        check('%s, %s' % (name, how), less(v[1] - v[0]), w, 1)

print('\n4. The same among galaxies of the same length, 20 to 60 arcseconds (errors drawn anew here, so the last digit may differ)')
rng = random.Random(17)
for name, judge, *want in (('IRAS at 12, bright galaxies', lambda q: q['iras_12'] if q['iras_60'] and q['iras_60'] >= 2 else None, 16), ('60 micrometers', JUDGES[1][2], 26), ('radio light', JUDGES[2][2], 31)):
    for how, light, w in (('as listed', listed, want[0]),):
        V, E = [], []
        for lo, hi in ((20, 28), (28, 36), (36, 46), (46, 60)):
            a, e = [[math.log10(judge(q)) + 0.4 * light(q, '12') for q in R if q['ellipse'] and judge(q) and q['group'] == g and lo <= q['half_length'] < hi] for g in (0, 2)]
            if min(len(a), len(e)) < 12:
                continue
            d = [middle(rng.choices(e, k=len(e))) - middle(rng.choices(a, k=len(a))) for _ in range(500)]
            m = sum(d) / len(d)
            V.append(middle(e) - middle(a))
            E.append(sum((x - m)**2 for x in d) / len(d))
        check('%s, %s' % (name, how), less(sum(v / s for v, s in zip(V, E)) / sum(1 / s for s in E)), w, 1.5)

print('\n5. Equally bright spirals (same light at 2.2 micrometers, distance and type), edge-on against from above')
cell = [(math.floor(q['k_mag'] / 0.5), math.floor(math.log10(q['distance']) / 0.15), q['kind']) for q in R]
count = {}
for q, c in zip(R, cell):
    count.setdefault(c, [0, 0, 0])[q['group']] += 1
W = {0: [1.0 if q['group'] == 0 and count[c][0] and count[c][2] else 0.0 for q, c in zip(R, cell)],
     2: [count[c][0] / count[c][2] if q['group'] == 2 and count[c][0] and count[c][2] else 0.0 for q, c in zip(R, cell)]}


def exceeded(x, w, share):
    """the value that this share of the galaxies exceeds; not seen counts as faintest"""
    total, run = sum(w), 0.0
    for v, u in sorted(((-1e9 if a is None else a, b) for a, b in zip(x, w)), key=lambda t: -t[0]):
        run += u
        if run / total >= share:
            return v


def star_light(q, light):
    """light at 12 micrometers without that of old stars, which is estimated from 3.4 micrometers"""
    v = 10**(-0.4 * light(q, '12')) - 0.158 * 306.7 / 31.7 * 10**(-0.4 * light(q, '3'))
    return math.log10(v) if v > 0 else None


def differ(x, share):
    return exceeded(x, W[2], share) - exceeded(x, W[0], share)


radio = [math.log10(q['radio']) if q['radio'] and q['radio'] >= 3.5 else None for q in R]
sixty = [math.log10(q['iras_60']) if q['iras_60'] and q['iras_60'] >= 0.36 else None for q in R]
part = 0.7 * sum(v is not None for v in radio) / len(R)
part6 = 0.7 * sum(v is not None for v in sixty) / len(R)
a, b = [star_light(q, listed) for q in R], [star_light(q, undone) for q in R]
check('12 micrometers as listed: percent fainter', less(-differ(a, part)), 35, 1)
check('12 micrometers, formula undone: percent fainter', less(-differ(b, part)), 14, 1)
check('60 micrometers: percent fainter', less(-differ(sixty, part6)), 21, 1)
check('radio light: percent fainter', less(-differ(radio, part)), 11, 1)
check('what the formula does to the middle edge-on galaxy: percent fainter', less(differ(b, 0.5) - differ(a, 0.5)), 19, 1)
size = [q['half_length'] for q in R]
check('half length in the middle, edge-on: arcseconds', exceeded(size, W[2], 0.5), 43)
check('half length in the middle, from above: arcseconds', exceeded(size, W[0], 0.5), 32)

print('\n6. Is the formula really in the list? Twelve galaxies against the original values in the catalog AllWISE')
with open(os.path.join(HERE, 'wise_original.csv'), newline='') as f:
    twelve = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
check('galaxies', len(twelve), 12, 0)
for band, slope, start in (('3', 0.0015, -0.529), ('12', 0.0167, -1.152), ('22', 0.0137, -0.938)):
    x, y = [q['half_length'] for q in twelve], [q['listed_' + band] - q['original_' + band] for q in twelve]
    a, b = line([[1, v] for v in x], y)
    off = max(abs(v - a - b * u) for u, v in zip(x, y))
    fits = abs(b - slope) < 0.00006 and abs(a - start) < 0.002 and off < 0.002
    print('%-4s %-86s %6.4f  (entry: %s)' % ('ok' if fits else 'NO', '%s micrometers, listed minus original: magnitudes per arcsecond of half length' % {'3': '3.4'}.get(band, band), b, slope))
    print('     it starts at %.3f, and no galaxy is farther than %.4f from the straight line' % (a, off))
    if not fits:
        bad.append('original values, %s micrometers' % band)

print('\n7. WISE\'s light of whole galaxies (z0MGS) against the list, by half length')
for name, band, light, want in (('12 micrometers, as listed', '12', listed, (0, 13, 27, 42, 61, 80)), ('12 micrometers, formula undone', '12', undone, (0, -2, -5, -6, -9, -8)),
                                ('22 micrometers, as listed', '22', listed, (0, 7, 18, 32, 48, 68)), ('22 micrometers, formula undone', '22', undone, (0, -5, -8, -11, -17, -18)),
                                ('12 micrometers, the reference (forced photometry)', '12', lambda q, band: q['forced_12'], (0, 0, 17, 44, 85, 90))):
    v = [[math.log10(q['whole_' + band]) + 0.4 * light(q, band) for q in R if q['ellipse'] and q['whole_' + band] and light(q, band) is not None and lo <= q['half_length'] < hi] for lo, hi in STEPS]
    m = [middle(k) for k in v]
    print('     %s: %d galaxies' % (name, sum(map(len, v))))
    for (lo, hi), k, d, w in zip(STEPS, v, m, want):
        check('  %d to %d arcseconds (%d galaxies): percent missing' % (lo, hi, len(k)), less(d - m[0]), w)

print('\n8. The list against z0MGS, galaxy by galaxy, at the same 2.2 micrometers, distance and type: edge-on against from above, percent too bright (minus: too faint)')


def matched(x):
    """the middle edge-on galaxy against the middle one from above; edge-on ones get weights as in part 5"""
    n = {}
    for v, c, q in zip(x, cell, R):
        if v is not None:
            n.setdefault(c, [0, 0, 0])[q['group']] += 1
    w = {g: [n[c][0] / n[c][g] if v is not None and q['group'] == g and n[c][0] and n[c][2] else 0.0 for v, c, q in zip(x, cell, R)] for g in (0, 2)}
    return exceeded(x, w[2], 0.5) - exceeded(x, w[0], 0.5)


for name, band, light, want in (('12 micrometers as listed', '12', listed, -20), ('12 micrometers, printed number undone', '12', undone, -1), ('12 micrometers, exact number undone', '12', exact, 0),
                                ('22 micrometers as listed', '22', listed, -5), ('22 micrometers, exact number undone', '22', exact, 13)):
    x = [-0.4 * light(q, band) - math.log10(q['whole_' + band]) if q['ellipse'] and q['whole_' + band] and light(q, band) is not None else None for q in R]
    check(name, -less(-matched(x)), want)
x = [-0.4 * undone(q, '12') - math.log10(q['whole_12']) if q['ellipse'] and q['whole_12'] and 60 <= q['half_length'] < 130 else None for q in R]
check('12 micrometers, printed number undone, only half lengths of 60 to 130 arcseconds', -less(-matched(x)), 19)

print('\n9. How far the groups by length are apart at most: percent')
SHORT = ((8, 20), (20, 30), (30, 40), (40, 55), (55, 75), (75, 110), (110, 400))       # the groups of the first repeat


def apart(judge, band, light, steps, longest=False):
    v = [middle([math.log10(judge(q)) + 0.4 * light(q, band) for q in R if q['ellipse'] and judge(q) and light(q, band) is not None and lo <= q['half_length'] < hi]) for lo, hi in steps]
    d = [less(k - v[0]) for k in v]
    return d[-1] if longest else max(map(abs, d))


iras = lambda q: q['iras_12'] if q['iras_60'] and q['iras_60'] >= 2 else None
check('IRAS, printed numbers undone', apart(iras, '12', undone, STEPS), 28)
check('IRAS, exact numbers undone', apart(iras, '12', exact, STEPS), 35)
for band, *want in (('12', 9, 16, 82, 13, 19), ('22', 18, 27, 69, 23, 33)):
    whole = lambda q: q['whole_' + band]
    check('z0MGS at %s, our groups, printed numbers undone' % band, apart(whole, band, undone, STEPS), want[0])
    check('z0MGS at %s, our groups, exact numbers undone' % band, apart(whole, band, exact, STEPS), want[1])
    check('z0MGS at %s, groups of the first repeat, the longest as listed' % band, apart(whole, band, listed, SHORT, True), want[2])
    check('z0MGS at %s, groups of the first repeat, printed numbers undone' % band, apart(whole, band, undone, SHORT), want[3])
    check('z0MGS at %s, groups of the first repeat, exact numbers undone' % band, apart(whole, band, exact, SHORT), want[4], 0.6)

print('\n10. Edge-on against from above with z0MGS in place of the list: percent fainter edge-on')
faint = lambda q: q['iras_60'] if q['iras_60'] and q['iras_60'] >= 0.36 else None
loud = lambda q: q['radio'] if q['radio'] and q['radio'] >= 3.5 else None
for name, y, want in (('60 micrometers against z0MGS', lambda q: math.log10(faint(q) / q['whole_12']) if faint(q) and q['whole_12'] else None, 19),
                      ('radio light against z0MGS', lambda q: math.log10(loud(q) / q['whole_12']) if loud(q) and q['whole_12'] else None, 25), ('IRAS at 12 against z0MGS, bright galaxies', lambda q: math.log10(iras(q) / q['whole_12']) if iras(q) and q['whole_12'] else None, 6),
                      ('light at 2.2 micrometers', lambda q: 0.4 * q['k_mag'], 34)):
    V, E = [], []
    for lo, hi in ((20, 28), (28, 36), (36, 46), (46, 60)):
        a, e = [[y(q) for q in R if q['ellipse'] and y(q) is not None and q['group'] == g and lo <= q['half_length'] < hi] for g in (0, 2)]
        if min(len(a), len(e)) < 12:
            continue
        d = [middle(rng.choices(e, k=len(e))) - middle(rng.choices(a, k=len(a))) for _ in range(500)]
        m = sum(d) / len(d)
        V.append(middle(e) - middle(a))
        E.append(sum((x - m)**2 for x in d) / len(d))
    v, s = sum(v / s for v, s in zip(V, E)) / sum(1 / s for s in E), sum(1 / s for s in E)**-0.5
    check('same length, 20 to 60 arcseconds, %s (error %.0f)' % (name, 230 * s * 10**-v), less(v), want, 1.5)
use = [bool(q['ellipse'] and q['whole_12']) for q in R]
check('galaxies with z0MGS at the same 2.2 micrometers, distance and type', sum(use), 2935, 0)
count = {}
for q, c, u in zip(R, cell, use):
    if u:
        count.setdefault(c, [0, 0, 0])[q['group']] += 1
W = {0: [1.0 if u and q['group'] == 0 and count[c][0] and count[c][2] else 0.0 for q, c, u in zip(R, cell, use)],
     2: [count[c][0] / count[c][2] if u and q['group'] == 2 and count[c][0] and count[c][2] else 0.0 for q, c, u in zip(R, cell, use)]}
part, part6 = [0.7 * sum(v is not None and u for v, u in zip(x, use)) / sum(use) for x in (radio, sixty)]
for name, x, w, w2 in (('12 micrometers as listed', [-0.4 * q['listed_12'] for q in R], 35, 34), ('12 micrometers, formula undone', [-0.4 * undone(q, '12') for q in R], 3, 20),
                       ('12 micrometers from z0MGS', [math.log10(q['whole_12']) if u else None for q, u in zip(R, use)], 16, 18)):
    check('%s, brightest %.0f in 100' % (name, 100 * part), less(-differ(x, part)), w, 0.6)
    check('%s, middle galaxy' % name, less(-differ(x, 0.5)), w2, 0.6)
check('60 micrometers, brightest %.0f in 100' % (100 * part6), less(-differ(sixty, part6)), 21, 0.6)
check('radio light, brightest %.0f in 100' % (100 * part), less(-differ(radio, part)), 3, 0.6)

print('\n11. The reference (forced photometry) against z0MGS at the same length: how many times more light edge-on ones keep')
for lo, hi, want in ((40, 50, 2.6), (50, 60, 2.7), (60, 75, 7.7)):
    a, e = [[-0.4 * q['forced_12'] - math.log10(q['whole_12']) for q in R if q['forced_12'] is not None and q['whole_12'] and q['group'] == g and lo <= q['half_length'] < hi] for g in (0, 2)]
    check('%d to %d arcseconds (%d from above, %d edge-on)' % (lo, hi, len(a), len(e)), 10**(middle(e) - middle(a)), want, 0.5)

print('\n12. Both parts of the formula undone: how many times brighter is the whole galaxy (z0MGS) than what WISE measured in its ellipse?')
ZERO = {'12': 3631 * 10**(-0.4 * 5.242), '22': 3631 * 10**(-0.4 * 6.604)}      # light of a galaxy of magnitude 0 in jansky, as z0MGS took it (Leroy and others 2019, section 4.1)
for band, fixed, *want in (('12', 1.152, 1.5, 1.6, 1.4, 1.3, 1.9), ('22', 0.938, 1.4, 1.5, 1.2, 1.2, 1.8)):
    T = [q for q in R if q['ellipse'] and q['whole_' + band] and listed(q, band) is not None]
    factor = lambda q: q['whole_' + band] / ZERO[band] * 10**(0.4 * (listed(q, band) - EXACT[band] * q['half_length'] + fixed))
    for name, lo, hi, w in (('all', 0, 9999, want[0]), ('half length below 28 arcseconds', 0, 28, want[1]), ('above 75 arcseconds', 75, 9999, want[2])):
        check('%s micrometers, %s' % (band, name), middle([factor(q) for q in T if lo <= q['half_length'] < hi]), w, 0.051)
    v = sorted(factor(q) for q in T)
    check('%s micrometers, single galaxies: 16 of 100 lie below' % band, v[int(0.16 * len(v))], want[3], 0.051)
    check('%s micrometers, single galaxies: 16 of 100 lie above' % band, v[int(0.84 * len(v))], want[4], 0.051)

print('\n13. The listed light divided by that of the whole galaxy (z0MGS), directly: 100 = right')
for band, *want in (('12', 130, 100, 25), ('22', 120, 100, 37)):
    for (lo, hi), w, allowed in zip(((0, 30), (36, 44), (110, 9999)), want, (5, 5, 0.5)):
        v = [100 * ZERO[band] * 10**(-0.4 * listed(q, band)) / q['whole_' + band] for q in R if q['ellipse'] and q['whole_' + band] and listed(q, band) is not None and lo <= q['half_length'] < hi]
        check('%s micrometers, half length %s (%d galaxies)' % (band, 'below 30' if lo == 0 else 'above 110' if lo == 110 else '36 to 44', len(v)), middle(v), w, allowed)

print('\n' + ('All numbers fit.' if not bad else 'These do NOT fit: ' + '; '.join(bad)))
raise SystemExit(1 if bad else 0)
