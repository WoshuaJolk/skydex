"""Counts the numbers of the entry again. Needs Python 3 and nothing else, about a second.

python3 recount.py
Part 1 to 4 count in the tables. Part 5 works out the chances of 41 candidates from scratch, with a simple program that
shares no code with programs/. Ends with an error if a number doesn't fit.
"""
import csv
import math
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
bad = []


def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))


def check(what, value, printed, digits=0):
    ok = abs(value - printed) <= 0.5 * 10**-digits + 1e-9
    print('%-4s %-74s %s' % ('ok' if ok else 'NO', what, ('%.' + str(digits) + 'f') % value))
    if not ok:
        bad.append(what)


def middle(v, share=0.5):
    v = sorted(v)
    k = share * (len(v) - 1)
    i = min(int(k), len(v) - 2)
    return v[i] + (k - i) * (v[i + 1] - v[i])


def ranks(v):
    """Equal values share the middle rank"""
    order, out, i = sorted(range(len(v)), key=v.__getitem__), [0.0] * len(v), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def correlation(a, b):
    p, q = sum(a) / len(a), sum(b) / len(b)
    return sum((x - p) * (y - q) for x, y in zip(a, b)) / math.sqrt(sum((x - p)**2 for x in a) * sum((y - q)**2 for y in b))


rows = table('candidates.csv')
listed, rebuilt, repaired, older = ([float(r[c]) for r in rows] for c in
                                    ('chance_listed', 'chance_rebuilt', 'chance_repaired', 'chance_repaired_older_curve'))
ring = [float(r['ring_arcsec']) for r in rows]
n = len(rows)

print('1. The list and the sums')
check('candidates', n, 4110)
check('sum of the printed chances', sum(listed), 2165)
check('  in percent of all candidates', 100 * sum(listed) / n, 53)
check('sum of the repaired chances', sum(repaired), 3446)
check('sum of the repaired chances, older brightness curve', sum(older), 2716)
check('printed chance above 0.9', sum(p > 0.9 for p in listed), 1311)
once = [i for i in range(n) if rows[i]['repeat'] != 'yes']
check('galaxies listed twice', n - len(once), 21)
check('sum of the repaired chances, each galaxy once', sum(repaired[i] for i in once), 3428)
check('candidates without a measured star speed', sum(not r['speed_km_s'] for r in rows), 1811)
check('rank correlation of printed and repaired, from the rounded table', correlation(ranks(listed), ranks(repaired)), 0.96, 2)

print('\n2. Does the reading with the square picture give the printed chances? The four marks')
off = [a - b for a, b in zip(rebuilt, listed)]
check('correlation (needed: over 0.995)', correlation(rebuilt, listed), 0.998, 3)
check('middle difference (needed: under 0.01)', abs(middle(off)), 0.001, 3)
check('scatter, half of the middle 68 percent (needed: under 0.02)', (middle(off, 0.84) - middle(off, 0.16)) / 2, 0.007, 3)
check('sum', sum(rebuilt), 2138)
check('sum too low by percent (needed: under 1), MISSED', 100 * (1 - sum(rebuilt) / sum(listed)), 1.2, 1)

print('\n3. Mean chance by ring size, in percent')
for lo, hi, many, a, b, c in ((0, 0.3, 433, 2, 23, 7), (0.3, 0.5, 773, 11, 65, 29), (0.5, 0.75, 830, 32, 93, 61),
                              (0.75, 1, 746, 71, 100, 88), (1, 1.5, 1017, 98, 100, 98), (1.5, 9, 311, 89, 100, 100)):
    m = [i for i in range(n) if lo <= ring[i] < hi]
    check('ring %.2f to %.2f arcseconds: candidates' % (lo, hi), len(m), many)
    for name, v, want in (('printed', listed, a), ('repaired', repaired, b), ('repaired, older curve', older, c)):
        check('  ' + name, 100 * sum(v[i] for i in m) / len(m), want)
m = [i for i in range(n) if 0.3 <= ring[i] < 0.75]
for name, v, want in (('printed', listed, 11), ('repaired', repaired, 40), ('repaired, older curve', older, 23)):
    check('lenses promised among 50 with rings of 0.3 to 0.75: ' + name, 50 * sum(v[i] for i in m) / len(m), want)

print("\n4. Other people's tables")
pairs = [r['hubble_grade'] for r in table('older-pairs.csv') if r['speed_km_s']]
check('older pairs with a measured speed', len(pairs), 117)
check('  sure lenses in the Hubble pictures', pairs.count('A'), 62)
check('  with the possible ones', pairs.count('A') + pairs.count('B'), 77)
tested = table('misread.csv')
check("candidates above 0.9 in Haden Wasserbaech's test", len(tested), 245)
for name, part, many, first, second in (('without a measured star speed', [r for r in tested if not r['speed_km_s']], 91, 48, 49),
                                        ('with a measured star speed', [r for r in tested if r['speed_km_s']], 154, 9, 11)):
    check('  ' + name, len(part), many)
    check('    flagged by the first test', sum(r['first_test'] != 'none' for r in part), first)
    check('    flagged by the second test', sum(r['second_test'] != 'none' for r in part), second)
top = [i for i in once if listed[i] > 0.9]
check('whole list above 0.9, each galaxy once', len(top), 1304)
check('  without a measured star speed', sum(not rows[i]['speed_km_s'] for i in top), 608)

print('\n5. From scratch: 41 candidates, every hundredth of the list')
C, BLUR, FIBER = 299792.458, 1.1 / 2.354820, 0.75
OM = 0.3097                                                   # share of matter; the rest is dark energy


def distance(z, steps=200):
    """Distance in megaparsecs, flat universe, Hubble constant 67.7"""
    h = z / steps
    return C / 67.7 * h * sum(1 / math.sqrt(OM * (1 + (k + 0.5) * h)**3 + 1 - OM) for k in range(steps))


def line(x, xs, ys):
    """Straight lines between the points"""
    if x <= xs[0]:
        return ys[0]
    for a, b, c, d in zip(xs, xs[1:], ys, ys[1:]):
        if x <= b:
            return c + (d - c) * (x - a) / (b - a)
    return ys[-1]


def bend(z):
    """Drake and others 2013: line strength where the curve bends, and its slope"""
    xs = (0.35, 0.53, 1.19, 1.46, 1.64)
    cm = distance(z) * (1 + z) * 3.0857e24
    return line(z, xs, [10**(q + 7) for q in (33.90, 34.13, 34.61, 34.76, 34.73)]) / (4 * math.pi * cm * cm * 1e-17), line(z, xs, (-1.06, -1.68, -0.99, -0.91, -0.91))


TURN = [math.cos((k + 0.5) * math.pi / 48) for k in range(48)]
FINE, WIDE = 0.05, [0.05 * k for k in range(280)]


def caught(x):
    """Share of a point's light in the fiber, x arcseconds from its center"""
    total, dr = 0.0, FIBER / 40
    for k in range(40):
        r = (k + 0.5) * dr
        total += r * sum(math.exp(-(r * r + x * x - 2 * r * x * c) / (2 * BLUR * BLUR)) for c in TURN) / 48
    return total * dr / (BLUR * BLUR)


CATCH = [caught(x) for x in WIDE]


def catch(x):
    k = x / FINE
    i = int(k)
    return CATCH[i] + (k - i) * (CATCH[i + 1] - CATCH[i]) if i + 1 < len(CATCH) else 0.0


PLACES = [0.05 * k for k in range(61)]                        # the far galaxy's distance from the line of sight
SPOTS = [0.02 * (k + 0.5) for k in range(300)]
SIZE = 0.35 / 1.67835                                         # half of the light within 0.35 arcseconds
LIGHT = [[r * 0.02 * sum(math.exp(-math.sqrt(max(r * r + b * b - 2 * r * b * c, 0)) / SIZE) for c in TURN) / 48 / SIZE**2
          for r in SPOTS] for b in PLACES]


def share(size):
    """f: share of the far galaxy's whole light in the fiber, for each place. size: radius of the ring"""
    gain = []
    for r in SPOTS:
        g = (1 + size / r) * catch(r + size)
        if r < size:
            g += (size / r - 1) * catch(size - r)
        gain.append(g)
    return [sum(a * b for a, b in zip(row, gain)) for row in LIGHT]


def chance(size, strength, z_far, extra):
    if size >= 3:
        return 1.0
    star, slope = bend(z_far)
    logs = []
    for b, f in zip(PLACES[1:], share(size)[1:]):
        s = strength * CATCH[0] / max(f, 1e-200) / star
        logs.append(math.log(b) + (slope + 1) * math.log(s) - s - extra * math.log(max(f, 1e-200)))
    top = max(logs)
    w = [0.0] + [math.exp(q - top) for q in logs]
    total = [0.0]
    for a, b in zip(w, w[1:]):
        total.append(total[-1] + (a + b) / 2)
    return line(size, PLACES, total) / total[-1]


some = rows[49::100]
mine, extra, wide = [], [], []
for r in some:
    near, far = float(r['z_near']), float(r['z_far'])
    speed = float(r['speed_km_s'] or 250)
    size = 4 * math.pi * (speed / C)**2 * (1 - distance(near) / distance(far)) * 206264.8
    wide.append(abs(size / float(r['ring_arcsec']) - 1))
    mine.append(chance(size, float(r['line_strength']), far, 0))
    extra.append(chance(size, float(r['line_strength']), far, 1))
theirs = [float(r['chance_repaired']) for r in some]
print('     sum of the printed chances %.1f, repaired in our table %.1f, repaired from scratch %.1f, with the extra 1/f %.1f'
      % (sum(float(r['chance_listed']) for r in some), sum(theirs), sum(mine), sum(extra)))
print('     largest single difference from our table %.3f; ring sizes differ by at most %.2f percent' % (max(abs(a - b) for a, b in zip(mine, theirs)), 100 * max(wide)))
if abs(sum(mine) - sum(theirs)) > 0.5 or max(abs(a - b) for a, b in zip(mine, theirs)) > 0.05 or max(wide) > 0.01:
    bad.append('from scratch')

print('\n' + ('All numbers fit.' if not bad else 'These do NOT fit: ' + '; '.join(bad)))
raise SystemExit(1 if bad else 0)
