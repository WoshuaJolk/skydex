#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from plates.csv and comparison_stars.csv (standard library only)."""
import csv, os
from statistics import median
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open('plates.csv'))); C = list(csv.DictReader(open('comparison_stars.csv'))); ok = True
def check(what, got, want, tol=0.0):
    global ok; good = got == want if isinstance(want, str) else abs(got - want) <= tol; ok &= good; print('ok  ' if good else 'BAD ', what, got if isinstance(got, str) else round(got, 2), 'quoted', want)
H, V, O, I = 'HBC 684', 'Vela star', 'CO Cas', 'IRAS 02224+7227'
seen = lambda s, a=0, b=2000: [r for r in R if r['star'] == s and r['g'] and a <= float(r['year']) < b]
off = lambda s, a=0, b=2000: [r for r in R if r['star'] == s and not r['g'] and a <= float(r['year']) < b]
g = lambda s, day: median(float(r['g']) for r in seen(s) if r['date'] == day)
med = lambda s, a, b: median(float(r['g']) for r in seen(s, a, b)); deep = lambda s, a, b: max(float(r['limit']) for r in off(s, a, b))
for s, n in ((H, 70), (V, 56), (O, 99), (I, 116)): check(s + ' measurements', len(seen(s)), n)
check(H + ' plates 1925 to 1937 without it', len(off(H, 1925, 1938)), 27); check(H + ' 22 June 1936', g(H, '1936-06-22'), 16.8, .06)
check(H + ' first bright', min(r['date'] for r in seen(H, 1937)), '1938-06-24'); check(H + ' June 1938', g(H, '1938-06-24'), 14.5, .06)
check(H + ' May to August 1939', med(H, 1939.37, 1939.6), 12.8, .06); check(H + ' 1944 to 1946', med(H, 1944, 1947), 14.5, .06)
check(V + ' deepest archive limit 1928', deep(V, 1928, 1928.5), 17.3, .06); check(V + ' last plate without it', max(r['date'] for r in off(V, 1928, 1928.9)), '1928-05-12')
check(V + ' first seen', min(r['date'] for r in seen(V)), '1928-12-13'); check(V + ' 13 December 1928', g(V, '1928-12-13'), 14.1, .06); check(V + ' brightest', min(float(r['g']) for r in seen(V)), 12.8, .06)
check(V + ' 1931', med(V, 1931, 1932), 14.4, .06); check(V + ' 1932', med(V, 1932, 1933), 15.4, .06); check(V + ' 1936', med(V, 1936, 1937), 17.5, .06)
check(O + ' first seen', min(r['date'] for r in seen(O)), '1917-11-13'); check(O + ' last deep plate without it', max(r['date'] for r in off(O, 0, 1917)), '1902-12-09')
check(O + ' brightest', min(float(r['g']) for r in seen(O, 0, 1935) if float(r['image_width_arcsec']) < 25), 11.1, .06); check(O + ' November 1921', g(O, '1921-11-26'), 14.7, .06)
check(O + ' late 1936', med(O, 1936.7, 1937), 15.5, .06); check(O + ' 20 August 1944', g(O, '1944-08-20'), 16.0, .06)
check(I + ' archive limit 15 November 1917', max(float(r['limit']) for r in off(I) if r['date'] == '1917-11-15'), 17.0, .06); check(I + ' 11 December 1933', g(I, '1933-12-11'), 16.6, .06)
check(I + ' late 1935', med(I, 1935.6, 1936), 15.1, .06); check(I + ' late 1938', med(I, 1938.8, 1939), 14.2, .06); check(I + ' late 1941', med(I, 1941.7, 1942), 13.3, .06)
check('comparison stars', len(C), 56); check('largest median change of comparison stars', max(abs(median(float(r['change']) for r in C if r['star'] == s)) for s in (H, V, O, I)), .05, .006); check('largest single change', max(abs(float(r['change'])) for r in C), .15, .006)
import math
P = list(csv.DictReader(open('combined_plates.csv'))); L = {r['star']: r for r in csv.DictReader(open('limits.csv'))}
def combined(name, colour, a, b):
    q = [(float(r['flux_blue17']), float(r['error']) ** -2) for r in P if r['star'] == name and a <= float(r['year']) < b]
    w = sum(k for _, k in q); f = sum(x * k for x, k in q) / w; return len(q), 17 - 2.5 * math.log10(f) - .45 * colour, f * w ** .5
n, m, z = combined('HBC 684', 1.77, 1914, 1930); check(H + ' combined 1914 to 1929, plates', n, 21); check(H + ' combined 1914 to 1929', m, 16.6, .15)
n, m, z = combined('HBC 684', 1.77, 1935, 1938); check(H + ' combined 1935 to 1937, plates', n, 10); check(H + ' combined 1935 to 1937', m, 16.7, .1)
n, m, z = combined('Gaia DR4 5326828382799152512', .87, 1923, 1928.6); check(V + ' combined before, plates', n, 29); check(V + ' combined before, weighted mean', m, 17.8, .1); check(V + ' combined before, sigma', z, 4, .2)
n, m, z = combined('Gaia DR4 5326828382799152512', .87, 1938, 1942); check(V + ' combined after, plates', n, 25); check(V + ' combined after', m, 17.5, .1)
for s, q in ((V, 16.8), (O, 15.2), (I, 16.7)): check(s + ' limit with colour', float(L[s]['limit_3sigma_g']), q, .06)
check(O + ' Heidelberg, 3 December 1913', median(float(r['g']) for r in csv.DictReader(open('heidelberg_plates.csv'))), 12.6, .06)
print('ALL OK' if ok else 'SOMETHING DIFFERS'); raise SystemExit(not ok)
