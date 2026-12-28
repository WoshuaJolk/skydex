# Counts the numbers of the entry again from the tables beside it. Plain Python 3, no other package.
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))


def middle(x):
    x = sorted(x)
    n = len(x)
    return (x[(n - 1) // 2] + x[n // 2]) / 2


def quarter(x, p):
    x = sorted(x)
    k = p * (len(x) - 1)
    i = int(k)
    return x[i] + (k - i) * (x[min(i + 1, len(x) - 1)] - x[i])


# 1. How many speeds and stars are touched
stars = read('stars.csv')
false = read('false-speeds.csv')
unit = lambda u: [s for s in stars if s['unit_of_the_list'] == u]
print('Stars in the table: %d in thousandths, %d in arcseconds, %d unknown' % tuple(len(unit(u)) for u in ('thousandths', 'arcseconds', 'unknown')))
print('Speeds of the newest version of the stars in thousandths:', len(false), '(this table is rounded to 0.1 m/s, so a few counts are lower than in the entry)')
for limit in (10, 50, 100):
    raw = [r for r in false if abs(float(r['false_speed_m_s'])) > limit]
    off = [r for r in false if abs(float(r['after_taking_off_the_middle_m_s'])) > limit]
    print('  off by more than %3d m/s: %4d speeds, %3d stars | after taking off the middle of each camera %4d speeds' % (limit, len(raw), len({r['star'] for r in raw}), len(off)))
print('  largest:', ', '.join('%s %s' % (s['star'], s['largest_false_speed_m_s']) for s in sorted(unit('thousandths'), key=lambda s: -float(s['largest_false_speed_m_s'] or 0))[:5]))

# 2. The marks, from the table of series (one star with one camera). The older camera CORALIE98 isn't counted.
R = [r for r in read('series.csv') if r['camera'] != 'CORALIE98']
f = lambda r, k: float(r[k]) if r[k] else float('nan')
th = [r for r in R if r['unit'] == 'thousandths']
one = [r for r in th if f(r, 'predicted') >= 10]
sec = [r for r in R if r['unit'] == 'arcseconds']
zero = [r for r in R if r['unit'] == 'zero']
big = [r for r in th if f(r, 'predicted') >= 30]
F = [f(r, 'F_new') for r in one]
share = lambda name, L, ok, need: print('  %-58s %3d of %3d, needed %d of 100: %s' % (name, sum(map(ok, L)), len(L), need, 'passed' if 100 * sum(map(ok, L)) >= need * len(L) else 'MISSED'))
print('\nSeries counted: %d in thousandths (%d with a false part of 10 m/s or more), %d in arcseconds, %d listed as zero' % (len(th), len(one), len(sec), len(zero)))
print('  motion used in the newest version: %.0f to %.0f times too large' % (min(F), max(F)))
print('  largest spread against the own calculation, m/s: thousandths older %.2f; arcseconds newest %.2f, older %.2f; zero, newest against older %.2f' % (max(f(r, 'old_off') for r in one), max(f(r, 'new_off') for r in sec), max(f(r, 'old_off') for r in sec), max(f(r, 'versions') for r in zero)))
share('1 thousandths: 950 to 1,050 times, rest below 2 m/s', one, lambda r: 950 <= f(r, 'F_new') <= 1050 and f(r, 'left_new') < 2, 90)
share('2 arcseconds: newest version right to 2 m/s', sec, lambda r: f(r, 'new_off') <= 2, 95)
share('3 older version right to 2 m/s', one, lambda r: f(r, 'old_off') <= 2, 95)
share('4a speeds follow the wrong correction, slope 0.8 to 1.2', big, lambda r: 0.8 <= f(r, 'slope') <= 1.2, 80)
share('4b taking it out at least halves the difference', big, lambda r: f(r, 'dv_after') <= 0.5 * f(r, 'dv'), 80)
share('5 listed as zero: versions agree to 2 m/s', zero, lambda r: f(r, 'versions') <= 2, 90)
s = [f(r, 'slope') for r in big]
print('  slope: middle %.2f, middle half %.2f to %.2f' % (middle(s), quarter(s, 0.25), quarter(s, 0.75)))
print('  difference of the versions, middle values: %.0f before, %.0f after; smaller in %d of %d' % (middle([f(r, 'dv') for r in big]), middle([f(r, 'dv_after') for r in big]), sum(f(r, 'dv_after') < f(r, 'dv') for r in big), len(big)))

# 3. The second measurement
N = read('numbered.csv')
t = [r for r in N if r['what_it_was'] == 'thousandths']
print('\nNumbered series: both columns judged rightly in %d of %d' % (sum(r['both_columns_judged_rightly'] == 'yes' for r in N), len(N)))
print('  thousandths: named as an even motion in %d of %d, size within %.1f percent of 1,000 times the real one' % (sum('moved evenly' in r['fault_named'] for r in t), len(t), max(float(r['size_differs_from_1000_times_the_real_motion_percent']) for r in t)))

# 4. Other cameras
O = read('other-cameras.csv')
for k in ('HARPS', 'ESPRESSO'):
    o = [r for r in O if r['camera'].startswith(k)]
    print('%s: %d stars, largest spread against the own calculation %.3f m/s, where the fault would give %.0f or more' % (k, len({r['star'] for r in o}), max(float(r['spread_archive_minus_right_m_s']) for r in o), min(float(r['spread_if_the_fault_were_there_m_s']) for r in o)))

# 5. A check from scratch: the eight numbered series in thousandths, with a simple orbit for the Earth (good to about 1 in 1,000)
AU, DEG = 149597870.7, math.pi / 180


def earth_velocity(d):
    """km/s, for d days since 1 January 2000, noon: path around the Sun plus the turning Earth at La Silla"""
    def place(x):
        g = (357.529 + 0.98560028 * x) * DEG
        lam = (280.459 + 0.98564736 * x + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) * DEG
        r = 1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2 * g)
        e = 23.439 * DEG
        return [-r * math.cos(lam), -r * math.sin(lam) * math.cos(e), -r * math.sin(lam) * math.sin(e)]
    a, b = place(d - 0.5), place(d + 0.5)
    v = [(q - p) * AU / 86400 for p, q in zip(a, b)]
    lst = (280.46062 + 360.98564737 * d - 70.7313) * DEG
    turn = 0.4651 * math.cos(-29.2594 * DEG)
    return [v[0] - turn * math.sin(lst), v[1] + turn * math.cos(lst), v[2]]


def toward(ra, dec, east, north):
    """direction to a place that lies east and north (arcseconds) of the star's place"""
    a, d, k = ra * DEG, dec * DEG, DEG / 3600
    n = [math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)]
    e = [-math.sin(a), math.cos(a), 0.0]
    q = [-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)]
    w = [n[i] + k * (east * e[i] + north * q[i]) for i in range(3)]
    s = math.sqrt(sum(x * x for x in w))
    return [x / s for x in w]


places = {r['number']: (float(r['ra_2000']), float(r['dec_2000'])) for r in read('numbered-places.csv')}
columns = read('numbered-corrections.csv')
motion = {s['star']: (float(s['real_motion_east_mas_a_year'] or 0) / 1000, float(s['real_motion_north_mas_a_year'] or 0) / 1000) for s in stars}
print('\nFrom scratch, faulty column minus the other one: how many times too large was the motion?')
for r in t:
    ra, dec = places[r['number']]
    e, n = motion[r['star']]
    x = []
    for c in columns:
        if c['number'] == r['number']:
            d = float(c['date']) - 51544.5
            diff = 1000 * (float(c['A']) - float(c['B'])) * (1 if r['faulty_column'] == 'A' else -1)
            x.append((earth_velocity(d), d / 365.25, diff))

    def left(times):
        res = []
        for v, y, diff in x:
            w, g = toward(ra, dec, times * e * y, times * n * y), toward(ra, dec, e * y, n * y)
            res.append(diff - 1000 * sum(v[i] * (w[i] - g[i]) for i in range(3)))
        m = sum(res) / len(res)
        return math.sqrt(sum((z - m) ** 2 for z in res) / len(res))
    lo, hi = 0.0, 3000.0
    for _ in range(60):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if left(a) < left(b) else (a, hi)
    print('  %-10s %-9s %3d exposures: %4.0f times, %.1f m/s left of %.0f' % (r['star'], r['camera'], len(x), (lo + hi) / 2, left((lo + hi) / 2), left(1.0)))
