#!/usr/bin/env python3
"""Counts the numbers of the entry on the average carbon dioxide of 13,540 asteroids again.
Plain Python 3, no packages, no network. License: Apache-2.0."""
import collections, csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
GRAMS = 44.0095 / 6.02214076e23 * 1e23      # grams in 10^23 molecules of carbon dioxide
SMALLEST = 0.35 * GRAMS                     # smallest systematic error the plan allowed, grams a second
GROUPS = ('comet-like', 'hildas', 'trojans')
ok = bad = 0

def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))

def show(what, got, said, off=0):
    global ok, bad
    good = abs(got - said) <= off + 1e-9
    ok, bad = ok + good, bad + (not good)
    print(f"{'ok ' if good else 'NOT'} {what}: {got:g}" + ('' if good else f' (the entry says {said:g})'))

def middle(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2

def solve(A, B):
    """one linear system, by elimination"""
    n = len(B); M = [list(r) + [b] for r, b in zip(A, B)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i])); M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]; M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]

def leak(c):
    """-> average leak and its random error, grams a second, from the sums over all bodies of one case"""
    p = c['terms']; pairs = [(i, j) for i in range(p) for j in range(i, p)]; n = len(pairs); s = c['sums']
    A = [[0.] * p for _ in range(p)]
    for (i, j), x in zip(pairs, s): A[i][j] = A[j][i] = x
    a = solve(A, s[n:]); h = solve(A, [1.] + [0.] * (p - 1))
    w = [-(h[i] * a[j] + h[j] * a[i]) if i != j else -h[i] * a[i] for i, j in pairs] + h      # a body's pull on the average
    t = 0.; k = 0; P = c['products']
    for i in range(len(w)):
        for j in range(i, len(w)):
            t += w[i] * w[j] * P[k] * (1 if i == j else 2); k += 1
    return a[0] * 1e3 * GRAMS, math.sqrt(t) * 1e3 * GRAMS

CASES = collections.defaultdict(dict)
with open(os.path.join(HERE, 'sums.json')) as f:
    for c in json.load(f): CASES[c['way'], c['group']][c['color']] = c

def average(way, group):
    """-> average, random error, systematic error (from the seven false colors), both, limit"""
    c = CASES[way, group]; v, e = leak(c[4.26]); false = [leak(x) for q, x in c.items() if q != 4.26]
    f = max(SMALLEST, math.sqrt(max(0, sum(x * x - y * y for x, y in false) / len(false)))); s = math.hypot(e, f)
    return v, e, f, s, max(v, 0) + 1.64 * s

print('1. The averages, by the recipe fixed before the count (grams a second)')
said = {'comet-like': (4351, 30390, 2.9, -5, 9, 14, 3, 8, 21), 'hildas': (1776, 11076, 4.0, 9, 26, 53, 12, 23, 7), 'trojans': (7413, 48835, 5.2, 15, 20, 47, 12, 16, 23), 'ordinary': (468, 6668, 2.9, 9, 12, 28, 7, 9, 7)}
B = {g: table(f'bodies-{g}.csv') for g in said}
for g, (n, pic, sun, v, s, lim, e, f, out) in said.items():
    print(g); r = average('plan', g); lo = CASES['plan', g][4.26]['left_out']
    show('  pictures', sum(int(x['pictures']) for x in B[g]), pic); show('  looks left out as too far from zero', sum(lo), out)
    show('  middle distance from the Sun, au', round(middle([float(x['sun_au']) for x in B[g]]), 1), sun)
    show('  average', round(r[0]), v, 1 if g == 'comet-like' else 0); show('  error, both kinds', round(r[3]), s); show('  random error', round(r[1]), e); show('  systematic error', round(r[2]), f); show('  at most', round(r[4]), lim)
show('pictures of the three groups', sum(int(x['pictures']) for g in GROUPS for x in B[g]), 90301)
show('bodies of the three groups, as in the plan\'s count', sum(said[g][0] for g in GROUPS), 13540)
names = collections.Counter(x['body'] for g in GROUPS for x in B[g]); show('bodies that stand in two groups', sum(k > 1 for k in names.values()), 3)
say = [x for g in GROUPS for x in B[g] if x['error_grams_s']]; show('bodies with a say in the average', len(say), 13005)

print('2. The same averages from the single bodies')
for g in GROUPS:
    q = [(float(x['leak_grams_s']), 1 / float(x['error_grams_s']) ** 2) for x in B[g] if x['error_grams_s']]; cap = 4 * middle([w for _, w in q]); q = [(v, min(w, cap)) for v, w in q]; t = sum(w for _, w in q)
    show(f'  {g}: average', round(sum(v * w for v, w in q) / t), round(average('plan', g)[0]), 1)
    show('    share of the ten strongest bodies, percent', round(100 * sum(sorted((w for _, w in q), reverse=True)[:10]) / t, 1), {'comet-like': .7, 'hildas': 1.6, 'trojans': .5}[g], .11)
    show('    error of a middle body by itself, grams a second', round(middle([float(x['error_grams_s']) for x in B[g] if x['error_grams_s']]), -1), {'comet-like': 220, 'hildas': 600, 'trojans': 1110}[g], 11)

print('3. Gas of 100 kelvin in place of 50, and the comet-like group in two parts: at most')
for g, x in zip(GROUPS, (18, 64, 62)): show(f'  100 kelvin, {g}', round(average('gas of 100 kelvin', g)[4]), x, 1)
for w, x in (('nearer than 3 au', 12), ('farther than 3 au', 20)): show('  ' + w, round(average(w, 'comet-like')[4]), x, 1)

print('4. Empty places beside the bodies')
for g, v, e in (('comet-like', 1, 1), ('hildas', 3, 5), ('trojans', -11, 5)):
    r = average('plan', 'empty beside ' + g); show(f'  {g}: average', round(r[0]), v); show('    random error', round(r[1]), e)

print('5. Other ways to count, tried after the result: at most')
for g, v, lim in (('comet-like', -4, 6), ('hildas', 10, 31), ('trojans', 16, 69)):
    r = average('dark sky fitted', g); show(f'  {g}, with a term for the sky measured too dark: average', round(r[0]), v); show('    systematic error', round(r[2]), {'comet-like': 3, 'hildas': 3, 'trojans': 30}[g]); show('    at most', round(r[4]), lim, 1)
WAYS = ('dark sky fitted', 'dark sky with a color of its own', 'no body counts more than the middle one', 'no cap on strong bodies', 'no look left out', 'without the ten strongest bodies', 'without the 100 strongest bodies')
# the entry gives the study's own ranges. The study draws bodies by lot, this program uses a formula, so up to 2 grams apart is fine
for g, lo, hi in (('comet-like', 6, 19), ('hildas', 31, 71), ('trojans', 37, 74)):
    x = [average(w, g)[4] for w in WAYS]; print(f'    {g}:', ', '.join(f'{w} {y:.0f}' for w, y in zip(WAYS, x))); show(f'  {g}: lowest limit of the seven other ways (the study: {lo})', round(min(x)), lo, 2); show(f'    highest (the study: {hi})', round(max(x)), hi, 2)

print('6. One by one: at how many bodies would a leak have shown?')
PL = collections.defaultdict(list)
for r in table('planted.csv'): PL[r['group'], r['pictures_in_color'] == 'two or more'].append((int(r['found']), int(r['planted'])))
AT = [5.5, 6.5, 7.5, 9, 12.5]
def chance(e, c):
    """chance that the rule calls a leak of e errors: from the planted glows, straight lines between the classes"""
    if e < 5: return 0.
    if e <= AT[0]: return c[0]
    for a, b, u, v in zip(AT, AT[1:], c, c[1:]):
        if e <= b: return u + (v - u) * (e - a) / (b - a)
    return c[-1]
for g, usable, called, five, ten, per, strong in (('hildas', 1742, 2, 1306, 1526, 435, (143, 145)), ('trojans', 7250, 3, 2705, 6073, 900, (138, 144))):
    L = table(f'looks-{g}.csv'); curve = {}
    for two in (True, False):
        m = 0; curve[two] = []
        for f, n in PL[g, two]: m = max(m, f / n); curve[two].append(m)
    show(f'  {g}: bodies with a usable look', len({r['body'] for r in L}), usable); show('    looks called, all at fixed lights', sum(r['called'] != '' for r in L), called)
    for q, x in ((5000, five), (10000, ten)):
        miss = collections.defaultdict(lambda: 1.)
        for r in L:
            if int(r['pictures_beside']): miss[r['body']] *= 1 - chance(q / float(r['error_grams_s']), curve[int(r['pictures_in_color']) > 1])
        n = sum(1 - m for m in miss.values()); show(f'    {q // 1000} kilograms a second would have shown at', round(n), x, 2)
        if q == 5000: show('    none seen: fewer than one in', round(n / 2.996 / 5) * 5, per, 5)
    s = [sum(c[k] for two in (True, False) for c in PL[g, two][3:]) for k in (0, 1)]; show('    strong planted glows found', s[0], strong[0]); show('    of', s[1], strong[1])

LUCY = {'3548': 'Eurybates', '15094': 'Polymele', '11351': 'Leucus', '21900': 'Orus', '617': 'Patroclus'}
most = [max(float(r['leak_grams_s']), 0) + 1.64 * float(r['error_grams_s']) for r in table('looks-trojans.csv') if r['body'] in LUCY]
show("  looks at the five Trojans that Lucy will visit", len(most), 11); show('    at most, kilograms a second, lowest', round(min(most) / 1e3, 1), 1.0); show('    highest', round(max(most) / 1e3, 1), 3.6)

print('7. Small sums')
for g, x in zip(GROUPS, (280, 1060, 940)): show(f'  {g}: if one body in 20 leaked and the others not, it could lose, grams a second', 20 * said[g][5], x)
show('  14 grams a second in tons a year', round(14 * 3.15576e7 / 1e6, -1), 440)
def patch(grams, au):
    """square meters of bare frozen carbon dioxide facing the Sun: 95% of the sunlight taken in, loss of heat at about 105 kelvin, 598 kilojoules to turn a kilogram into gas"""
    return grams / ((.95 * 1361 / au ** 2 - .95 * 5.6704e-8 * 105 ** 4) / 598)
for g, au, x in (('comet-like', 2.9, 8), ('hildas', 4.0, 21), ('trojans', 5.2, 26)): show(f'  {g}: side of a square of bare ice that gives off the limit, meters', round(math.sqrt(patch(said[g][5], au))), x, 1)
print(ok, 'numbers as in the entry,', bad, 'not')
