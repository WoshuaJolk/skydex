#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv'))); C = list(csv.DictReader(open(H + '/comparison_stars.csv')))
P = [r for r in R if r['B']]; print(len(P), 'plates show the nova,', P[0]['utc'], 'to', P[-1]['utc'])
print('not seen:', [(r['plate'], r['utc'], r['limit']) for r in R if r['limit']])
for r in P:
    if r['how'].startswith('image'):
        n = [float(c['image_mag']) for c in C if c['plate'] == r['plate'] and c['star'] == 'nova'][0]; k = [c for c in C if c['plate'] == r['plate'] and c['used'] == '1']
        near = [float(c['tycho_B']) for c in k if abs(float(c['image_mag']) - n) < .15]
        print(r['plate'], r['utc'], 'B', r['B'], '+/-', r['error'], '| Tycho stars with the same image size:', len(near), f'median B {st.median(near):.1f}' if near else '(none this large)')
for a, b in (('1943-06', '1943-07'), ('1944-01', '1944-07'), ('1945-04', '1945-07'), ('1946', '1947'), ('1948', '1950')):
    z = [float(r['B']) for r in P if a <= r['utc'] < b]; print(f'{a} to {b}: {len(z)} plates, median B {st.median(z):.1f}, {min(z):.1f} to {max(z):.1f}')
for m in (7.0, 6.0): print(f'B {m}: absolute B {m - 5 * math.log10(2900 / 10) - 4.1 * .43:.1f} at 2.9 kpc with E(B-V) 0.43')
