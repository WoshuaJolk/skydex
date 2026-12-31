#!/usr/bin/env python3
"""Counts the numbers of the follow-up again from the tables beside it.  python3 check.py  (plain Python, no network)"""
import csv, math, os
from datetime import datetime, timedelta
H = os.path.dirname(os.path.abspath(__file__)); read = lambda *p: list(csv.DictReader(open(os.path.join(H, *p))))
A, B = 'APASS_J074716.4+424856', 'APASS_J074713.6+424907'
STAR = (116.819997, 42.813620); ENTRY = {A: (116.818291, 42.815641), B: (116.806476, 42.818493)}
VSX = dict(maximum=10.8, epoch=2446052.81)                       # B/vsx, entry 132307
day = lambda jd: (datetime(2000, 1, 1, 12) + timedelta(days=jd - 2451545)).strftime('%d %B %Y, %H:%M UT')

P = read('harvard_plates.csv'); page = {r['plate']: r for r in read('..', '..', '..', '..', 'code', 'lynx-nova-1984', 'plates.csv')}
print('VSX: maximum', VSX['maximum'], 'at', day(VSX['epoch']))
for e in (A, B):
    d = math.hypot((ENTRY[e][0] - STAR[0]) * math.cos(math.radians(STAR[1])), ENTRY[e][1] - STAR[1]) * 3600
    print('\nHarvard\'s automatic light curve filed under %s, %.1f arcseconds from the star' % (e, d))
    for r in P:
        if r['filed_under'] == e and float(r['jd_middle']) < 2446060:
            here = r['brightness'] and float(r['image_arcsec_from_the_star']) < 15
            print('  ', r['plate'], day(float(r['jd_middle'])), ('brightness ' + r['brightness'] + ('' if here else ' (another star)')) if r['brightness'] else 'nothing, limit ' + r['limit'], '| page:', page[r['plate']]['B'] or 'not seen')
first = next(r for r in P if r['filed_under'] == A and r['brightness'])
print('\nfirst and brightest under', A + ':', first['plate'], first['brightness'], '| away from VSX by %.2f magnitudes and %.0f minutes' % (float(first['brightness']) - VSX['maximum'], abs(float(first['jd_middle']) - VSX['epoch']) * 1440))
assert first['plate'] == 'dnb04469' and float(first['brightness']) == min(float(r['brightness']) for r in P if r['filed_under'] == A and r['brightness'])

def line(q, centre, half, inner, outer):
    """strength of a line in angstroms: light above a straight line through both sides, summed; error from the scatter beside it"""
    s = [(x - centre, f) for x, f in q if inner < abs(x - centre) < outer]; n = len(s); mx = sum(x for x, _ in s) / n; my = sum(f for _, f in s) / n
    k = sum((x - mx) * (f - my) for x, f in s) / sum((x - mx) ** 2 for x, _ in s); c = lambda x: my + k * (x - centre - mx); sd = math.sqrt(sum((f - c(x + centre)) ** 2 for x, f in s) / (n - 2))
    w = sum((q[i][1] / c(q[i][0]) - 1) * (q[i + 1][0] - q[i - 1][0]) / 2 for i in range(1, len(q) - 1) if abs(q[i][0] - centre) < half)
    st = [(q[i + 1][0] - q[i - 1][0]) / 2 for i in range(1, len(q) - 1) if abs(q[i][0] - centre) < half]
    return w, sd / c(centre) * math.hypot(math.sqrt(sum(t * t for t in st)), sum(st) / math.sqrt(n))
S = {}
for r in read('spectra.csv'):
    if float(r['weight']) > 0: S.setdefault((r['star'], r['date']), []).append((float(r['wavelength']), float(r['light'])))
print('\nstrength in angstroms (wavelengths in vacuum)\nstar     date      hydrogen alpha    oxygen 5008      oxygen 4960')
for (n, d), q in S.items(): print(n.ljust(8), d, *('%8.2f +- %.2f' % line(q, *a) for a in ((6564.61, 35, 45, 120), (5008.24, 12, 14, 45), (4960.30, 10, 14, 30))))
