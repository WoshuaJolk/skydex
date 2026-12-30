#!/usr/bin/env python3
"""Counts the numbers of this follow-up again from the attached tables and the page's own. Plain Python, no packages, loads nothing. A few seconds.

Where did the extra light stand? Place of the star along Gaia's scan (thousandths of an arcsecond), scan angle a, time t in years from 2017.5:
  w = (x + u t) sin a + (y + v t) cos a + parallax * p + color * c + s/(1+s) (X sin a + Y cos a)
s = extra light as a share of the star's normal light at that time (from Gaia's G, zero before October 2017); X (east), Y (north) = its place against the star."""
import csv, os
from math import cos, exp, hypot, log, pi, radians, sin, sqrt
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(HERE, '../../../../code/star-flash-2017-then-hot-dust-j131629-hendrik')
read = lambda folder, name: list(csv.DictReader(open(os.path.join(folder, name + '.csv'))))
bad = 0


def say(what, counted, text):
    global bad
    ok = counted == text; bad += not ok; print(f"{'ok ' if ok else 'BAD'} {what}: {counted}" + ('' if ok else f' (text: {text})'))


def median(v): v = sorted(v); return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


def inverse(M):
    n = len(M); A = [list(r) + [float(i == j) for j in range(n)] for i, r in enumerate(M)]
    for i in range(n):
        k = max(range(i, n), key=lambda q: abs(A[q][i])); A[i], A[k] = A[k], A[i]; A[i] = [v / A[i][i] for v in A[i]]
        for q in range(n):
            if q != i and A[q][i]: f = A[q][i]; A[q] = [a - f * b for a, b in zip(A[q], A[i])]
    return [r[n:] for r in A]


def fit(rows, w):                                                      # least squares; values more than 5.2 errors off are left out
    keep = range(len(rows)); n = len(rows[0])
    for _ in range(3):
        N = [[sum(rows[i][a] * rows[i][b] for i in keep) for b in range(n)] for a in range(n)]; V = inverse(N); y = [sum(rows[i][a] * w[i] for i in keep) for a in range(n)]
        q = [sum(V[a][b] * y[b] for b in range(n)) for a in range(n)]; r = [v - sum(a * b for a, b in zip(R, q)) for v, R in zip(w, rows)]; keep = [i for i in range(len(rows)) if abs(r[i]) < 5.2]
    chi = sum(r[i] ** 2 for i in keep); f = chi / (len(keep) - n); return q, [[v * max(1, f) for v in R] for R in V], chi, f


print('1. Where did the extra light stand?')
T = [[float(v) for v in r.values()] for r in read(HERE, 'strips')]; STAR = 850
def light(moving=True, planted=(0, 0), without=()):                    # moving: the extra light moves with the star; else it stands still in the sky
    rows, w = [], []
    for n, t, a, y, e, p, c, s in T:
        if n in without: continue
        S, C, k = sin(a), cos(a), s / (1 + s); m = 1 if moving else 1 - k
        rows.append([v / e for v in (S * m, C * m, t * S * m, t * C * m, p * m, c, k * S, k * C)]); w.append((y + k * (planted[0] * S + planted[1] * C)) / e)
    return fit(rows, w)


Z = [[float(v) for k, v in r.items() if k != 'gaia_source_id'] for r in read(HERE, 'steady_stars')]
wide = [max(1, sqrt(sum((z[i] / z[i + 1]) ** 2 for z in Z) / len(Z))) for i in (0, 2)]; say('19 steady stars: scatter over calculated error, east and north', tuple(round(v, 2) for v in wide), (1.0, 1.38))
say('steady stars within 3 errors of zero, with the calculated errors', (sum(abs(z[0]) < 3 * z[1] and abs(z[2]) < 3 * z[3] for z in Z), len(Z)), (18, 19))
far = sorted(hypot(z[0], z[2]) for z in Z); say('steady stars closer than 3.4', sum(v < 3.4 for v in far), 17); say('largest false distances of steady stars', [round(v, 1) for v in far[-2:]], [4.8, 5.5])
q, V, chi, f = light(); X, Y = q[6:]; E = [sqrt(V[6 + i][6 + i]) * wide[i] for i in (0, 1)]
say('passes, single values, misfit per value', (len({r[0] for r in T}), len(T), round(f, 1)), (66, 582, 1.1)); say('the extra light: east, its error, north, its error', tuple(round(v, 1) for v in (X, E[0], Y, E[1])), (.1, 1.2, .8, 1.3))
def closer(q, V, step=1 / 16):                                         # 95 and 99.9 in 100 lie closer than this; errors widened by the steady stars
    X, Y = q[6:]; G = inverse([[V[6 + i][6 + j] * wide[i] * wide[j] for j in (0, 1)] for i in (0, 1)]); P = []
    for i in range(-160, 161):
        for j in range(-160, 161): a, b = i * step, j * step; P.append((hypot(a, b), exp(-.5 * (G[0][0] * (a - X) ** 2 + 2 * G[0][1] * (a - X) * (b - Y) + G[1][1] * (b - Y) ** 2))))
    P.sort(); total = sum(p for _, p in P); limit = []; run = 0
    for r, p in P:
        run += p
        if run > (.95, .999)[len(limit)] * total: limit.append(r)
        if len(limit) == 2: return limit


say('closer than, 95 and 99.9 in 100', [round(v, 1) for v in closer(q, V)], [3.4, 5.1])
early = light(without={r[0] for r in T if r[7] > 0 and r[1] > .8}); late = light(without={r[0] for r in T if r[7] > 0 and r[1] < 1.25})
say('closer than, 95 in 100: light until March 2018 alone, after September 2018 alone', (round(closer(*early[:2])[0], 1), round(closer(*late[:2], .5)[0])), (4.1, 38)); say('in Earth-Sun distances at 850 parsecs: 3.4 and 5.5', (round(3.4 * .85, 1), round(5.5 * .85, 1)), (2.9, 4.7))
say('a second light 20 thousandths away could have given at most this share of the extra light', round(5.5 / 20, 2), .28)
b = light(planted=(20, -10))[0]; say('planted 20 east, 10 south, comes back as', (round(b[6] - X, 1), round(b[7] - Y, 1)), (20, -10))
bright = sorted({r[0] for r in T if r[7] > .03}); half = [light(without=bright[i::2])[0][6:] for i in (0, 1)]; say(f'without every second of the {len(bright)} brightest passes: largest distance', round(max(hypot(*h) for h in half), 1), 2.2)
say("the star's motion a year and its parallax", (round(hypot(q[2], q[3]), 1), round(q[4], 2)), (4.9, 1.15)); still = light(moving=False); say('misfit of a light that stands still in the sky, more than one that moves along', round(still[2] - chi), 9)
say('that light at the start of 2018, against the star', tuple(round(still[0][6 + i] - still[0][i] - still[0][2 + i] * .5, 1) for i in (0, 1)), (.7, .8))
m = {int(r['distance_mas']): int(r['least_misfit']) for r in read(HERE, 'far_places')}; say('farther places: least misfit from 7 to 300 thousandths, at 350', (min(v for k, v in m.items() if 7 <= k <= 300), m[350]), (12, -1))
H = read(HERE, 'nameless_test'); hidden = [(round(hypot(float(r['hidden_X_mas']), float(r['hidden_Y_mas']))), round(hypot(float(r['found_X_mas']), float(r['found_Y_mas'])), 1), r['answer']) for r in H if r['hidden_X_mas']]
say('test without names: hidden at, found at, answer', sorted(hidden), [(6, 4.8, "can't tell"), (15, 14.6, 'beside it'), (45, 35.9, 'beside it')]); say("the other five, this star is F", [r['answer'] for r in H if not r['hidden_X_mas']], ["at the star's place"] * 5)
print('2. By chance?')
sky = 4 * pi * (180 / pi * 3600) ** 2; say('10,000 supernovae a year, ten years, 41.6 million stars, within 5.5 thousandths: chance', round(1e4 * 10 * 41.6e6 * pi * .0055 ** 2 / sky, 4), .0007); say('the same for the open patch of 1,200 square thousandths', round(1e4 * 10 * 41.6e6 * 1200e-6 / sky, 2), .01)
print('3. Its color')
L = [[float(r[k]) if r[k] else None for k in ('mjd', 'g', 'bp', 'rp')] for r in read(PAGE, 'gaia')]; before = [[r[i] for r in L if r[0] < 58027 and r[i] is not None] for i in (1, 2, 3)]
normal = [median(v) for v in before]; one = [1.4826 * median([abs(x - m) for x in v]) for v, m in zip(before, normal)]
def share(a, b):                                                       # extra light in G, BP, RP between two days, and its error
    v = [[r[i] for r in L if a <= r[0] < b and r[i] is not None] for i in (1, 2, 3)]; x = [10 ** (-.4 * (median(g) - m)) - 1 for g, m in zip(v, normal)]
    return x, [.921 * s * 1.2533 * sqrt(1 / len(g) + 1 / 36) for g, s in zip(v, one)]


w, ew = share(58090, 58160); say('December 2017 and January 2018, percent: G, blue, red', tuple(round(100 * v, 1) for v in w), (8.6, 6.7, 9.2)); s_, es = share(58200, 58300)
last, _ = share(58640, 58900); say('June 2019 to January 2020, G', round(100 * last[0], 1), .8)
K = {(r['filter'], r['when']): (10 ** (-.4 * float(r['magnitude_change'])) - 1, .921 * float(r['error'])) for r in read(HERE, 'skymapper')}
k = [K[f, '2018.4'] for f in 'griz']; z = sum(1 / e ** 2 for _, e in k); say('early June 2018, percent: SkyMapper, four colors together, its error, Gaia', (round(100 * sum(x / e ** 2 for x, e in k) / z, 1), round(100 / sqrt(z), 1), round(100 * share(58270, 58280)[0][0], 1)), (3.4, .7, 4.1))
k = [(float(r['magnitude_change']), float(r['error'])) for r in read(HERE, 'skymapper') if r['when'] == '2021.2']; z = sum(1 / e ** 2 for _, e in k); say('one night in 2021, magnitudes, its error', (round(sum(x / e ** 2 for x, e in k) / z, 3), round(1 / sqrt(z), 3)), (-.045, .016))
season = [[(622, w[0], ew[0] + .002), (511, w[1], ew[1]), (777, w[2], ew[2])], [(622, s_[0], es[0] + .002), (511, s_[1], es[1]), (777, s_[2], es[2])] + [(n, *K[k, '2018.4']) for n, k in ((510, 'g'), (617, 'r'), (779, 'i'), (916, 'z'))]]
def glow(nm, t): return 1 / (nm ** 5 * (exp(1.4388e7 / nm / t) - 1))


def misfit(t):                                                         # extra light as a glowing body of t degrees against a star of 4,600; amount free in both seasons
    c = 0
    for v in season: m = [glow(n, t) / glow(n, 4600.) for n, _, _ in v]; k = sum(x * a / e ** 2 for a, (_, x, e) in zip(m, v)) / sum(a * a / e ** 2 for a, (_, _, e) in zip(m, v)); c += sum(((x - k * a) / e) ** 2 for a, (_, x, e) in zip(m, v))
    return c


t = {k: misfit(k) for k in range(3000, 8001, 5)}; low = min(t.values()); fits = [k for k, v in t.items() if v < low + 3.84]; say('as a glowing body, degrees, rounded to 50: best, 95 in 100', tuple(50 * round(v / 50) for v in (min(t, key=t.get), fits[0], fits[-1])), (4350, 3900, 4850)); say('6,000 degrees misses by, errors', round(sqrt(t[6000] - low)), 5)
say('the star itself, wider by, percent', round(100 * (sqrt(1 + w[0]) - 1)), 4)
print('4. The dust')
N = read(PAGE, 'neowise')
for k, text in (('w1', 94), ('w2', 220)): n0 = median([float(r[k]) for r in N if float(r['year']) < 2017.7]); say(f'January 2020, extra light in {k.upper()}, percent', round(100 * (10 ** (.4 * (n0 - next(float(r[k]) for r in N if r['year'].startswith('2020.07')))) - 1)), text)
R = read(HERE, 'spherex_2025_2026'); v = {i: float(r['star_against_2010']) for i, r in enumerate(R) if r['star_against_2010']}; Q = read(HERE, 'spherex_stars')
def level(a, b):
    x = [v[i] for i in v if a <= float(R[i]['wavelength_micron']) < b]; m = median(x); s = 1.4826 * median([abs(q - m) for q in x]); x = [q for q in x if abs(q - m) < 4 * s]; return sum(x) / len(x)


def spread(x, p): x = sorted(x); i = p * (len(x) - 1); k = int(i); return x[k] + (i - k) * (x[min(k + 1, len(x) - 1)] - x[k])


for a, b, text in ((3.1, 3.82, (.6, 5.3)), (4.42, 5.02, (-2.5, 4.9)), (3.1, 5.02, (-.1, 5.1))):
    c = [float(r[f'{a}_to_{b}_microns']) for r in Q if r['star'].startswith('comparison')]; say(f'SPHEREx, {a} to {b} microns, extra light and error, percent', (round(100 * (level(a, b) - median(c)), 1), round(50 * (spread(c, .84) - spread(c, .16)), 1)), text)
say('comparison stars, pictures with a value from 3.1 microns on', (len(c), sum(float(R[i]['wavelength_micron']) >= 3.1 for i in v)), (24, 128)); low = 100 * (level(4.42, 5.02) - spread([float(r['4.42_to_5.02_microns']) for r in Q if r['star'].startswith('comparison')], .05)); say('at 4.4 to 5 microns less than, percent, if the star came out as low as the lowest 5 in 100 comparison stars; as a share of January 2020', (round(low, 1), round(low / 220, 2)), (9.3, .04))
y = [2000 + (float(r['mjd']) - 51544.5) / 365.25 for r in R]; say('SPHEREx from, to', (round(min(y), 1), round(max(y), 1)), (2025.5, 2026.6))
print('All numbers agree.' if not bad else f'{bad} numbers differ.'); raise SystemExit(bool(bad))
