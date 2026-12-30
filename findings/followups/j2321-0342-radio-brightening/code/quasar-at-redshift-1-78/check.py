"""Counts the numbers of the follow-up again from the tables beside this file. Plain Python, no network, a few seconds. Run: python3 check.py"""
import csv, datetime, math, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = 0

def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))

def say(text, found, written):
    global wrong
    ok = found == written
    wrong += not ok
    print('%-6s %s: %s%s' % ('ok' if ok else 'WRONG', text, found, '' if ok else ' (the text says %s)' % (written,)))

c = 299792.458  # km/s

# 1. the redshift from the three lines
L = table('lines.csv')
say('redshift of the three lines', ['%.3f' % (float(r['found_at_A']) / float(r['rest_wavelength_A']) - 1) for r in L], ['1.786', '1.781', '1.784'])
say('strength over its error', ['%.0f' % (float(r['strength']) / float(r['error_strength'])) for r in L], ['25', '7', '22'])

# 2. the same lines in the spectrum, with one bell curve on a straight ground. Place and width are tried out one by one
S = [(float(r['wavelength_A']), float(r['flux']), float(r['error'])) for r in table('spectrum.csv')]

def solve(rows, m, s):
    """best ground, tilt and height for a bell curve at m with width s, and how badly it fits"""
    A = [[0.0] * 4 for _ in range(3)]
    for x, y, e in rows:
        b = (1.0, (x - m) / 100, math.exp(-.5 * ((x - m) / s) ** 2), y)
        for i in range(3):
            for j in range(4):
                A[i][j] += b[i] * b[j] / e ** 2
    M = [r[:] for r in A]
    for i in range(3):
        for k in range(i + 1, 3):
            q = M[k][i] / M[i][i]
            M[k] = [u - q * v for u, v in zip(M[k], M[i])]
    p = [0.0] * 3
    for i in (2, 1, 0):
        p[i] = (M[i][3] - sum(M[i][j] * p[j] for j in range(i + 1, 3))) / M[i][i]
    return -sum(p[i] * A[i][3] for i in range(3)), p

moved, width = [], {}
for r in L:
    found, rest = float(r['found_at_A']), float(r['rest_wavelength_A'])
    for half in (150, 200):
        rows = [q for q in S if abs(q[0] - rest * 2.7836) < half]
        m, s = rest * 2.7836, 40.0
        for step in (16, 4, 1, .5):
            while True:
                best = min((solve(rows, m + i * step, s + j * step)[0], m + i * step, s + j * step) for i in (-1, 0, 1) for j in (-1, 0, 1) if s + j * step > 5)
                if best[1:] == (m, s):
                    break
                m, s = best[1:]
        moved.append(abs(m - found))
        width.setdefault(r['line'], []).append(2.3548 * s / m * c)
say('one bell curve instead of two: places move by at most (angstroms)', math.ceil(max(moved)), 5)
say('and the width of C IV, rounded to 1,000 km/s', sorted({round(v, -3) for v in width['C IV']}), [7000.0])

# 3. the gas in front: the two deepest dips near 7,093 angstroms are the pair of magnesium lines
dip = []
for lo, hi, rest in ((7078, 7090, 2796.354), (7096, 7108, 2803.531)):
    ground = statistics.median(y for x, y, e in S if 7040 < x < 7070 or 7115 < x < 7145)
    q = [(x, max(0, ground - y)) for x, y, e in S if lo < x < hi]
    dip.append(sum(x * d for x, d in q) / sum(d for _, d in q))
say('dips at (angstroms)', ['%.0f' % x for x in dip], ['7084', '7102'])
say('redshift of the gas in front', ['%.3f' % (dip[0] / 2796.354 - 1), '%.3f' % (dip[1] / 2803.531 - 1)], ['1.533', '1.533'])

# 4. distance and time (Planck 2018: 67.66 km/s/Mpc, matter 0.3097, flat)
z, H0, Om, Or = 1.784, 67.66, .30966, 9.1e-5
E = lambda x: math.sqrt(Om * (1 + x) ** 3 + Or * (1 + x) ** 4 + 1 - Om - Or)
n = 20000
mid = [(i + .5) * z / n for i in range(n)]
say('light on its way, billion years', '%.1f' % (977.792 / H0 * sum(1 / ((1 + x) * E(x)) for x in mid) * z / n), '10.1')
far = c / H0 * sum(1 / E(x) for x in mid) * z / n * (1 + z)  # luminosity distance, Mpc
rise = 2011.3 - 1997.0, 2011.3 - 1993.7
say('years from NVSS to FIRST, for us', ['%.0f' % y for y in rise], ['14', '18'])
say('and for the quasar', ['%.0f' % (y / (1 + z)) for y in rise], ['5', '6'])

# 5. brightness at 3 GHz
V = table('vlass.csv')
say('days', [r['day'] for r in V], ['2017-09-24', '2020-08-15', '2023-01-22', '2025-10-06'])
R = table('neighbors.csv')
me = [r for r in R if r['kind'] == 'J2321-0342'][0]
def scaled(kind, groups):
    out = []
    for r in V:
        k = '%s_%s' % (kind, r['pass'])
        q = [float(x[k]) / float(x[kind + '_1.1']) for x in R if x['kind'] in groups]
        m = statistics.median(q)
        s = 1.4826 * statistics.median(abs(x / m - 1) for x in q)
        v = float(me[k])
        out.append((v / m, math.hypot(max(s, .05) * v, float(r['noise_mJy'])) / m))
    return out, len(q)
back = lambda x: '%.1f' % ((x[3][0] - x[2][0]) / math.hypot(x[2][1], x[3][1]))
five, count = scaled('whole', ('over 5 mJy',))
say('neighbors over 5 mJy, brightness in the four passes', [count] + ['%.1f' % v for v, _ in five], [5, '28.5', '23.6', '14.4', '26.1'])
say('their errors', ['%.1f' % e for _, e in five], ['1.4', '2.1', '0.7', '1.3'])
say('the return over its error, whole light and peak', [back(five), back(scaled('peak', ('over 5 mJy',))[0])], ['7.7', '4.5'])
ten, count = scaled('whole', ('over 5 mJy', 'fainter'))
say('the same with ten neighbors', [count, back(ten), back(scaled('peak', ('over 5 mJy', 'fainter'))[0])], [10, '3.7', '7.1'])

# 6. size and brightness temperature. Radius = light travel time in the quasar's own time
day = [datetime.date(*map(int, r['day'].split('-'))) for r in V]
years = (day[3] - day[2]).days / 365.25
say('years from pass 3 to pass 4, for us and for the quasar', ['%.1f' % years, '%.2f' % (years / (1 + z))], ['2.7', '0.97'])
change, error = five[3][0] - five[2][0], math.hypot(five[2][1], five[3][1])
def kelvin(mJy):
    return mJy * 1e-29 * (far * 3.0856776e22) ** 2 / (2 * math.pi * 1.380649e-23 * 3e9 ** 2 * (years * 3.15576e7) ** 2 * (1 + z))
T, low = kelvin(change), kelvin(change - 2 * error)
say('brightness temperature, 10^12 kelvin', '%.1f' % (T / 1e12), '1.3')
angle = lambda T, own: '%.0f' % math.degrees(math.asin(min(1, (own / T) ** (1 / 3))))
say('largest angle to us if the jet has 10^11 kelvin of its own; with a change smaller by 2 errors', [angle(T, 1e11), angle(low, 1e11)], ['25', '28'])
say('the same for 2 x 10^11 and 10^12 kelvin', [angle(T, 2e11), angle(T, 1e12)], ['32', '65'])

# 7. the slope that the page's values give
say('slope from 0.89 to 3 GHz, page values of different dates', '%.1f' % (math.log(28.6 / 10.6) / math.log(3 / .8875)), '0.8')
print('everything agrees' if not wrong else '%d numbers do not agree' % wrong)
raise SystemExit(bool(wrong))
