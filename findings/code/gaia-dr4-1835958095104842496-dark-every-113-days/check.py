#!/usr/bin/env python3
# Repeats the main numbers of the page from the files beside it. Plain Python 3, no internet, about a second.
#   python3 check.py            the real data
#   python3 check.py --damage   spoils the data on purpose: lines must turn to FAIL
import csv, math, os, random, statistics as st, sys
here = os.path.dirname(os.path.abspath(__file__)); bad, rng, fails = '--damage' in sys.argv, random.Random(1), 0
def table(name):
    with open(os.path.join(here, name)) as f: return list(csv.DictReader(f))
def line(text, value, low, high, unit=''):
    global fails
    ok = low <= value <= high; fails += not ok; print('%-4s %-78s %8.3f %s' % ('OK' if ok else 'FAIL', text, value, unit))
def shuffled(rows, *cols):
    if bad:
        for c in cols: v = [r[c] for r in rows]; rng.shuffle(v); [r.update({c: x}) for r, x in zip(rows, v)]
    return rows
N = [(float(r['mjd']), r['band'], float(r['light_left_percent']), float(r['error'])) for r in shuffled(table('nights.csv'), 'light_left_percent')]
fade = lambda left: -2.5 * math.log10(max(left, .1) / 100)
START, P, MIDDLE = 60664.9, 113.5, 60893.5            # after the last normal night, days between spells, middle of the third spell

print('1. Before December 2024')
old = [n for n in N if n[0] < START]; line('ZTF nights', len({int(n[0]) for n in old}), 640, 640); line('   faintest night, magnitudes below normal', max(fade(n[2]) for n in old), 0, .12, 'mag')
G = [float(r['G']) for r in table('gaia.csv')]
if bad: G = [g + rng.uniform(-.2, .2) for g in G]
line('Gaia readings, November 2014 to January 2020', len(G), 159, 159); line('   scatter', st.pstdev(G), 0, .0075, 'mag')

print('2. The dark spells: light left')
def left(day, band):
    v = [n for n in N if int(n[0]) == day and n[1] == band]; return v[0][2:] if v else (999, 999)
for text, day, band, low, high in (('20 December 2024, r', 60664, 'r', 95, 105), ('22 December 2024, r', 60666, 'r', 35, 39), ('22 December 2024, g', 60666, 'g', 37, 42), ('24 December 2024, r', 60668, 'r', 27, 33),
        ('10 April 2025, r', 60775, 'r', 10, 13), ('16 April 2025, g', 60781, 'g', -5, 10), ('21 April 2025, g', 60786, 'g', 55, 65), ('31 July 2025, r', 60887, 'r', 62, 69), ('2 August 2025, r', 60889, 'r', 10, 13), ('7 August 2025, r', 60894, 'r', 3, 5.5), ('11 August 2025, r', 60898, 'r', 15, 19), ('24 August 2025, r', 60911, 'r', 57, 62),
        ('26 November 2025, r', 61005, 'r', 5, 9), ('28 November 2025, r', 61007, 'r', 4, 8), ('30 November 2025, r', 61009, 'r', 6, 10), ('2 December 2025, r', 61011, 'r', 23, 29), ('14 February 2026, r', 61085, 'r', 76, 86)):
    v = left(day, band); line('%s (error %.1f)' % (text, v[1]), v[0], low, high, '%')

print('3. The clock')
def curve(band, a, z): return sorted((n[0], fade(n[2])) for n in N if n[1] == band and a <= n[0] < z)
def at(c, t):
    for (a, x), (b, y) in zip(c, c[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / (b - a)
    return 9
def shift(a, z, sign):                                  # days that lay these nights best on the third spell
    best = (1e9, 0); third = {b: curve(b, 60878, 60935) for b in 'gr'}; pts = [(b, t, f) for b in 'gr' for t, f in curve(b, a, z)]
    for k in range(1000, 1281):
        s = k / 10; best = min(best, (sum((at(third[b], t + sign * s) - f) ** 2 for b, t, f in pts), s))
    return best[1]
line('second to third spell, by the way in', shift(60770, 60776, 1), 113.2, 114.6, 'days'); line('third to fourth spell, by the way out', shift(61004, 61013, -1), 111, 114.2, 'days')
seen = [max(fade(n[2]) for n in w) for k in range(-24, -2) for w in [[n for n in old if n[1] in 'gr' and abs(n[0] - MIDDLE - k * P) <= 4]] if w]
line('earlier dates on the same clock with ZTF nights within 4 days', len(seen), 15, 15); line('   faintest night on them, magnitudes below normal', max(seen), -.1, .12, 'mag')

def lay(a, z, lo, hi):                                  # days that lay a whole spell best on the third one
    third = {b: curve(b, 60865, 60992) for b in 'gr'}; pts = [(b, t, min(f, 3)) for b in 'gr' for t, f in curve(b, a, z)]; best = (1e9, 0)
    for k in range(lo * 4, hi * 4):
        s = k / 4; best = min(best, (sum(min((min(at(third[b], t + s), 3) - f) ** 2, 1) for b, t, f in pts), s))
    return best[1]
s = [-lay(60640, 60670, 205, 235), -lay(60745, 60812, 100, 130), 0, -lay(61000, 61090, -130, -100)]; m = sum(s) / 4
step = sum((i - 1.5) * x for i, x in enumerate(s)) / 5; late = max(abs(x - m - step * (i - 1.5)) for i, x in enumerate(s))
line('even step through all four spells', step, 110, 114, 'days'); line('   largest distance of a spell from it', late, 2, 5, 'days')
for name, p, want in (('a half', 113.5 / 2, 1), ('a third', 113.5 / 3, 1), ('two thirds', 113.5 * 2 / 3, 1)):
    d = [MIDDLE + i * p for i in range(-4, 4)]; w = [min(fade(n[2]) for n in N if n[1] in 'gr' and abs(n[0] - x) <= 3) for x in d if x > 60770 and any(n[1] in 'gr' and abs(n[0] - x) <= 3 for n in N)]
    line('a step of %s: smallest fade on a date it needs' % name, min(w), -.1, .4, 'mag')

print('4. Each spell clears more slowly: red light back about 15 days after the middle')
def back(middle):
    v = sorted((abs(n[0] - middle - 15), n[2]) for n in N if n[1] == 'r' and abs(n[0] - middle - 15) < 4); return v[0][1] if v else 0
b2, b3, b4 = back(MIDDLE - P), back(MIDDLE), back(MIDDLE + P)
line('second spell', b2, 77, 84, '%'); line('third spell', b3, 56, 64, '%'); line('fourth spell', b4, 46, 53, '%'); line('   in falling order (1 = yes)', b2 > b3 > b4, 1, 1)

print('5. Colour'); far = []
for t, b, l, e in N:
    if b == 'r' and t > START and 15 < l < 75 and e < 2: far += [fade(m[2]) / fade(l) for m in N if m[1] == 'g' and abs(m[0] - t) < .3 and m[3] < 3]
line('fade in g / fade in r, middle of %d nights' % len(far), st.median(far) if far else 0, 1, 1.22)

print('6. Is it this star, and not the images?')
A = table('alert_places.csv')
if bad: [r.update(north_arcsec=str(float(r['north_arcsec']) + 1.5)) for r in A]
line('%d alerts: middle distance from the Gaia place' % len(A), math.hypot(st.median(float(r['east_arcsec']) for r in A), st.median(float(r['north_arcsec']) for r in A)), 0, .2, 'arcsec')
K = [float(r['change_in_dark_spells']) for r in table('neighbours.csv')]
if bad: K = [k + .3 for k in K]
line('%d light curves of neighbours: largest change in the dark spells' % len(K), max(map(abs, K)), 0, .05, 'mag')

print('7. Distance and size'); S = table('star.csv')[0]; p, e = float(S['parallax_mas']), float(S['parallax_error'])
if bad: p *= 3
line('distance', 1 / p, 1.95, 2.1, 'kpc'); line('   nearest and', 1 / (p + e), 1.8, 1.9, 'kpc'); line('   farthest within the error', 1 / (p - e), 2.2, 2.35, 'kpc'); line('absolute magnitude in G, before dust', float(S['G']) + 5 * math.log10(p / 100), 5.6, 6)
au = (P / 365.25) ** (2 / 3); v = 2 * math.pi * au * 1.496e8 / (P * 86400); line('orbit for one solar mass', au, .45, .47, 'au'); line('   speed', v, 43, 45, 'km/s'); line('   length of a cloud that takes nine days to pass', 9 * 86400 * v / 1.496e8, .2, .25, 'au')
print('8. Did ZTF look after February 2026?'); T = [float(r['mjd']) for r in table('pictures.csv')]; O = [float(r['last_mjd']) for r in table('other_fields.csv')]
if bad: T = [t + rng.uniform(0, 200) for t in T]; O = [o - 200 for o in O]
line('pictures of this place after 14 February 2026', sum(t > 61086 for t in T), 0, 0); line('last picture of this place (14 February 2026)', max(T), 61085, 61086, 'MJD'); line('last picture of the other fields (29 October 2026)', max(O), 61342, 61343, 'MJD')
print('9. The chart holds every night'); Q = table('chart.csv')
if bad: Q = Q[:-60]
line('points in the chart', len(Q), len([n for n in N if n[0] > 60300 and n[1] in 'gr']), len([n for n in N if n[0] > 60300 and n[1] in 'gr']))
print(); print('All checks passed' if not fails else '%d lines FAIL' % fails); sys.exit(1 if fails else 0)
