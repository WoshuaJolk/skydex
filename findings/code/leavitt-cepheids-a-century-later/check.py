"""Counts the numbers of the entry again. Plain Python 3, no packages, no network:   python3 check.py

old_stars.csv        2,462 old Cepheids, with today's name and both swings
history.csv          the swing of nine stars by telescope and year (the seven of the entry and two for comparison)
marked.csv           the 67 stars that the rule marked as changing since 2001
steady-in-atlas.csv  46 steady Cepheids in the same pictures of ATLAS
yearly-waverers.csv  the swing by year of eight more stars: four change fivefold and return, four don't quite
The last lines compare the results with the numbers printed in the entry."""
import csv, math, os
from collections import Counter
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
TEST = []


def say(text, value, printed, off=0):
    ok = abs(value - printed) <= off
    TEST.append(ok)
    print(f"  {text}: {value:.4g} (entry {printed:g}){'' if ok else '   <-- DIFFERS'}")


def line(x, y):
    "robust straight line: far points count less. Returns middle at 0, slope"
    w = [1.] * len(x)
    for _ in range(30):
        W = [v * v for v in w]
        n = sum(W)
        mx, my = sum(a * b for a, b in zip(W, x)) / n, sum(a * b for a, b in zip(W, y)) / n
        b = sum(v * (p - mx) * (q - my) for v, p, q in zip(W, x, y)) / sum(v * (p - mx) ** 2 for v, p in zip(W, x))
        a = my - b * mx
        r = [q - a - b * p for p, q in zip(x, y)]
        m = median(r)
        s = 1.4826 * median(abs(v - m) for v in r)
        w = [max(1, abs(v) / (1.5 * s)) ** -.5 for v in r]
    return a + m, b


# 1. What became of the old stars
S = table('old_stars.csv')
word = Counter('explained afterwards' if r['found_afterwards'] else r['word'] for r in S)
print('What became of the old stars')
say('old stars', len(S), 2462)
say('beat today as listed', word['same'], 2359)
say('the same star, but place, name or period was wrong', sum(n for w, n in word.items() if w not in ('same', 'open', 'explained afterwards')), 74)
say('explained afterwards', word['explained afterwards'], 14)
say('still open', word['open'], 15)

# 2. Old swing against today's. Old light: P photographic, B blue, V yellow. Today: OGLE's infrared
use = [r for r in S if r['swing_compared'] == 'yes']
say('stars with an old swing of 0.5 or more to compare', len(use), 2209)
smaller, lines = {}, {}
for light in 'PBV':
    R = [r for r in use if r['old_light'] == light]
    x = [math.log10(float(r['ogle_period_days'])) for r in R]
    y = [math.log10(float(r['ogle_red_swing_mag']) / float(r['old_swing_mag'])) for r in R]
    a, b = lines[light] = line(x, y)
    smaller.update({r['old_name']: 10 ** (a + b * p - q) for r, p, q in zip(R, x, y)})
for r in S:                                                 # four stars that the study left out by a hair: three with exactly 0.5 (rounding in the computer), one 0.251 arcminutes away
    if not r['swing_compared'] and r['word'] == 'same' and '-CEP-' in r['ogle_star'] and r['ogle_tone'] in ('F', '1O') and r['ogle_red_swing_mag'] and float(r['old_swing_mag'] or 0) >= .5 and float(r['why'].split()[0]) <= .25:
        a, b = lines[r['old_light']]
        print(f"    {r['old_name']}, left out by a hair: {10 ** (a + b * math.log10(float(r['ogle_period_days']))) * float(r['old_swing_mag']) / float(r['ogle_red_swing_mag']):.1f} times weaker than usual")
top = sorted(smaller, key=smaller.get)[::-1]
say('stars that lost four fifths or more', sum(v >= 5 for v in smaller.values()), 0)
say('stars that seem three times weaker', sum(v >= 3 for v in smaller.values()), 2)
name = {r['old_name']: r['harvard_number'] for r in S}
print('   ', [(name[k], round(smaller[k], 1)) for k in top[:4]])
over = [r for r in use if r['old_light'] == 'P' and r['ogle_tone'] == '1O']
a, b = line([math.log10(float(r['ogle_period_days'])) for r in over], [math.log10(float(r['ogle_red_swing_mag']) / float(r['old_swing_mag'])) for r in over])
own = {r['harvard_number']: 10 ** (a + b * math.log10(float(r['ogle_period_days']))) * float(r['old_swing_mag']) / float(r['ogle_red_swing_mag']) for r in over}
say('HV 1557 against overtone stars only, times weaker', own['HV 1557'], 2.2, .06)
say('HV 11491 against overtone stars only, times weaker', own['HV 11491'], 2.6, .06)
found = 41 / 42                                              # share of planted losses of this size that the exam found
say('fewer than one in so many lost four fifths', 2209 * found / -math.log(.05), 720, 5)
say('expected at the rate of one in 35 (galaxy M33)', 2209 / 35, 63, .5)
beats = sorted(float(r['ogle_period_days']) for r in use)
say('days of one beat, star in the middle', median(beats), 3.5, .06)
say("stars that take more than 30 days (V19 in M33: 54.7)", sum(p > 30 for p in beats), 18)
say('one in so many, if 13 open stars had stopped', len(S) / 13, 190, 1)

# 3. Single stars since 1992
H = table('history.csv')
get = lambda star, tel: {float(r['year']): (float(r['swing']), float(r['error'])) for r in H if r['star'] == 'OGLE-' + star and r['telescope'] == tel}
print('Single stars')
o, g, at = get('LMC-CEP-1451', 'OGLE'), get('LMC-CEP-1451', 'Gaia'), get('LMC-CEP-1451', 'ATLAS')
say('LMC-CEP-1451, 2001', o[2001.5][0], .028, .0006)
say('LMC-CEP-1451, 2015, OGLE', o[2015.5][0], .091, .0006)
say('LMC-CEP-1451, 2015, Gaia', g[2015.7][0], .089, .0006)
say('LMC-CEP-1451, 2019, Gaia', g[2019.1][0], .140, .0006)
say('LMC-CEP-1451, 2019 over 2001', g[2019.1][0] / o[2001.5][0], 5, .1)
say('LMC-CEP-1451, 2023, ATLAS', at[2023.5][0], .200, .0006)
say('LMC-CEP-1451, 2026, ATLAS', at[2026.5][0], .157, .0006)
mid = lambda ys: (sum(at[y][0] / at[y][1] ** 2 for y in ys) / sum(at[y][1] ** -2 for y in ys), sum(at[y][1] ** -2 for y in ys) ** -.5)
(a, ea), (b, eb) = mid((2022.5, 2023.5)), mid((2025.5, 2026.5))
print(f"   its fall from 2022/23 to 2025/26: {a - b:.3f} +- {math.hypot(ea, eb):.3f}")
say('   that is how many errors (entry: more than six)', (a - b) / math.hypot(ea, eb), 6.8, .05)
say('steady stars in the same pictures', len(table('steady-in-atlas.csv')), 46)
say('   of them with a change of 3 errors or more', sum(abs(float(r['change_over_error'])) >= 3 for r in table('steady-in-atlas.csv')), 0)
o, g, m = get('LMC-CEP-2716', 'OGLE'), get('LMC-CEP-2716', 'Gaia'), get('LMC-CEP-2716', 'MACHO')
say('LMC-CEP-2716, strongest (2007)', o[2007.5][0], .090, .0006)
say('LMC-CEP-2716, 2019', g[2019.2][0], .015, .0006)
say('LMC-CEP-2716, 1993, MACHO', m[1993.5][0], .010, .0006)
say('   value and twice the error (entry: at most about 0.02)', m[1993.5][0] + 2 * m[1993.5][1], .015, .0006)
say('LMC-CEP-2716, 2026, ATLAS', get('LMC-CEP-2716', 'ATLAS')[2026.5][0], .051, .0006)
say("   its swing of 2019, if a neighbor with 0.4 times its light lay fully in Gaia's measurement", g[2019.2][0] * 1.4, .021, .0006)
o, g = get('SMC-CEP-3043', 'OGLE'), get('SMC-CEP-3043', 'Gaia')
say('SMC-CEP-3043, 1997, MACHO', get('SMC-CEP-3043', 'MACHO')[1997.5][0], .057, .0006)
say('SMC-CEP-3043, 2019', g[2019.0][0], .007, .0006)
o, g = get('SMC-CEP-2046', 'OGLE'), get('SMC-CEP-2046', 'Gaia')
say('SMC-CEP-2046, 2006', o[2006.5][0], .02, .001)
say('SMC-CEP-2046, 2019', g[2019.1][0], .29, .005)
o, g = get('LMC-CEP-3066', 'OGLE'), get('LMC-CEP-3066', 'Gaia')
old = [v for tel in ('MACHO', 'OGLE catalogue of 1999') for v in get('LMC-CEP-3066', tel).values()]
say('LMC-CEP-3066, 1992 to 2000', sum(v / e ** 2 for v, e in old) / sum(e ** -2 for _, e in old), .147, .001)
say('LMC-CEP-3066, 2019', g[2019.1][0], .087, .0006)
o, g = get('LMC-CEP-0388', 'OGLE'), get('LMC-CEP-0388', 'Gaia')
say('LMC-CEP-0388, 2006', o[2006.5][0], .116, .0006)
say('LMC-CEP-0388, 2019', g[2019.2][0], .066, .0006)


def pace(star, beat, start, end):
    "change of the swing with each beat, in thousandths of itself: straight line through the logarithm"
    v = [(y, math.log(s)) for tel in ('OGLE', 'Gaia') for y, (s, _) in get(star, tel).items() if start <= y <= end]
    my, ms = sum(y for y, _ in v) / len(v), sum(s for _, s in v) / len(v)
    return 1000 * sum((y - my) * (s - ms) for y, s in v) / sum((y - my) ** 2 for y, _ in v) * beat / 365.25


P = {star: abs(pace(star, *rest)) for star, *rest in (('LMC-CEP-1451', 4.732, 2004, 2020), ('LMC-CEP-2716', 2.054, 2007, 2015), ('SMC-CEP-3043', 2.438, 1999, 2015), ('SMC-CEP-2046', .7347, 2006, 2016))}
print('   pace, thousandths with each beat:', {star: round(v, 2) for star, v in P.items()})
say('slowest of the four', min(P.values()), .5, .05)
say('fastest of the four', max(P.values()), 1.3, .05)

# 4. The rule since 2001
M = table('marked.csv')
say('stars marked by the rule', len(M), 67)
print('   words after the look:', dict(Counter(r['look'] for r in M)))
W = {}
for r in table('yearly-waverers.csv'):
    W.setdefault((r['star'], r['changes_fivefold_and_returns']), []).append((float(r['swing']), float(r['error'])))
print('Eight more stars: strongest year over weakest year')
for (star, words), v in W.items():
    (a, ea), (b, eb) = max(v), min(v)
    print(f'    {star}: {a / b:.1f} times; {(a - 2 * ea) / b:.1f} with two errors off the strongest, {(a - 2 * ea) / (b + 2 * eb):.1f} with two errors against it on both sides ({words})')
four = [(max(v), min(v)) for (_, words), v in W.items() if words == 'yes']
say('of them fivefold, and back again', len(four), 4)
say('   smallest factor', min(a[0] / b[0] for a, b in four), 5.9, .06)
say('   largest factor', max(a[0] / b[0] for a, b in four), 13, .5)
say('   still five or more with two errors off the strongest', sum((a[0] - 2 * a[1]) / b[0] >= 5 for a, b in four), 4)
print('All numbers agree with the entry' if all(TEST) else 'SOMETHING DIFFERS', f'({sum(TEST)} of {len(TEST)})')
