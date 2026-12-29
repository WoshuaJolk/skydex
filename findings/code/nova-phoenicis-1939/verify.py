#!/usr/bin/env python3
"""Recompute the numbers quoted in the entry from peak.csv, plates.csv and gaia.csv (standard library only)."""
import csv, math, os
from statistics import mean, median
here = os.path.dirname(os.path.abspath(__file__)); load = lambda n: list(csv.DictReader(open(os.path.join(here, n))))
P, R = load('peak.csv'), [r for r in load('plates.csv') if r['strength'] and r['limit']]
for r in R:
    for k in ('limit', 'strength', 'empty_max', 'ref_rms_arcsec', 'mag', 'mag_scatter', 'east', 'north'): r[k] = float(r[k]) if r[k] else None
    r['offset'] = math.hypot(r['east'], r['north']) if r['east'] is not None else None
print('Near the peak (peak.csv):')
for r in P: print(f"  {r['plate']:8} {r['date'][:10]}  B {float(r['B']):5.2f} +/- {float(r['error']):.2f}")
seen = [r for r in R if r['mag'] and r['strength'] > (r['empty_max'] or 0) and r['offset'] < 6]
print('\nAll years:', len(R), 'plates measured. Seen (over 5 times the noise, above every empty place tested, within 6 arcsec):', len(seen))
def group(name, lo, hi):
    z = [r for r in seen if lo <= r['date'] < hi]; print(f"  {name:16} {len(z):3} plates, median B {median(r['mag'] for r in z):.2f}, range {min(r['mag'] for r in z):.2f} to {max(r['mag'] for r in z):.2f}")
for g in (('1926 to 1938', '1926', '1939'), ('Jun-Nov 1940', '1940-06', '1940-12'), ('1941 to 1944', '1941', '1945'), ('1945 to 1950', '1945', '1951')): group(*g)
plates = {r['plate'] for r in P} | {r['plate'] for r in seen if '1940-06' <= r['date'] < '1940-12'}
print('Different plates showing the eruption, November 1939 to November 1940:', len(plates), 'from telescope series', sorted({p.rstrip('0123456789') for p in plates}))
print('\nLast plates before (not seen):')
for r in R:
    if '1939-09' <= r['date'] < '1939-11': print(f"  {r['plate']} {r['date'][:10]}: limit B {r['limit']}, peak {r['strength']} x noise, highest empty place {r['empty_max']}")
z = [r for r in R if r['limit'] >= 13.5 and not '1939-11' <= r['date'] < '1941']; b = [r for r in seen if r in z and r['mag'] < 15]
print('Plates of other years reaching B 13.5 or fainter:', len(z), '; with a detection brighter than B 15:', [(r['plate'], r['date'][:10], r['mag'], r['mag_scatter']) for r in b])
s = [r for r in seen if '1940-06' <= r['date'] < '1940-12' and r['ref_rms_arcsec'] < 1.3]
e, n = mean(r['east'] for r in s), mean(r['north'] for r in s); print(f"Place: mean of {len(s)} plates of 1940 {e:+.2f} E {n:+.2f} N = {math.hypot(e, n):.2f} arcsec; a22011 alone", [r['offset'] and round(r['offset'], 2) for r in s if r['plate'] == 'a22011'])
G = {r['item']: r for r in load('gaia.csv')}; v = lambda k: float(G[k]['value']); p = v('parallax') + .04 + 3 * float(G['parallax']['error'])
d = 1000 / p; print(f"\nParallax below {p:.2f} mas (3 sigma, allowing 0.04 mas zero point): beyond {d/1000:.1f} kpc, more than {d*abs(math.sin(math.radians(v('galactic_latitude'))))/1000:.1f} kpc from the plane")
for m in (float(r['B']) for r in P if r['date'].startswith('1939-11-09')): print(f'  B {m:.2f} on 9 November: absolute magnitude {m - 5*math.log10(d/10):.1f} or brighter')
