#!/usr/bin/env python3
"""Recomputes every count in the finding from rows.csv (Python standard library, no network).
Each row is a star of the Michigan catalogue with the characters of the archived file and the SIMBAD position.
From the SIMBAD position we work out the star's galactic latitude and its declination precession per century
(1900 to 2000, IAU 1976 angles) and compare signs with the file. --chart rewrites chart.csv."""
import csv, math, os, random, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
R = math.radians
TOL = 2  # arcsec; latitude uses 0.08 degrees (5 arcmin)

def latitude(ra, dec):
    a, d, ap, dp = R(ra), R(dec), R(192.85948), R(27.12825)
    return math.degrees(math.asin(math.sin(d)*math.sin(dp) + math.cos(d)*math.cos(dp)*math.cos(a-ap)))

def dec1900(ra, dec):
    t = -1.0
    ze = R((2306.2181*t + 0.30188*t*t + 0.017998*t**3)/3600)
    th = R((2004.3109*t - 0.42665*t*t - 0.041833*t**3)/3600)
    a, d = R(ra), R(dec)
    return math.degrees(math.asin(math.sin(th)*math.cos(d)*math.cos(a+ze) + math.cos(th)*math.sin(d)))

def field(s):
    """precession field 'sMM SS' in arcsec; also says whether the minutes are zero and whether a minus is there"""
    m = s[:3].replace('-', '').strip(); m = int(m) if m else 0
    q = s[3:].strip()
    return None if not s.strip() or not q else (m*60 + int(q), m == 0, '-' in s)

rows = list(csv.DictReader(open(os.path.join(here, 'rows.csv'), encoding='utf-8')))
rows = [r for r in rows if r['simbad_ra']]
print(len(rows), 'rows with a SIMBAD position')
pool, ppool = [], []
glat, prec, shifted, chart, stars = {}, {}, Counter(), [], {'glat': set(), 'prec': set()}
for r in rows:
    k = r['catalogue']; ra, dec = float(r['simbad_ra']), float(r['simbad_dec'])
    b, g = latitude(ra, dec), float(r['glat_field'])
    if abs(b) > 0.1 and abs(abs(g) - abs(b)) <= 0.08:
        zone = 'listed 0.x' if abs(g) < 0.95 else 'listed 1+'
        flip = b*g < 0
        glat.setdefault(k, Counter())[zone, 'south' if b < 0 else 'north', 'reversed' if flip else 'right'] += 1
        if zone == 'listed 0.x' and k == 'III/80': pool.append((g, b))
        if flip: stars['glat'].add(r['hd']); shifted['latitude'] += abs(-g - b - 0.24) <= 0.08
        if k == 'III/80' and abs(b) < 2: chart.append((g, round(b, 2), 'sign lost' if flip else 'sign kept'))
    f = field(r['precession_dec_field'])
    if f:
        e = 3600*(dec - dec1900(ra, dec)); v, zero, minus = f
        if abs(e) > 8 and abs(v - abs(e)) <= TOL:
            flip = minus != (e < 0)
            prec.setdefault(k, Counter())['0 minutes' if zero else '1+ minutes', 'south' if e < 0 else 'north', 'reversed' if flip else 'right'] += 1
            if zero and k != 'III/133': ppool.append((-v if minus else v, e))
            if flip and zero: stars['prec'].add(r['hd']); shifted['precession'] += abs(v - abs(e) - 3*TOL) <= TOL
for name, t in (('galactic latitude', glat), ('precession in declination', prec)):
    print('==', name)
    for k in sorted(t):
        for c in sorted(t[k]): print('  %-8s %-11s %-6s %-9s %5d' % ((k,) + c + (t[k][c],)))
print('matches after moving the corrected value by three tolerances:', dict(shifted))
random.seed(1)
for name, q, tol in (('latitude', pool, 0.08), ('precession', ppool, TOL)):
    n = []
    for _ in range(50):
        b = [x[1] for x in q]; random.shuffle(b); n.append(sum(y < 0 and abs(x[0] + y) <= tol for x, y in zip(q, b)))
    print('shuffled', name, ': reversed by chance', round(sum(n)/50, 1), 'of', sum(y < 0 for _, y in q))
print('stars with a latitude of the wrong sign', len(stars['glat']), '; with a precession of the wrong sign', len(stars['prec']),
      '; both', len(stars['glat'] & stars['prec']), '; in all', len(stars['glat'] | stars['prec']))
# Two more catalogues, compared with the 1950 position in the same row (galactic pole at 192.25, +27.4, 1950)
def galactic(ra, dec):
    a, d, p = R(ra - 192.25), R(dec), R(27.4)
    b = math.asin(math.sin(d)*math.sin(p) + math.cos(d)*math.cos(p)*math.cos(a))
    l = 303 + math.degrees(math.atan2(math.sin(a), math.cos(a)*math.sin(p) - math.tan(d)*math.cos(p)))
    return l % 360, math.degrees(b)

def apart(l1, b1, l2, b2):
    return math.degrees(math.acos(min(1, math.sin(R(b1))*math.sin(R(b2)) + math.cos(R(b1))*math.cos(R(b2))*math.cos(R(l1-l2)))))

c, far, more, more_pool, far_names = Counter(), [], set(), [], set()
for r in csv.DictReader(open(os.path.join(here, 'rows2.csv'), encoding='utf-8')):
    ra, dec, l, b = (float(r[k]) for k in ('ra1950', 'dec1950', 'glon_field', 'glat_field'))
    tl, tb = galactic(ra, dec)
    if r['catalogue'] == 'II/237':
        if abs(tb) > 0.1 and abs(abs(b) - abs(tb)) <= 0.12:
            lost = b*tb < 0
            c['II/237', 'listed 0.x' if abs(b) < 0.95 else 'listed 1+', 'south' if tb < 0 else 'north', 'reversed' if lost else 'right'] += 1
            if lost: more.add(r['star'])
    else:
        whole, part = int(abs(dec)), abs(dec) % 1
        zone = 'north' if dec > 0 else '-0' if whole == 0 else '-1 to -9' if whole < 10 else '-10 and south'
        if apart(l, b, tl, tb) < 0.3: c['II/114', zone, 'right'] += 1
        else:
            fits = dec < 0 and apart(l, b, *galactic(ra, whole - part)) < 0.3
            c['II/114', zone, 'degrees taken as positive' if fits else 'other'] += 1
            far.append(apart(l, b, tl, tb)); more_pool.append((ra, whole - part, l, b))
            if fits: more.add(r['star']); far_names.add(r['star'])
print('== II/237 and II/114')
for k in sorted(c): print('  %-8s %-34s %5d' % (k[0], ' / '.join(k[1:]), c[k]))
print('II/114: wrong by %.1f to %.1f degrees' % (min(far), max(far)))
n = []
for _ in range(50):
    o = more_pool[:]; random.shuffle(o); n.append(sum(apart(x[2], x[3], *galactic(y[0], y[1])) < 0.3 for x, y in zip(more_pool, o)))
print('II/114 shuffled: matches by chance', round(sum(n)/50, 1), 'of', len(more_pool))
ext = {s for s in more if s in far_names}
lat = {'HD ' + str(int(h)) for h in stars['glat']}
print('precession, all reversed rows:', sum(v for t in prec.values() for k, v in t.items() if k[2] == 'reversed'), '(not in the headline)')
print('headline: latitude', len(lat), '; II/114', len(ext), '; in both', len(lat & ext), '; together', len(lat | ext))
print('without HD 162236, in our entry simbad-measurement-table-faults:', len((lat | ext) - {'HD 162236'}))
if '--chart' in sys.argv:
    with open(os.path.join(here, 'chart.csv'), 'w', newline='', encoding='utf-8') as h:
        h.write('listed_latitude_deg,true_latitude_deg,group\n')
        for c in chart: h.write('%s,%s,%s\n' % c)
