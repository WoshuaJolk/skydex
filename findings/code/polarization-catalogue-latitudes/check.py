#!/usr/bin/env python3
"""Recomputes every count in the finding from rows.csv (Python standard library, no network).
Each row is a star of VizieR II/178 as the archived file lists it, with its SIMBAD position (J2000) and, for comparison,
the latitude and angles in II/34A and II/226. --chart rewrites chart.csv."""
import csv, math, os, random, sys
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__)); R, G = math.radians, math.degrees
wrap = lambda x, p: (x + p/2) % p - p/2
pct = lambda n, m: '%d of %d (%.0f%%)' % (n, m, 100*n/m if m else 0)

def precess(ra, dec, year):
    t = (year - 2000)/100
    ze, z, th = (R(x/3600) for x in (2306.2181*t + 0.30188*t*t, 2306.2181*t + 1.09468*t*t, 2004.3109*t - 0.42665*t*t))
    a, d = R(ra) + ze, R(dec)
    A, B, C = math.cos(d)*math.sin(a), math.cos(th)*math.cos(d)*math.cos(a) - math.sin(th)*math.sin(d), math.sin(th)*math.cos(d)*math.cos(a) + math.cos(th)*math.sin(d)
    return G(math.atan2(A, B) + z) % 360, G(math.asin(C))

def galactic(ra, dec, pra=192.85948, pdec=27.12825, lcp=122.93192):
    a, d, p = R(ra - pra), R(dec), R(pdec)
    b = math.asin(math.sin(d)*math.sin(p) + math.cos(d)*math.cos(p)*math.cos(a))
    return (lcp - G(math.atan2(math.cos(d)*math.sin(a), math.sin(d)*math.cos(p) - math.cos(d)*math.sin(p)*math.cos(a)))) % 360, G(b)

def toward(pra, pdec, ra, dec):
    "direction of the galactic pole at the star, from north through east"
    return G(math.atan2(math.cos(R(pdec))*math.sin(R(pra - ra)), math.sin(R(pdec))*math.cos(R(dec)) - math.cos(R(pdec))*math.sin(R(dec))*math.cos(R(pra - ra))))

def sep(l1, b1, l2, b2):
    "degrees between two places"
    b1, b2, d = R(b1), R(b2), R(l1 - l2)
    return G(2*math.asin(min(1, math.sqrt(math.sin((b1-b2)/2)**2 + math.cos(b1)*math.cos(b2)*math.sin(d/2)**2))))

# the older galactic system: pole 12h40m, +28 (equinox 1900), longitude from the ascending node on the equator.
# The Galactic centre of the present system stands in it at:
L0, B0 = galactic(*precess(266.40499, -28.93617, 1900), 190, 28, 90)
print('zero point of the present system in the older one: %.2f, %.2f; so the move of the origin is %+.2f, %+.2f' % (L0, B0, 360 - L0, -B0))
S = []
for r in csv.DictReader(open(os.path.join(here, 'rows.csv'), encoding='utf-8')):
    ra, dec = float(r['simbad_ra']), float(r['simbad_dec']); r['l'], r['b'] = galactic(ra, dec)
    r['L'], r['B'] = float(r['glon']), float(r['glat'])
    r['lo'], r['bo'] = galactic(*precess(ra, dec, 1900), 190, 28, 90)
    r['l2'], r['b2'] = (r['lo'] + 32.31) % 360, r['bo'] + 1.40          # origin moved, axes not turned
    r['off'] = sep(r['L'], r['B'], r['l'], r['b']); r['d'] = r['B'] - r['b']
    r['gap'] = sep(r['l2'], r['b2'], r['l'], r['b'])                      # the two readings apart
    r['shifted'] = r['off'] > 0.25 and sep(r['L'], r['B'], r['l2'], r['b2']) <= 0.15
    r['same_lon'] = abs(wrap(r['L'] - r['l'], 360)*math.cos(R(r['b']))) <= 0.25
    r['first'] = r['same_lon'] and r['d'] > 0.25 and abs(r['B'] - r['bo'] - 1.40) <= 0.15
    S.append(r)
P0 = lambda r: not r['other_entry']
fit = [r for r in S if r['first']]; on = [r for r in fit if P0(r)]; wide = [r for r in S if r['shifted']]
north = [r for r in S if r['same_lon'] and r['d'] > 0.25]
print(len(S), 'rows with a star;', sum(r['same_lon'] and abs(r['d']) <= 0.25 for r in S), 'with the right longitude and latitude;', len(north), 'with a right longitude, listed too far north')
print('RULE WRITTEN FIRST: ', len(fit), 'rows,', len({r['hd'] for r in fit}), 'stars; counted, in no other entry of ours:', len({r['hd'] for r in on}))
print('   other entries:', dict(Counter(r['other_entry'] for r in fit if r['other_entry'])))
for name, g in (('all', fit), ('counted', on)):
    v = sorted(r['d'] for r in g); print('   %s: %d, shift %.2f to %.2f, median %.2f degrees; over 1 degree %d; wrong side of the plane %d' % (name, len(g), v[0], v[-1], v[len(v)//2], sum(x > 1 for x in v), sum(r['B']*r['b'] < 0 for r in g)))
e = [r['B'] - r['bo'] for r in fit]; m = sum(e)/len(e); print('   listed minus older latitude: mean %.3f, scatter %.3f' % (m, (sum((x-m)**2 for x in e)/len(e))**.5))
off = [r for r in S if r['off'] > 0.25]; med = lambda v: sorted(v)[len(v)//2]
print('WIDER RECIPE, after the data had been seen, not counted:', len(wide), 'of', len(off), 'stars listed over 0.25 degrees off;', sum(r['first'] for r in wide), 'of them by the first rule too;', sum(not r['same_lon'] and r['shifted'] for r in S), 'of the', sum(not r['same_lon'] for r in S), 'with a longitude off')
print('   median offset from the older system: longitude %.2f, latitude %.2f; farthest %.2f degrees' % (med([wrap(r['L'] - r['lo'], 360) for r in wide]), med([r['B'] - r['bo'] for r in wide]), max(r['off'] for r in wide)))
print('== controls')
for t in sorted({r['remark'] for r in S}, key=lambda t: -sum(r['remark'] == t for r in S))[:5]: print('  %-12s' % (t or '(none)'), pct(sum(r['first'] for r in S if r['remark'] == t), sum(r['remark'] == t for r in S)), '; wider', sum(r['shifted'] for r in S if r['remark'] == t))
print('  turned south', sum(r['same_lon'] and r['d'] < -0.25 and abs(r['d'] + r['bo'] + 1.40 - r['b']) <= 0.15 for r in S))
random.seed(1); n = []
for _ in range(50): q = [r['bo'] - r['b'] for r in north]; random.shuffle(q); n.append(sum(abs(r['d'] - x - 1.40) <= 0.15 for r, x in zip(north, q)))
print('  expected shifts exchanged between stars', pct(sum(n)/50, len(north)), 'against', pct(len(fit), len(north)))
pair = [(wrap(r['l2'] - r['l'], 360)*math.cos(R(r['b'])), r['b2'] - r['b']) for r in off]; n = []
for _ in range(50): q = pair[:]; random.shuffle(q); n.append(sum(math.hypot(wrap(r['L'] - r['l'], 360)*math.cos(R(r['b'])) - x[0], r['d'] - x[1]) <= 0.15 for r, x in zip(off, q)))
print('  the same for the wider recipe', pct(sum(n)/50, len(off)), 'against', pct(len(wide), len(off)))
k = [r for r in on if r['glat_ii34a']]; print('  II/34A has the latitude within 0.25:', pct(sum(abs(float(r['glat_ii34a']) - r['b']) <= 0.25 for r in k), len(k)))
print('== angles')
def angle(r): return (G(math.atan2(float(r['u_mag']), float(r['q_mag'])))/2 + 90) % 180
def group(name, rows):
    a = []
    for r in rows:
        P = 46.05*math.hypot(float(r['q_mag']), float(r['u_mag']))
        if P <= 0.8 or not r['paeq_ii226']: continue
        x = precess(float(r['simbad_ra']), float(r['simbad_dec']), 1950); pa = float(r['paeq_ii226'])
        a.append((wrap(angle(r) - float(r['pagal_ii226']), 180), wrap(angle(r) - pa + toward(177.25, 27.4, *x), 180), int(r['record']), P/float(r['pol_ii226']) if float(r['pol_ii226']) else 0, r, x[1]))
    N = len(a); print('  %-34s compared %d; off by more than 5: %s, more than 10: %s; within 5 with the pole at 11h49m: %s' % (name, N, pct(sum(abs(x[0]) > 5 for x in a), N), pct(sum(abs(x[0]) > 10 for x in a), N), pct(sum(abs(x[1]) <= 5 for x in a), N)))
    return a
a = group('shifted, no remark', [r for r in on if r['remark'] == '']); group('shifted, HALL', [r for r in on if r['remark'] == 'HALL'])
group('right place, no remark', [r for r in S if r['remark'] == '' and r['same_lon'] and abs(r['d']) <= 0.25])
q = [x for x in a if x[2] % 2 == 0]; print('  even records only:', pct(sum(abs(x[1]) <= 5 for x in q), len(q)), 'against', pct(sum(abs(x[0]) <= 5 for x in q), len(q)))
q = [x for x in a if abs(x[0]) > 5]; print('  off by more than 5 and repaired:', pct(sum(abs(x[1]) <= 5 for x in q), len(q)))
print('  same degree of polarization within 10%:', pct(sum(abs(x[3]-1) < .1 for x in a), len(a)))
q = [x for x in a if x[4]['pagal_ii34a']]; print('  II/34A and II/226 agree within 5:', pct(sum(abs(wrap(float(x[4]['pagal_ii34a']) - float(x[4]['pagal_ii226']), 180)) <= 5 for x in q), len(q)), '; II/178 and II/34A:', pct(sum(abs(wrap(angle(x[4]) - float(x[4]['pagal_ii34a']), 180)) <= 5 for x in q), len(q)))
for lo, hi in ((-90, -40), (-40, 40), (40, 90)):
    q = sorted(x[0] for x in a if lo <= x[5] < hi); print('  declination %d to %d: median difference %.1f (%d)' % (lo, hi, q[len(q)//2], len(q)))
for h in sys.argv[2:] if '--star' in sys.argv else []:
    for r in S:
        if r['hd'] == h: print(h, r['L'], r['B'], round(r['l'], 1), round(r['b'], 1), r['glat_ii34a'], r['first'])
if '--chart' in sys.argv:
    with open(os.path.join(here, 'chart.csv'), 'w', newline='', encoding='utf-8') as h:
        h.write('longitude_deg,latitude_difference_deg,group\n')
        for i, r in enumerate(S):
            g = 'shifted' if r['first'] else 'same recipe (not counted)' if r['shifted'] else 'right place' if r['off'] <= 0.25 else ''
            if g and abs(r['b']) < 30 and i % (4 if g == 'right place' else 2) == 0: h.write('%.1f,%.2f,%s\n' % (r['l'], r['d'], g))
