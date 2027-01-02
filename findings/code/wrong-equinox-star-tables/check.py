#!/usr/bin/env python3
"""Recomputes the counts in the finding from rows.csv (Python standard library, no network).
Each row is one line of a VizieR table: the listed position, the equinox VizieR's column names give it, the equinox
that fits, the J2000 position VizieR serves, and the star's SIMBAD position. --chart rewrites chart.csv."""
import csv, math, os, random, statistics, sys
from collections import defaultdict
here = os.path.dirname(os.path.abspath(__file__)); R, G = math.radians, math.degrees

def deg(s):
    p = [float(x) for x in s.replace('+', '').replace('-', '').split()]
    return (-1 if s.startswith('-') else 1)*sum(x/60**i for i, x in enumerate(p))

def precess(ra, dec, year):
    "mean equinox of `year` to J2000, IAU 1976 angles (Besselian and Julian years taken as equal: under 0.1 arcsec)"
    T = (year - 2000)/100; t = -T
    w = 2306.2181 + 1.39656*T - 0.000139*T*T
    ze = R((w*t + (0.30188 - 0.000344*T)*t*t + 0.017998*t**3)/3600); z = R((w*t + (1.09468 + 0.000066*T)*t*t + 0.018203*t**3)/3600)
    th = R(((2004.3109 - 0.85330*T - 0.000217*T*T)*t - (0.42665 + 0.000217*T)*t*t - 0.041833*t**3)/3600)
    a, d = R(ra) + ze, R(dec)
    A = math.cos(d)*math.sin(a); B = math.cos(th)*math.cos(d)*math.cos(a) - math.sin(th)*math.sin(d)
    C = math.sin(th)*math.cos(d)*math.cos(a) + math.cos(th)*math.sin(d)
    return G(math.atan2(A, B) + z) % 360, G(math.atan2(C, math.hypot(A, B)))

def sep(p, q):
    "arcsec between two places"
    (a, d), (b, e) = [(R(x), R(y)) for x, y in (p, q)]
    return G(2*math.asin(min(1, math.sqrt(math.sin((d-e)/2)**2 + math.cos(d)*math.cos(e)*math.sin((a-b)/2)**2))))*3600

T = defaultdict(list)
for r in csv.DictReader(open(os.path.join(here, 'rows.csv'), encoding='utf-8')):
    p = deg(r['ra_listed'])*15, deg(r['dec_listed'])
    r['label'], r['true'] = precess(*p, int(r['label_equinox'])), precess(*p, int(r['true_equinox']))
    r['shift'] = sep(r['label'], r['true'])                       # what the wrong label does to the place
    r['star'] = (float(r['simbad_ra']), float(r['simbad_dec'])) if r['simbad_ra'] else None
    r['pm'] = math.hypot(float(r['pmra_mas']), float(r['pmdec_mas']))/1000 if r['star'] else 0
    r['tol'] = (15 if r['table'].startswith('II/') else 10) + 50*r['pm']
    if r['star']: r['dl'], r['dt'] = sep(r['label'], r['star']), sep(r['true'], r['star'])
    T[r['table']].append(r)
med = statistics.median
for t, L in T.items():
    S = [r for r in L if r['star']]
    print('%-23s %4d rows, %4d with a SIMBAD position: %4d at the star under the label (median %6.1f"), %4d under equinox %s (median %4.1f"); label moves the place by %.1f to %.1f arcmin, median %.1f' % (
        t, len(L), len(S), sum(r['dl'] <= r['tol'] for r in S), med(r['dl'] for r in S), sum(r['dt'] <= r['tol'] for r in S), L[0]['true_equinox'], med(r['dt'] for r in S),
        min(r['shift'] for r in L)/60, max(r['shift'] for r in L)/60, med(r['shift'] for r in L)/60))
F = {y: {r['record']: r for r in T['I/143/fk4_%d' % y]} for y in range(1950, 1976, 5)}
A, B = F[1950], F[1975]
m50, m75 = [{k for k, r in X.items() if r['star'] and r['dt'] > r['tol']} for X in (A, B)]
print('FK4: stars that miss in the 1975 file %d, in the 1950 file %d, in both %d' % (len(m75), len(m50), len(m50 & m75)))
# without any star name: the two full files of the catalogue, each read at the equinox of its title
d = [(sep(A[k]['true'], B[k]['true']), 25*A[k]['pm'] if k not in m50 else None) for k in A]
print('FK4 files of 1950 and 1975 against each other: %d of %d stars within 2 arcsec plus 25 years of proper motion; median %.2f"; with the label taken for both, median %.0f"' % (
    sum(x <= 2 + (p if p is not None else 99) for x, p in d), len(d), med(x for x, _ in d), med(sep(A[k]['true'], B[k]['label']) for k in A)))
print('polar stars: all also in the 1975 file:', all(k in B for y in (1955, 1960, 1965, 1970) for k in F[y]), [len(F[y]) for y in (1955, 1960, 1965, 1970)])
I = T['II/197/table1']; far = [r for r in I if r['star'] and r['dt'] > 150]
print('II/197: nearer under 1950 for %d; within 150" for %d; further: %s' % (sum(r['dt'] < r['dl'] for r in I if r['star']), sum(r['dt'] <= 150 for r in I if r['star']), [r['name'] for r in far]))
W = {t: L for t, L in T.items() if t != 'I/143/fk4_1950'}
V = [r for L in W.values() for r in L if r['vizier_ra_j2000']]
o = [(sep((float(r['vizier_ra_j2000']), float(r['vizier_dec_j2000'])), r['label']), 60*r['pm']) for r in V]
near = [sep((float(r['vizier_ra_j2000']), float(r['vizier_dec_j2000'])), r['star']) for L in W.values() for r in L if r['star'] and L[0]['label_equinox'] != L[0]['true_equinox']]
print('served positions against the star: %d checked, nearest %.0f arcsec' % (len(near), min(near)))
print('served positions read: %d of %d rows; within 2 arcsec (plus proper motion) of the place the label gives: %d' % (len(V), sum(map(len, W.values())), sum(x <= 2 + p for x, p in o)))
c = [W[t] for t in ('I/143/fk4_1975', 'II/197/table1', 'J/A+AS/89/311/rad_strs')]; P = [[r['true'] + (r['pm'],) for r in L] for L in c]
# the same star in two catalogues: places at the right equinox within 15 arcsec (the rounding of II/197) plus 25 years of proper motion
both = sum(any(abs(p[1] - q[1]) < 0.05 and sep(p[:2], q[:2]) <= 15 + 25*max(p[2], q[2]) for q in P[i]) for i, j in ((0, 1), (0, 2), (1, 2)) for p in P[j])
n = sum(map(len, c)); print('stars in the three catalogues %d, in two of them %d, distinct %d; shift %.1f to %.1f arcmin, more than 10 arcmin for %d rows' % (
    n, both, n - both, min(r['shift'] for L in c for r in L)/60, max(r['shift'] for L in c for r in L)/60, sum(r['shift'] > 600 for L in c for r in L)))
# control: each star is given the SIMBAD position of a random other star of its table
random.seed(3); hit = tot = 0
for L in c:
    S = [r for r in L if r['star']]; Q = [r['star'] for r in S]; random.shuffle(Q)
    hit += sum(min(sep(r['label'], q), sep(r['true'], q)) <= r['tol'] for r, q in zip(S, Q) if q != r['star']); tot += len(S)
print('control, positions exchanged at random inside the tables: %d of %d match' % (hit, tot))
for t, k in (('I/143/fk4_1975', ('* alf UMi', '* alf Lyr', '* alf CMa', '* alf Ori')), ('J/A+AS/89/311/rad_strs', ('* alf Ori', 'HD 226868', 'V* V1357 Cyg', '* alf Boo')), ('II/197/table1', ('* ksi Per',))):
    for r in W[t]:
        if ' '.join(r['simbad_id'].split()) in k: print('  ', t, r['simbad_id'], r['ra_listed'], r['dec_listed'], 'label gives', '%.3f %.3f' % r['label'], 'star', r['star'], '%.1f arcmin' % (r['dl']/60))
if '--chart' in sys.argv:
    with open(os.path.join(here, 'chart.csv'), 'w', newline='') as q:
        w = csv.writer(q, lineterminator='\n'); w.writerow(['ra_deg', 'offset_arcmin', 'group'])
        for t, g in (('I/143/fk4_1975', 'FK4 stars, 1975 numbers labelled 1950'), ('II/197/table1', 'Perseus stars, 1950 numbers labelled 2000'), ('J/A+AS/89/311/rad_strs', 'Radio stars, 2000 numbers labelled 1950')):
            S = [r for r in W[t] if r['star'] and r['dt'] <= r['tol']]; random.seed(1)
            for r in sorted(random.sample(S, min(300, len(S))), key=lambda r: r['star'][0]): w.writerow(['%.2f' % r['star'][0], '%.2f' % (r['dl']/60), g])
