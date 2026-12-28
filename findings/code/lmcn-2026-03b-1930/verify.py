#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from plates.csv and gaia_motion.csv (standard library only)."""
import csv, math, os
from statistics import mean, median, stdev
here = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(os.path.join(here, 'plates.csv'))) if r['strength'] and r['limit']]
for r in R:
    for k in ('limit', 'strength', 'empty_max', 'ref_rms_arcsec', 'mag', 'mag_scatter', 'east', 'north'): r[k] = float(r[k]) if r[k] else None
    r['offset'] = math.hypot(r['east'], r['north']) if r['mag'] else None
seen = [r for r in R if r['mag'] and r['strength'] > r['empty_max'] and r['offset'] < 6]
print(len(R), 'plates measured,', R[0]['date'][:4], 'to', R[-1]['date'][:4])
print('\nSeen (peak above 5 times the noise, above every empty place tested, within 6 arcsec):')
for r in seen: print(f"  {r['plate']:8} {r['date'][:10]}  B {r['mag']:.2f} +/- {r['mag_scatter']:.2f}  {r['strength']:4.1f} x noise  {r['offset']:.1f} arcsec")
print('Above 5 times the noise but failing the other tests:', ', '.join(f"{r['plate']} ({r['date'][:4]}, {r['offset']:.1f} arcsec)" for r in R if r['mag'] and r not in seen))
early = [r for r in seen if r['date'] < '1930-04']
print('\nJanuary to March 1930:', len(early), 'plates')
a = [r for r in seen if r['plate'][0] == 'a' and r['plate'][1].isdigit()]
e, n = mean(r['east'] for r in a), mean(r['north'] for r in a)
print(f"24-inch plates of 1932 to 1936: {len(a)}; mean offset {e:+.2f} E {n:+.2f} N = {math.hypot(e, n):.2f} arcsec; scatter {stdev(r['east'] for r in a):.2f}, {stdev(r['north'] for r in a):.2f}; reference stars {median(r['ref_rms_arcsec'] for r in a):.2f}")
print('\nPlates reaching B 16 or fainter: number, and how many have a peak above 3 times the noise')
for name, lo, hi in (('before 20 Jan 1930', '1880', '1930-01-20'), ('Nov 1930 to 1937', '1930-11', '1938'), ('1938 to 1941', '1938', '1942'), ('1942 onwards', '1942', '2000')):
    z = [r for r in R if lo <= r['date'] < hi and r['limit'] >= 16]; print(f"  {name:20} {len(z):3} {sum(r['strength'] > 3 for r in z):3}   above 5: {sum(r['strength'] > 5 for r in z)}")
o = [r for r in R if not '1930-01-20' <= r['date'] < '1938' and r['limit'] >= 13.5]
print('Plates of other years reaching B 13.5:', len(o), '; star seen on', sum(r in seen for r in o))
for r in R:
    if r['plate'] in ('a03427', 'a14266', 'rb00704', 'a25079'): print(f"  {r['plate']} {r['date'][:10]}: limit {r['limit']}, peak {r['strength']} x noise")
G = list(csv.reader(open(os.path.join(here, 'gaia_motion.csv'))))
star, lmc = ([float(x) for x in g[1:5]] for g in G[2:4]); plx, eplx = map(float, G[2][5:7]); near = 1000 / (plx + 3 * eplx)
print('\nGaia DR4 motion minus LMC stars, in combined errors:', ' '.join(f'{(star[i] - lmc[i]) / math.hypot(star[i + 1], lmc[i + 1]):+.1f}' for i in (0, 2)))
print(f'Farther than {near / 1000:.1f} kpc (3 sigma)')
b = min(r['mag'] for r in early); print(f'Brightest B {b:.2f}: absolute {b - 18.48:.1f} at the LMC (modulus 18.48, no dust correction), or {b - 5 * math.log10(near / 10):.1f} at the nearest allowed distance')
