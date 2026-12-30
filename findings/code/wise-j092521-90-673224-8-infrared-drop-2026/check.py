"""Counts the numbers of the entry again from light.csv. Plain Python, no packages, some seconds.
python3 check.py            prints every number and compares it with the page
python3 check.py --points   also writes points.csv, the table behind the picture"""
import csv
import datetime
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
from fit import course, middle, solve, test  # noqa: E402

BAD = []


def same(what, got, page, room=0.5):
    ok = abs(got - page) <= room + 1e-9
    if not ok:
        BAD.append(what)
    print('  %s %-66s %8.1f   page %s' % ('ok ' if ok else 'NO ', what, got, page))


def pc(x):
    return 100 * (math.exp(x) - 1)


def mean(q):
    return sum(q) / len(q)


def utc(mjd):
    return datetime.datetime(1858, 11, 17) + datetime.timedelta(days=mjd)


D = {}
with open(os.path.join(HERE, 'light.csv')) as f:
    for r in csv.DictReader(f):
        D.setdefault(r['object'], []).append(dict(
            day=float(r['mjd']), color=float(r['wavelength_um']), light=float(r['light_mjy']), error=float(r['error_mjy']),
            camera=int(r['camera']), visit=int(r['visit']) if r['visit'] else -1, near=float(r['neighbors_mjy']),
            column=int(r['column']), good=float(r['good_share'])))
for s in D:
    D[s].sort(key=lambda r: r['day'])
QUIET = sorted(k for k in D if k != 'star')
START, FALL, END = 61196.28, 61205, 61240                 # 5 June, a day inside the gap, after the last picture of the visit

print('1. The pictures')
long = [r for r in D['star'] if START <= r['day'] < END and r['camera'] > 3]
high, low = [r for r in long if r['day'] < FALL], [r for r in long if r['day'] > FALL]
same('pictures before the fall', len(high), 5, 0)
same('pictures at 3 to 5 micrometers after it', len(low), 49, 0)
same('  of these at 4.4 to 5.0', len([r for r in low if r['color'] >= 4.4]), 21, 0)
print('      last high picture', utc(high[-1]['day']).strftime('%d %B %H:%M:%S'), '| first low one', utc(low[0]['day']).strftime('%d %B %H:%M:%S'),
      '| last low one', utc(low[-1]['day']).strftime('%d %B %H:%M:%S UTC'))
same('days without a picture', low[0]['day'] - high[-1]['day'], 10.7, .05)
same('days it stayed low', low[-1]['day'] - low[0]['day'], 24.4, .05)
print('      columns of camera 6: before', sorted({r['column'] for r in high}), 'after', sorted({r['column'] for r in low if r['camera'] == 6}))

print('2. The simple comparison: each picture at 4.4 to 5.0 micrometers against the same star in another visit')


def level(ref, color):
    "straight line through ln(light) within 0.06 micrometers of this color, without strays"
    p = [(r['color'] - color, math.log(r['light'])) for r in ref if abs(r['color'] - color) < .06]
    if len(p) < 4:
        return None

    def line(q):
        c, _ = solve([[1.0, a] for a, _ in q], [b for _, b in q])
        return c
    c = line(p)
    left = [b - c[0] - c[1] * a for a, b in p]
    m = middle(left)
    room = max(3 * 1.4826 * middle([abs(v - m) for v in left]), .03)
    return line([q for q, v in zip(p, left) if abs(v) < room])[0]


def simple(s, lo, hi):
    ref = [r for r in D[s] if lo < r['day'] < hi and r['camera'] > 4 and 4.3 < r['color'] < 5.03]
    out = []
    for r in D[s]:
        if START <= r['day'] < END and r['camera'] == 6 and 4.35 < r['color'] < 5.03:
            v = level(ref, r['color'])
            if v is not None:
                out.append((r['day'], r['color'], math.log(r['light']) - v))
    first = mean([v for d, _, v in out if d < 61197])
    return first, [(d, c, v - first) for d, c, v in out]


PARTS = (('6 June', 61197, 61198), ('17 June', 61208, 61209), ('19 and 20 June', 61210, 61212), ('5 to 12 July', 61226, 61234))
PAGE = {'2025': (-5, -16, -17, -18, -16.8), '2026': (None, -15, -14, -16, -14.9)}
POINTS = {}
for name, lo, hi in (('2025', 60830, 60905), ('2026', 61020, 61070)):
    print('   against %s' % ('summer 2025' if name == '2025' else 'January 2026'))
    for s in ['star'] + QUIET:
        first, P = simple(s, lo, hi)
        if name == '2025':
            POINTS[s] = P
        cell = [[v for d, _, v in P if a <= d < b] for _, a, b in PARTS]
        late = [v for d, _, v in P if d > FALL]
        print('      %-8s 5 June %+5.1f |' % (s, pc(first)), ' | '.join('%s %+5.1f (%d)' % (n[0], pc(mean(q)), len(q)) if q else '%s -' % n[0]
              for n, q in zip(PARTS, cell)), '| all after the fall %+5.1f (%d)' % (pc(mean(late)), len(late)))
        if s == 'star':
            for (n, _, _), q, page in zip(PARTS, cell, PAGE[name]):
                if q:
                    same('star, %s, percent against 5 June' % n, pc(mean(q)), page, .5)
            same('star, all pictures after the fall', pc(mean(late)), PAGE[name][4], .1)

print('3. Same color before and after the fall')
PAIR = {'2.36': 0, '4.96': -11, '5.00': -16}
for s in ['star'] + QUIET:
    for x in D[s]:
        if 61197 < x['day'] < FALL and x['camera'] in (3, 6):
            for y in D[s]:
                if FALL < y['day'] < END and y['camera'] == x['camera'] and abs(y['color'] - x['color']) < .002:
                    v, n = pc(math.log(y['light'] / x['light'])), '%.2f' % x['color']
                    if s == 'star':
                        same('star at %s micrometers, 6 June and %s' % (n, utc(y['day']).strftime('%d %B')), v, PAIR[n], .6)
                    else:
                        print('      %-8s %s micrometers, 6 June and %s: %+5.1f' % (s, n, utc(y['day']).strftime('%d %B'), v))

print('4. The big fit over all visits, 3.0 to 5.02 micrometers')
Z = {s: test(D[s], 4) for s in D}
z = Z['star']
same('gain (16 needed)', z['gain'], 111)
same('change from the first to the last day', pc(z['change']), -13.6, .1)
same('deepest point', pc(-z['size']), -15.2, .1)
q = [pc(Z[s]['change']) for s in QUIET]
same('quiet stars, lowest', min(q), -4)
same('quiet stars, highest', max(q), 2)
same('quiet stars, greatest gain', max(Z[s]['gain'] for s in QUIET), 5.7, .1)
for n, cut in (('5 June', lambda r: r['day'] < 61197), ('6 June', lambda r: 61197 < r['day'] < 61198), ('all light above 4.95 micrometers', lambda r: r['color'] > 4.95)):
    p = [r for r in D['star'] if not (cut(r) and (r['day'] > START or 'above' in n) and r['camera'] > 3)]
    w = test(p, 4)
    same('gain without %s' % n, w['gain'], {'5 June': 27, '6 June': 80}.get(n, 83))
    same('  change', pc(w['change']), {'5 June': -11.0, '6 June': -12.4}.get(n, -13.4), .1)
# what a camera reads too much or too little, from left to right in eight strips of 255 columns, ln(light); from 195 quiet stars
STRIPS = {4: (-.0177, -.0184, -.0058, -.0030, .0062, .0093, .0147, .0147), 5: (-.0123, -.0075, -.0012, .0012, .0042, .0056, .0057, .0043),
          6: (-.0039, .0026, .0018, .0067, .0063, .0017, -.0039, -.0112)}


def strip(r):
    if r['camera'] < 4:
        return 0.0
    q = min(max((r['column'] - 127.5) / 255, 0), 7)
    k = min(int(q), 6)
    a, b = STRIPS[r['camera']][k:k + 2]
    return a + (q - k) * (b - a)


w = test([dict(r, light=r['light'] * math.exp(-strip(r)), error=r['error'] * math.exp(-strip(r))) for r in D['star']], 4)
same('gain with the slopes of the cameras taken off', w['gain'], 109.5, .1)
same('  change', pc(w['change']), -13.0, .1)
step = course(z, 4, lambda d: 1.0 if d > 5 else 0.0)
line = course(z, 4, lambda d: d / 36.9)
same('chi square: no change', z['chi'][0], 282)
same('  straight line over the whole visit', line[0], 210)
same('  line and bend', z['chi'][1], 169)
same('  one step between 6 and 17 June', step[0], 158)
same('  size of that step', pc(step[1]), -14.2, .1)

print('5. The months before')


def pairs(s, lo, hi):
    out = []
    for r in D[s]:
        if START <= r['day'] < FALL and r['color'] > 4.3:
            b = [x['light'] for x in D[s] if lo < x['day'] < hi and x['camera'] == 6 and abs(x['color'] - r['color']) < .03]
            if b:
                out.append(math.log(r['light'] / middle(b)))
    return out


for n, lo, hi, page, colors in (('February 2026', 61068, 61100, 13, 3), ('January 2026', 61020, 61068, 4, 4), ('June and July 2025', 60825, 60875, -14, 5)):
    p = pairs('star', lo, hi)
    same('early June 2026 against %s' % n, pc(mean(p)), page)
    same('  colors', len(p), colors, 0)
    print('      quiet stars', ' '.join('%+.0f' % pc(mean(pairs(s, lo, hi))) for s in QUIET), '| pictures of the star from',
          ' to '.join(utc(d).strftime('%d %B %Y') for d in (lambda t: (min(t), max(t)))([x['day'] for x in D['star'] if lo < x['day'] < hi and x['camera'] == 6 and any(abs(x['color'] - r['color']) < .03 for r in high)])))
BANDS = ((.75, 1.1, 3), (1.1, 1.7, -2), (1.7, 2.42, 0), (3.8, 4.2, -17), (4.2, 4.6, -21), (4.6, 5.02, -26))
for s in ['star'] + QUIET:
    o = []
    for lo, hi, page in BANDS:
        p = []
        for x in D[s]:
            if 60830 < x['day'] < 60871 and lo <= x['color'] < hi:
                b = [r['light'] for r in D[s] if FALL < r['day'] < 61236 and r['camera'] == x['camera'] and abs(r['color'] - x['color']) < .02]
                if b:
                    p.append(math.log(middle(b) / x['light']))
        if p and s == 'star':
            same('June and July 2025 to after the fall, %.1f to %.1f micrometers' % (lo, hi), pc(middle(p)), page)
        o.append('%+.0f' % pc(middle(p)) if p else '-')
    if s != 'star':
        print('      %s: %s' % (s, ' '.join(o)))

print('6. How much of the glow went, if the star itself shines as in 2010')
W2 = {'star': 8.647, 'quiet 1': 8.750, 'quiet 2': 8.411, 'quiet 3': 8.904, 'quiet 4': 8.797, 'quiet 5': 8.429, 'quiet 6': 9.197}   # AllWISE, 4.6 micrometers
wise = {s: 171787 * 10 ** (-.4 * W2[s]) for s in W2}


def now(s, late):
    return middle([r['light'] for r in D[s] if r['camera'] == 6 and abs(r['color'] - 4.62) < .05 and (not late or FALL < r['day'] < END)])


scale = [now(s, False) / wise[s] for s in QUIET]
after = now('star', True)
out = []
for share in (.20, .24, .28):
    for k in (min(scale), middle(scale), max(scale)):
        for fall in (.14, .16):
            before = after / (1 - fall)
            out.append(100 * (before - after) / (before - wise['star'] * k * (1 - share)))
same('percent of the glow, middle', middle(out), 40, 3)
same('  least', min(out), 32, 1)
same('  most', max(out), 50, 1)

if '--points' in sys.argv:
    with open(os.path.join(HERE, 'points.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['object', 'mjd', 'date_utc', 'days_after_5_june', 'wavelength_um', 'light_5_june_is_1'])
        for s in ['star'] + QUIET:
            for d, c, v in POINTS[s]:
                w.writerow([s, '%.5f' % d, utc(d).strftime('%Y-%m-%d %H:%M'), '%.2f' % (d - 61196.285), '%.4f' % c, '%.4f' % math.exp(v)])
print('ALL AS ON THE PAGE' if not BAD else 'NOT AS ON THE PAGE: %s' % BAD)
sys.exit(1 if BAD else 0)
