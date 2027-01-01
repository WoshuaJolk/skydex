#!/usr/bin/env python3
"""Counts the numbers of this follow-up again, from the tables here and from the page's own tables.
Plain Python 3, no packages, no network. License: Apache-2.0."""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, *['..'] * 4, 'code', 'webb-nircam-false-motion')
ok = bad = 0

def show(what, got, said, off=0.):
    global ok, bad
    good = abs(got - said) <= off + 1e-9; ok, bad = ok + good, bad + (not good)
    print(f"{'ok ' if good else 'NOT'} {what}: {got:g}" + ('' if good else f' (the text says {said:g})'))

def table(path):
    with open(path, newline='') as f: return list(csv.DictReader(f))

# the page's formulas, pixels counted from 0
def b4(x, y): return 8.15 + .005 * (x - 1000), -21.45 + .005 * (y - 650)
def b2(x, y): return 8.15 + 9.55 + .005 * (x - 1000 - 175), -21.45 + .65 + .005 * (y - 650 - 203)

def line(x, y):
    """straight line: slope, its error"""
    n = len(x); mx, my = sum(x) / n, sum(y) / n; sx = sum((a - mx) ** 2 for a in x); k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sx
    r = sum((b - my - k * (a - mx)) ** 2 for a, b in zip(x, y)); return k, math.sqrt(r / (n - 2) / sx)

print('1. Six spots against the rule for B2, nothing adjusted')
S = table(os.path.join(HERE, 'spots.csv'))
SAID = {('first', 'Helene'): (14.9, -22.2, .7, .7), ('second', 'Helene'): (16.1, -21.8, .5, 1.2), ('first', 'Enceladus'): (13.6, -19.3, 1., .9), ('second', 'Enceladus'): (14., -17.8, .9, 1.3), ('first', 'Tethys'): (14.4, -18.8, 2., 1.2), ('second', 'Dione'): (14.7, -21.2, 1.6, .9)}
for count, wander in (('first', ((.0041, .0006), (.0044, .0008))), ('second', ((.0049, .0003), (.0045, .0003)))):
    miss = []; flat = []; chance = []; X = []; Y = []; R = []; U = []
    for s in S:
        x, y, r, u = [float(s[k + count]) for k in ('x_', 'y_', 'right_', 'up_')]; q = b2(x, y); d = math.hypot(r - q[0], u - q[1]); miss.append((r - q[0], u - q[1])); flat.append(math.hypot(r - 17.7, u + 20.8)); X.append(x); Y.append(y); R.append(r); U.append(u); t = SAID[s['visit'], s['moon']]
        if count == 'first': show(f"  {s['moon']}, {s['visit']} visit: rule, to the right", round(q[0], 1), t[0], .1); show('    rule, up', round(q[1], 1), t[1], .1)
        show(f"  {s['moon']}, {s['visit']} visit, {count} count: apart, pixels", round(d, 1), t[2 if count == 'first' else 3], .1); z = math.hypot(r, u); n = sum(math.hypot(z * math.cos(a / 1000) - q[0], z * math.sin(a / 1000) - q[1]) <= d for a in range(6284)); chance.append(n / 62.84)
    show('  worst chance that a random direction comes as close, in 100', round(max(chance), 1), 1.4 if count == 'first' else .6, .1)
    show('  spots that fit better with the 0.005 terms than without', sum(math.hypot(*m) < f for m, f in zip(miss, flat)), 6)
    show('  without them they are apart by at least', round(min(flat), 1), 2.2 if count == 'first' else 2.4, .1); show('    at most', round(max(flat), 1), 4. if count == 'first' else 3.7, .1)
    for t, c, d, (k, e) in (('x', X, R, wander[0]), ('y', Y, U, wander[1])): g = line(c, d); show(f'  offset in {t} for each pixel the moon moves', round(g[0], 4), k, .0001); show('    error', round(g[1], 4), e, .0001)
    if count == 'second': show('  middle miss to the right', round(sum(m[0] for m in miss) / 6, 1), .4, .1); show('    up', round(sum(m[1] for m in miss) / 6, 1), -.9, .1)
show('spread of the places on B2 in x', max(X) - min(X), 495, 2); show('  in y', max(Y) - min(Y), 881, 2)

print('2. How well does the rule fit stars? (the page\'s tables, bright stars; how far beside the rule, along the circle, the response is largest)')
def responses(name):
    with open(os.path.join(PAGE, name + '.csv'), newline='') as f: r = list(csv.reader(f))
    if name.endswith('responses'): r = [x[2:] for x in r[1:]]
    return [[float(v) for v in x] for x in r]
def beside(c, reach):
    w = [c[a % 360] for a in range(-12, 13)]; i = w.index(max(w))
    if i in (0, 24): return None
    a, b, d = w[i - 1:i + 2]; return abs(math.radians(i - 12 + .5 * (a - d) / (a - 2 * b + d)) * reach)
M = []; stars = 0; B2 = []
for objects, curves, new in (('train-checks', 'train-responses', 0), ('hold-checks', 'hold-responses', 0), ('primer-checks', 'primer-responses', 0), ('pilot-objects', 'pilot-adjusted', 1), ('test-objects', 'test-adjusted', 1)):
    c = responses(curves)
    for i, s in enumerate(table(os.path.join(PAGE, objects + '.csv'))):
        if min(float(s['peak']), float(s['peak2'])) <= 5000: continue
        p = b4(float(s['x']), float(s['y'])); q = b2(float(s['x2']), float(s['y2'])) if new else (p[0] + 9.55, p[1] + .65); stars += 1; M += [beside(c[2 * i], math.hypot(*p)), beside(c[2 * i + 1], math.hypot(*q))]; B2.append((float(s['x2']), float(s['y2'])))
M = sorted(99. if m is None else m for m in M); show('  star pictures, B4 and B2', len(M), 94); show('  two of three lie within, pixels', round(M[round(len(M) * .68) - 1], 1), 1., .1); show('  within 2 pixels, in 100', round(100 * sum(m <= 2 for m in M) / len(M)), 90, 1)
print(f'    these stars stood on B2 between x {min(b[0] for b in B2):.0f} and {max(b[0] for b in B2):.0f}, y {min(b[1] for b in B2):.0f} and {max(b[1] for b in B2):.0f}')

print('3. Do the two formulas join at the gap between the chips?')
# a place on B2 in B4's pixels, continued straight across the gap (from the coordinates in the heads of two pictures taken at the same moment)
def across(x, y): return 2205 + .9950 * x - .0140 * y, -6 + .0162 * x + .9980 * y
for x, y, X4, Y4 in ((1175, 853, 3364, 866), (0, 0, 2205, -6), (2047, 2047, 4202, 2065)):
    a = across(x, y); show(f'  B2 ({x}, {y}) lies on B4 continued at x', round(a[0]), X4, 12); show('    y', round(a[1]), Y4, 12)
D = [(b2(x, y)[0] - b4(*across(x, y))[0], b2(x, y)[1] - b4(*across(x, y))[1]) for x in (0, 1023, 2047) for y in (0, 1023, 2047)]
show('  B2 rule less B4 rule continued, to the right: farthest from zero', round(min(d[0] for d in D), 1), -2.4, .1); show('    up', round(min(d[1] for d in D), 1), -.5, .1)
a = across(1175, 853); show('  way from B4 (1000, 650) to B2 (1175, 853), pixels', round(a[0] - 1000, -1), 2360, 20); show('    change of the offset for each of them', round(9.55 / (a[0] - 1000), 4), .0040, .0001)
far = [math.hypot(*f(x, y)) * .0312 for f in (b4, b2) for x in (100, 1947) for y in (100, 1947)]; show('  distance of the spot by the rule, arcseconds, shortest in the corners of both chips', round(min(far), 1), .5); show('    longest', round(max(far), 1), 1.)

print('4. Round spot or streak?')
def solve(A, B):
    n = len(B); m = [r[:] + [b] for r, b in zip(A, B)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i])); m[i], m[p] = m[p], m[i]
        for r in range(n):
            if r != i:
                f = m[r][i] / m[i][i]; m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]
def ground(a, b, order): return [(a * 10) ** i * (b * 10) ** j for i in range(order + 1) for j in range(order + 1 - i)]
def squares(G, z):
    n = len(G[0]); c = solve([[sum(g[i] * g[j] for g in G) for j in range(n)] for i in range(n)], [sum(g[i] * v for g, v in zip(G, z)) for i in range(n)]); return c, sum((sum(a * b for a, b in zip(g, c)) - v) ** 2 for g, v in zip(G, z))
CELLS = {}
for r in table(os.path.join(HERE, 'cells.csv')): CELLS.setdefault((r['visit'], r['moon']), []).append((float(r['away_from_moon_arcsec']), float(r['across_arcsec']), float(r['light_millionths_of_moon'])))
LIGHT = []
for k, c in CELLS.items():
    big = k[1] != 'Enceladus'; near = [q for q in c if math.hypot(q[0], q[1]) < (.25 if big else .2)]; G = [ground(a, b, 3 if big else 2) for a, b, _ in near]; z = [q[2] for q in near]
    def rest(p): return squares([[math.exp(-((a - p[0]) / p[2]) ** 2 / 2 - ((b - p[1]) / p[3]) ** 2 / 2)] + g for (a, b, _), g in zip(near, G)], z)[1]
    p = [0., 0., .045, .045]; best = rest(p); step = .01
    while step > .0004:
        better = False
        for i in range(4):
            for s in (step, -step):
                t = p[:]; t[i] += s
                if t[2] < .015 or t[3] < .015: continue
                v = rest(t)
                if v < best: p, best, better = t, v, True
        if not better: step /= 2
    show(f'  {k[1]}, {k[0]} visit: length over width', round(p[2] / p[3], 2), {'Tethys': .89, 'Dione': .95}.get(k[1], 1.0 if k[0] == 'first' else .95), .04)
    own = float(next(s['radius_arcsec'] for s in S if (s['visit'], s['moon']) == k))
    for r1 in (own + .08, own + .1):
        for o in (2, 3):
            ring = [q for q in c if r1 < math.hypot(q[0], q[1]) < r1 + .1]; g = squares([ground(a, b, o) for a, b, _ in ring], [q[2] for q in ring])[0]; LIGHT.append(sum(v - sum(x * y for x, y in zip(ground(a, b, o), g)) for a, b, v in c if math.hypot(a, b) <= r1) / 100)
show('  light of the spots, parts in 10,000 of the moon, lowest', round(min(LIGHT), 1), 1.5, .1); show('    highest', round(max(LIGHT), 1), 3., .1)
w = [1.007 + i * .001 for i in range(1332)]; sun = [1 / l ** 4 / (math.exp(14388 / 5772 / l) - 1) for l in w]; m = sum(a * b for a, b in zip(w, sun)) / sum(sun); s = math.sqrt(sum((a - m) ** 2 * b for a, b in zip(w, sun)) / sum(sun))
show('  bent light: a streak 0.76 arcseconds out would begin at', round(.76 * 1.007 / m, 1), .5); show('    and end at', round(.76 * 2.338 / m, 1), 1.2); show('    its length, as one sigma', round(.76 * s / m, 1), .2)
print(ok, 'numbers as in the text,', bad, 'not')
