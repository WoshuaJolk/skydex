"""Counts the numbers of the entry again. Plain Python 3, no packages, no network:   python3 check.py

gaia-light.csv  Gaia's single measurements of the star (all light = g, blue = bp, red = rp)
course.csv      how far the star swings, by telescope and year, and when in the beat it is brightest
asked.csv       the 104 stars of the search, and what the old maps say about them
The last lines compare the results with the numbers printed in the entry."""
import csv, math, os
from statistics import median, mean

HERE = os.path.dirname(os.path.abspath(__file__))
BEAT = 4.374035707964708                                  # days
SPANS = [2014.5, 2015.5, 2016.5, 2017.5, 2018.5, 2020.1]
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
TEST = []


def say(text, value, printed, off):
    ok = abs(value - printed) <= off
    TEST.append(ok)
    print(f"  {text}: {value:.4g} (entry {printed:g}){'' if ok else '   <-- DIFFERS'}")


def invert(A):
    "inverse of a small square matrix"
    n = len(A)
    M = [list(map(float, r)) + [float(i == j) for j in range(n)] for i, r in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        M[i] = [x / M[i][i] for x in M[i]]
        for r in range(n):
            if r != i:
                M[r] = [a - M[r][i] * b for a, b in zip(M[r], M[i])]
    return [r[n:] for r in M]


def fit(X, y):
    "least squares: numbers of the fit, and the inverse matrix for their errors"
    n = len(X[0])
    I = invert([[sum(r[i] * r[j] for r in X) for j in range(n)] for i in range(n)])
    b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(n)]
    return [sum(I[i][j] * b[j] for j in range(n)) for i in range(n)], I


def swing(points):
    "one wave through the points (day, magnitude). Points more than 4 times the usual distance away are left out. Returns swing, error, points left out, mean brightness"
    X = [[1, math.cos(2 * math.pi * t / BEAT), math.sin(2 * math.pi * t / BEAT)] for t, _ in points]
    y = [m for _, m in points]
    use = [True] * len(y)
    for _ in range(3):
        c, I = fit([x for x, u in zip(X, use) if u], [v for v, u in zip(y, use) if u])
        rest = [v - sum(a * b for a, b in zip(c, x)) for v, x in zip(y, X)]
        limit = 4 * 1.4826 * median(abs(r) for r, u in zip(rest, use) if u) + 1e-9
        fitted, use = use, [abs(r) < limit for r in rest]
    good = [r for r, u in zip(rest, use) if u]
    s = math.sqrt(sum((r - mean(good)) ** 2 for r in good) / len(good)) * math.sqrt(len(good) / max(len(good) - 3, 1))
    I = fit([x for x, u in zip(X, use) if u], good)[1]
    return 2 * math.hypot(c[1], c[2]), 2 * s * math.sqrt((I[1][1] + I[2][2]) / 2), len(y) - len(good), c[0]


# 1. Gaia: the swing in five spans
light = {b: [(float(r['day']), float(r['magnitude'])) for r in table('gaia-light.csv') if r['band'] == b] for b in ('g', 'bp', 'rp')}
year = lambda t: 2010 + t / 365.25
spans = {b: [swing([p for p in v if a <= year(p[0]) < z]) for a, z in zip(SPANS, SPANS[1:])] for b, v in light.items()}
print('Gaia, all light, swing in five spans')
for (s, e, out, _), printed, error in zip(spans['g'], (.061, .081, .117, .162, .188), (.005, .006, .006, .014, .008)):
    say('swing', s, printed, .0006)
    say('   its error', e, error, .0006)
print('  points left out as bad:', [x[2] for x in spans['g']])
say('last over first', spans['g'][-1][0] / spans['g'][0][0], 3.1, .06)
raw = [p for p in light['g'] if SPANS[0] <= year(p[0]) < SPANS[1]]
c, _ = fit([[1, math.cos(2 * math.pi * t / BEAT), math.sin(2 * math.pi * t / BEAT)] for t, _ in raw], [m for _, m in raw])
say('first swing with the two bad points left in', 2 * math.hypot(c[1], c[2]), .139, .0006)
say('single measurements in all three colors', sum(len(v) for v in light.values()), 176, 0)
say('largest change of the mean brightness', max(x[3] for x in spans['g']) - min(x[3] for x in spans['g']), .006, .0006)
pairs = [(b, r) for b, r in zip(spans['bp'], spans['rp']) if b[1] < .02 and r[1] < .02]
B, R = sum(b[0] for b, _ in pairs), sum(r[0] for _, r in pairs)
say('swing in blue over swing in red', B / R, 1.73, .006)
say('   its error', B / R * math.hypot(math.sqrt(sum(b[1] ** 2 for b, _ in pairs)) / B, math.sqrt(sum(r[1] ** 2 for _, r in pairs)) / R), .13, .006)

# 2. OGLE's map, 2001 to 2008. One wave makes a scatter of 0.31 times its height in these maps (measured on known Cepheids)
SCATTER, ERROR, CALM = .008, 1.05, .00564                 # this star's scatter; 5 percent for the error of a scatter; the calmest sixth of its neighbors
print('OGLE, 366 times from 2001 to 2008, infrared')
limit = math.sqrt((SCATTER * ERROR) ** 2 - CALM ** 2) / .31
say('largest swing that could hide', limit, .020, .0006)
say('if all of the scatter were swing', SCATTER * ERROR / .31, .027, .0006)
RED = 1.02                                                # swing in red light over swing in infrared
low = min(float(r['swing_in_red_light']) - 2 * float(r['error']) for r in table('course.csv') if r['telescope'] == 'ATLAS') / RED
say("ATLAS's lowest year, two errors taken off, over that limit: at least 3", low / limit, 4.4, .06)
say('   the same if all of the scatter were swing: still at least 3', low / (SCATTER * ERROR / .31), 3.2, .06)

# 3. The pace, from the first four spans: a straight line through the logarithm of the swing
g = [r for r in table('course.csv') if r['telescope'] == 'Gaia, all light'][:4]
X = [[1, float(r['mean_year']) - 2015] for r in g]
w = [float(r['swing_as_measured']) / float(r['error']) for r in g]
c, _ = fit([[a * k for a in x] for x, k in zip(X, w)], [math.log(float(r['swing_as_measured'])) * k for r, k in zip(g, w)])
print('The pace from 2015 to 2018')
say('years in which the swing doubles', math.log(2) / c[1], 2.1, .06)
say('growth with each beat, percent', 100 * (math.exp(c[1] * BEAT / 365.25) - 1), .4, .02)
say("times as fast as in Buchler and Kollath's example (17.4 years)", 17.4 / (math.log(2) / c[1]), 8, .5)
s = [float(r['swing_as_measured']) for r in g]
w = [1 / float(r['error']) for r in g]
c, _ = fit([[a * k for a in x] for x, k in zip(X, w)], [v * k for v, k in zip(s, w)])
say('a straight line starts from zero in', 2015 - c[0] / c[1], 2013, .3)

# 4. TESS and ATLAS
T = [r for r in table('course.csv') if r['telescope'] == 'TESS']
G = [r for r in T if r['piece'] == 'group of stretches']
v = [(float(r['swing_as_measured']), float(r['error'])) for r in G]
STEADY = .982                                             # the same comparison for eight known Cepheids around the star: they came out 1.8 percent smaller, too
print('TESS, against 2018 and 2019')
say('stretches used', sum(r['piece'].startswith('stretch') and not r['note'] for r in T), 43, 0)
say('2023, percent smaller', 100 * (1 - v[2][0] / v[0][0] / STEADY), 21, .6)
say('2025, percent smaller', 100 * (1 - v[3][0] / v[0][0] / STEADY), 14, .6)
top = lambda a, z: mean(float(r['light_top']) for r in T if r['light_top'] and a <= float(r['mean_year']) < z)
say('the brightest moment comes earlier in 2025 than before 2021, share of a beat', top(2018, 2021.3) - top(2024.5, 2026), .2, .02)
A = [float(r['swing_in_red_light']) for r in table('course.csv') if r['telescope'] == 'ATLAS']
print('ATLAS, 2022 to 2026')
for a, printed in zip(A, (.109, .106, .114, .117, .112)):
    say('swing', a, printed, .0006)

# 5. How often? One star came out of the 31 that could be asked
Q = [float(r['a_quiet_star_would_have_been_noticed']) for r in table('asked.csv') if r['a_quiet_star_would_have_been_noticed']]
n, share, all_stars = len(Q), sum(Q) / len(Q), 7773 + len(Q)       # 7,773: Cepheids of OGLE's older list with a swing of 0.07 or more today
print('How often')
say('stars asked about', n, 31, 0)
say('chance to notice a quiet one, percent', 100 * share, 15, .5)


def bound(k, n, p, upper):
    "95 percent range for k of n"
    lo, hi = 0., 1.
    for _ in range(80):
        x = (lo + hi) / 2
        q = sum(math.comb(n, i) * x ** i * (1 - x) ** (n - i) for i in range(k + (1 if upper else 0)))
        if upper: lo, hi = (x, hi) if q > p else (lo, x)
        else: lo, hi = (x, hi) if 1 - q < p else (lo, x)
    return lo


say('one in so many Cepheids (entry: about 1,100)', all_stars * share, 1155, 5)
say('   at most one in', all_stars / min(n, n * bound(1, n, .025, True) / share), 250, 3)
say('   at least one in (entry: about 46,000)', all_stars / (n * bound(1, n, .025, False) / share), 45600, 100)
near = [r for r in table('asked.csv') if r['a_quiet_star_would_have_been_noticed']]
say('stars of the 31 without an entry in the maps', sum(r['word_2001_2008'] == 'no entry' for r in near), 15, 0)
own = sum(float(r['noticed_by_the_exam_stars_there_are'] or 0) for r in near) / n
say('one in so many, if this star is judged by the 15 exam stars it has', all_stars * own, 1300, 10)

# 6. No room for a pair: widest star in an orbit of two beats, ten Suns in all, two like stars (Eggleton's formula)
orbit = 2 * BEAT / 365.25
print('Room in a close pair')
room = lambda q: 215.03 * .49 * q ** (2 / 3) / (.6 * q ** (2 / 3) + math.log(1 + q ** (1 / 3))) * (10 * orbit ** 2) ** (1 / 3)
say('room for each star, widths of the Sun', room(1), 15, .5)
say('Suns such a pair must weigh if 48 widths shall fit, two like stars', 10 * (48 / room(1)) ** 3, 356, 2)
say('   one of them ten times as heavy as the other', 10 * (48 / room(10)) ** 3, 100, 2)
print('All numbers agree with the entry' if all(TEST) else 'SOMETHING DIFFERS', f'({sum(TEST)} of {len(TEST)})')
