#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, os, math, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv')))
P = [(r['date'], float(r['g']), float(r['error']), r['plate']) for r in R if r['g']]; L = [(r['date'], float(r['limit'])) for r in R if r['limit']]
print(len(P), 'plates show the star and', len(L), 'do not (limit fainter than g 15),', R[0]['date'], 'to', R[-1]['date'])
for a, b in (('1938-02', '1938-03'), ('1941-04-21', '1941-05-10'), ('1945-02', '1945-03')):
    z = [p for p in P if a <= p[0] < b]; m = min(z, key=lambda p: p[1]); lo = [x for x in L if x[0] < z[0][0]]; hi = [x for x in L if x[0] > z[-1][0]]
    print(f'{z[0][0]} to {z[-1][0]}: {len(z)} plates, brightest g {m[1]:.2f} on {m[0]}; last limit before {max(lo)}, first after {min(hi)}')
    print('   ', ', '.join(f'{d[5:]} {v:.2f}' for d, v, *_ in z))
q = [p for p in P if p[1] > 16]; print(f'other {len(q)} plates: median {st.median(p[1] for p in q):.2f}, range {min(p[1] for p in q):.2f} to {max(p[1] for p in q):.2f}')
C = list(csv.DictReader(open(H + '/comparison_stars.csv'))); d = [float(c['median_outburst_1941']) - float(c['median_all']) for c in C]
print(f'{len(C)} comparison stars, 1941 outburst minus all: median {st.median(d):+.2f}, largest {max(d, key=abs):+.2f}')
for plx in (.700 - .055, .700, .700 + .055): print(f'parallax {plx:.3f} mas: {1000/plx:.0f} pc, absolute g at 12.42 without dust correction {12.42 - 5 * math.log10(100 / plx):.1f}')
