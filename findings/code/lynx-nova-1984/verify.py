#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv'))); C = list(csv.DictReader(open(H + '/comparison_stars.csv')))
P = [r for r in R if r['B']]; print(len(P), 'plates show the nova,', P[0]['utc'], 'to', P[-1]['utc'])
print('not seen:', [(r['plate'], r['utc'], r['limit']) for r in R if r['limit']])
for r in P:
    if r['how'].startswith('image'):
        n = [float(c['image_mag']) for c in C if c['plate'] == r['plate'] and c['star'] == 'nova'][0]
        near = [float(c['tycho_B']) for c in C if c['plate'] == r['plate'] and c['used'] == '1' and abs(float(c['image_mag']) - n) < .2]
        print(r['plate'], r['utc'], 'B', r['B'], '+/-', r['error'], '| Tycho stars with the same image size:', len(near), f'median B {st.median(near):.1f}' if near else '')
for a, b in (('1984-11-25', '1984-11-26'), ('1984-11-27', '1984-11-28'), ('1984-12-18', '1984-12-19'), ('1984-12-23', '1984-12-24'), ('1985-01', '1985-02'), ('1985-02', '1985-03'), ('1985-03', '1985-04'), ('1985-04', '1985-05')):
    z = [float(r['B']) for r in P if a <= r['utc'] < b]; print(f'{a} to {b}: {len(z)} plates, median B {st.median(z):.1f}, {min(z):.1f} to {max(z):.1f}')
k = [r for r in P if r['utc'][:10] in ('1984-11-25', '1984-12-18')]; print('average fade 25 November to 18 December: 2 magnitudes in %.0f days' % (2 * 365.25 * (float(k[-1]['year']) - float(k[0]['year'])) / (float(k[-1]['B']) - (float(k[0]['B']) + float(k[1]['B'])) / 2)))
d = 1 / (.0086 + 2 * .0526); print('parallax 0.0086 +/- 0.0526 mas: at two sigma farther than %.1f kpc, absolute B at 8.6 brighter than %.1f before dust, height above the plane over %.1f kpc' % (d, 8.6 - 5 * math.log10(d * 100), d * math.sin(math.radians(27.87))))
