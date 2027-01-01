#!/usr/bin/env python3
"""Counts the two searches for a warm region of stars again from the tables beside this file.
Plain Python 3, no packages, no network, a few seconds.    python3 check.py"""
import csv, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PC = {33: 10., 65: 20., 130: 40.}                                  # radius of a ball: light-years -> parsecs
EDGE = {0: 0., 160: 50., 330: 100., 490: 150., 815: 250.}          # ranges of distance, the same way
good = bad = 0

def read(name):
    with open(os.path.join(HERE, name + '.csv')) as f:
        return list(csv.DictReader(f))

def is_(text, got, want, tol=0.):
    """one number counted again against the one in the entry"""
    global good, bad
    ok = abs(got - want) <= tol + 1e-9
    good += ok; bad += not ok
    show = '%d' % got if float(got).is_integer() else '%.3g' % got
    print('  %-5s %s: %s%s' % ('ok' if ok else 'WRONG', text, show, '' if ok else ' (entry: %s)' % want))

def place(row):
    a, d, r = math.radians(float(row['ra_deg'])), math.radians(float(row['dec_deg'])), float(row['distance_pc'])
    return r * math.cos(d) * math.cos(a), r * math.cos(d) * math.sin(a), r * math.sin(d)

def height(a, ea, f, ef, b, eb):
    """how many errors a ball is warmer than the stars in front and behind; None unless it beats each side by two errors"""
    wf, wb = ef ** -2, eb ** -2
    if (a - f) / math.hypot(ea, ef) < 1.999 or (a - b) / math.hypot(ea, eb) < 1.999:
        return None
    return (a - (f * wf + b * wb) / (wf + wb)) / math.sqrt(ea ** 2 + 1 / (wf + wb))

def chance(k, seen, usual, usual_side):
    """chance of k or more warm stars in a ball where `usual` are usual, if `seen` were met in front and behind where `usual_side` are usual (negative binomial; the usual rate has the weight of two warm stars)"""
    n, p = seen + 2., (usual_side + 2.) / (usual_side + 2. + usual)
    t = math.exp(math.lgamma(n + k) - math.lgamma(n) - math.lgamma(k + 1) + n * math.log(p) + k * math.log(1 - p))
    s = 0.
    for j in range(k, k + 400):
        s += t
        t *= (n + j) / (j + 1.) * (1 - p)
        if t < s * 1e-14:
            break
    return s

skies = read('shuffled-skies'); column = lambda c: [float(r[c]) for r in skies]
space, planted = read('space'), read('planted')

def judged(count, radius, lo, hi):
    """share of the space between two distances in which a ball could be judged: every ball stands for one cell of the grid, half a radius wide"""
    n = sum(int(r['balls_judged']) for r in space if r['count'] == count and int(r['radius_ly']) == radius and lo <= int(r['from_ly']) and int(r['to_ly']) <= hi)
    return n * (PC[radius] / 2) ** 3 / (4 / 3 * math.pi * (EDGE[hi] ** 3 - EDGE[lo] ** 3))

def found(count, radius, each, one_in, kelvin=300, when='before'):
    """planted regions found again, by range of distance (near ones first)"""
    return [int(r['found']) for r in planted if r['count'] == count and int(r['radius_ly']) == radius and int(r['share_of_each_star_in_a_million']) == each
            and int(r['one_star_in']) == one_in and int(r['kelvin']) == kelvin and r['when'].startswith(when)]

print('1. Are all stars of a region a little too warm?')
balls = read('balls-first')
n = lambda c, r: sum(int(x['balls_judged']) for x in space if x['count'] == c and int(x['radius_ly']) == r)
is_('balls judged, three sizes (35,676 from the rounded table, 35,675 in the study)', n('first', 33) + n('first', 65) + n('first', 130), 79467)
for radius, high, mark, as_high in ((33, 4.38, 7.38, 186), (65, 5.41, 6.74, 61), (130, 2.89, 4.66, 195)):
    L = []
    for r in balls:
        if int(r['radius_ly']) == radius:
            z = height(*[float(r[c]) for c in ('inside', 'inside_error', 'front', 'front_error', 'behind', 'behind_error')])
            if z is None or abs(z - float(r['height'])) > .01:
                bad += 1; print('  WRONG height in balls-first.csv', r)
            L.append(z or 0.)
    s = column('first_%d' % radius)
    is_('radius %d light-years: highest ball, errors' % radius, max(L), high, .006)
    is_('   highest of 199 shuffled skies (the mark)', max(s), mark, .006)
    is_('   balls above the mark', sum(z > max(s) for z in L), 0)
    is_('   shuffled skies as high', sum(x >= max(L) for x in s), as_high)
    m = []                                                         # the highest ball once more, from its single stars
    for part in ('inside', 'front', 'behind'):
        q = [(float(r['value_in_a_million']), float(r['error_in_a_million']) ** -2) for r in read('stars-of-highest-balls') if int(r['radius_ly']) == radius and r['part'] == part]
        m += [sum(v * w for v, w in q) / sum(w for _, w in q), sum(w for _, w in q) ** -.5]
    is_('   the same ball from its single stars', height(*m), high, .02)
is_('planted regions found, radius 65, 3 in 10,000, every star', sum(found('first', 65, 300, 1)), 239)
is_('   the same again with other random numbers, after the count', sum(found('first', 65, 300, 1, when='after')), 239)
is_('   1 in 10,000, of 240', sum(found('first', 65, 100, 1)), 187)
is_('space judged, radius 65, out to 815 light-years, of 100', 100 * judged('first', 65, 0, 815), 57, .5)

print('2. Do stars that are clearly too warm stand together?')
stars = read('warm-stars'); P = [place(r) for r in stars]; D = [float(r['distance_pc']) for r in stars]
is_('clearly warm stars', sum(float(r['deviation_in_errors']) > 5 for r in stars), 393)
is_('stars in the list', int(next(r['stars'] for r in space if r['count'] == 'second')), 132221)
is_('balls judged, two sizes', n('second', 65) + n('second', 130), 50869)
for radius, warm, of, usual, as_high, mark in ((65, 6, 163, .4, 64, 5.83), (130, 15, 1511, 2.4, 7, 4.90)):
    R = PC[radius]; best = (0.,); off = 0
    for r in read('balls-second'):
        if int(r['radius_ly']) != radius:
            continue
        c = place(r); d = float(r['distance_pc']); k = side = 0; cosine = math.cos(min(R / d, .5))
        for p, e in zip(P, D):
            x = e - d
            if abs(x) <= R and (p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 + (p[2] - c[2]) ** 2 <= R * R:
                k += 1
            elif 1.25 * R < abs(x) < 3 * R and p[0] * c[0] + p[1] * c[1] + p[2] * c[2] >= cosine * d * e:
                side += 1
        off += k != int(r['warm']) or side != int(r['warm_front_behind'])
        u, v = float(r['usual_inside']), float(r['usual_front_behind']); here = u * (side + 2) / (v + 2)
        z = -math.log10(chance(k, side, u, v)) if k > here and k > 1 else 0.
        if abs(z - float(r['height'])) > .01 and k == int(r['warm']) and side == int(r['warm_front_behind']):
            bad += 1; print('  WRONG height in balls-second.csv', r)
        if z > best[0]:
            best = (z, k, int(r['stars']), here)
    s = column('second_%d' % radius)
    is_('radius %d light-years: balls whose count of warm stars differs (places are rounded)' % radius, off, 0, 2)
    is_('   the most crowded ball: warm stars', best[1], warm)
    is_('   stars in it', best[2], of)
    is_('   usual there', best[3], usual, .05)
    is_('   highest of 199 shuffled skies (the mark)', max(s), mark, .006)
    is_('   balls above the mark', int(best[0] > max(s)), 0)
    is_('   shuffled skies as high', sum(x >= best[0] for x in s), as_high)
a = found('second', 130, 1000, 5); b = found('second', 65, 3000, 5)
for x, want in zip(a, (60, 59, 58)):
    is_('planted regions found, radius 130, one star in five, 1 in 1,000, of 60', x, want)
for x, want in zip(b, (60, 56, 57, 49)):
    is_('planted regions found, radius 65, one star in five, 3 in 1,000, of 60', x, want)
is_('space judged, radius 130, 160 to 815 light-years, of 100', 100 * judged('second', 130, 160, 815), 84, .5)
is_('space judged, radius 65, nearer than 490 light-years, of 100', 100 * judged('second', 65, 0, 490), 69, .6)

def whole(radius, hits, ranges):
    """chance to find one region placed at random in the whole space of these ranges: judged share times found share, weighted by space"""
    v = [EDGE[h] ** 3 - EDGE[l] ** 3 for l, h in ranges]
    return 100 * sum(x / 60 * judged('second', radius, l, h) * w for x, w, (l, h) in zip(hits, v, ranges)) / sum(v)
is_('chance for one region of radius 130, 160 to 815 light-years away, of 100', whole(130, a, [(160, 330), (330, 490), (490, 815)]), 81, .6)
is_('chance for one region of radius 65, nearer than 490 light-years, of 100', whole(65, b[:3], [(0, 160), (160, 330), (330, 490)]), 65, .6)

print('3. Known answer for the first count: do groups of young stars come out warm?')
for name, lo, hi, want, err, many in (('younger than 50 million years', 0, 10 ** 1.7, 6.3, 1.2, 87), ('50 to 200 million', 10 ** 1.7, 10 ** 2.3, 5.1, 1.3, 73), ('200 to 500 million', 10 ** 2.3, 10 ** 2.7, -.4, 1.9, 33), ('older than 500 million', 10 ** 2.7, 1e9, -3.7, 2.3, 22)):
    q = [(float(r['heat_in_a_million']), float(r['error']) ** -2) for r in read('groups') if lo <= float(r['age_million_years']) < hi]
    is_(name + ', groups', len(q), many)
    is_('   together, in a million of their light', sum(v * w for v, w in q) / sum(w for _, w in q), want, .06)
    is_('   error', sum(w for _, w in q) ** -.5, err, .06)

print('4. The second agent\'s own planted regions (own program, own random numbers)')
for r in read('planted-by-second-agent-sums'):
    q = [x for x in read('planted-by-second-agent') if x['test'] == r['test']]
    is_('%s, of %s' % (r['what'], r['planted']), sum(float(x['height']) > float(x['mark']) for x in q), int(r['found']))
    if len(q) != int(r['planted']):
        bad += 1; print('  WRONG number of lines')
print('%d numbers agree, %d do not' % (good, bad))
sys.exit(1 if bad else 0)
