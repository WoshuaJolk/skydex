#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv')))
P = [(r['date'], float(r['g']), float(r['error']), r['plate']) for r in R if r['g']]
print(len(P), 'plates show the star,', P[0][0], 'to', P[-1][0])
for a, b in (('1895', '1904'), ('1904', '1910'), ('1918-04', '1918-05'), ('1919-02', '1919-05'), ('1919-05', '1919-07'), ('1920-03', '1920-07'), ('1920-12', '1921'),
             ('1922', '1923'), ('1923', '1926'), ('1926', '1931'), ('1931', '1938'), ('1938', '1955'), ('1970', '1990')):
    z = [v for d, v, *_ in P if a <= d < b]
    if z: print(f'{a} to {b}: {len(z)} plates, median {st.median(z):.2f}, range {min(z):.2f} to {max(z):.2f}')
print('brightest outside 1919 and 1920:', sorted((v, d, p) for d, v, e, p in P if d[:4] not in ('1919', '1920'))[:3])
print('limits, June 1918 to January 1919:', [(r['date'], r['limit']) for r in R if r['limit'] and '1918-06' <= r['date'] < '1919-02'])
C = list(csv.DictReader(open(H + '/comparison_stars.csv'))); d = [float(c['median_1919']) - float(c['median_1910_1918']) for c in C]
print(f'{len(C)} comparison stars, 1919 minus 1910-18: median {st.median(d):+.2f}, largest {max(d, key=abs):+.2f}')
for plx in (.204, .204 + .04 + 3 * .014): print(f'parallax {plx:.3f} mas: {1/plx:.1f} kpc, absolute g at 8.72 without dust correction {8.72 - 5 * math.log10(100 / plx):.1f}')
