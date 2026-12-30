#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv'))); C = list(csv.DictReader(open(H + '/comparison_stars.csv')))
P = [r for r in R if r['B']]; print(len(P), 'plates show the star,', len(R) - len(P), 'do not')
print('not seen:', [(r['plate'], r['utc'], r['limit']) for r in R if r['limit']])
for r in P:
    if r['how'].startswith('image'):
        n = [float(c['image_mag']) for c in C if c['plate'] == r['plate'] and c['star'] == 'nova'][0]
        near = [float(c['tycho_B']) for c in C if c['plate'] == r['plate'] and c['used'] == '1' and abs(float(c['image_mag']) - n) < .15]
        print(r['plate'], r['utc'], 'B', r['B'], '+/-', r['error'], '| Tycho stars with the same image size:', len(near), f'median B {st.median(near):.1f}' if near else '')
for a, b in (('1905-04-03', '1905-04-04'), ('1905-04-08', '1905-04-09'), ('1905-04-13', '1905-04-14'), ('1948-04-03', '1948-04-04'), ('1948-04-07', '1948-04-08'), ('1948-05', '1948-07'), ('1948-07', '1948-10'), ('1949', '1950')):
    z = [float(r['B']) for r in P if a <= r['utc'] < b]; print(f'{a} to {b}: {len(z)} plates, median B {st.median(z):.1f}, {min(z):.1f} to {max(z):.1f}')
print('parallax 0.035 +/- 0.091 mas: at two sigma farther than %.1f kpc, so absolute B at 9.2 brighter than %.1f before dust' % (1 / (.035 + 2 * .091), 9.2 - 5 * math.log10(1000 / (.035 + 2 * .091) / 10)))
