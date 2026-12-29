#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and comparison_stars.csv (standard library only)."""
import csv, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv')))
P = [(r['date'], float(r['g']), float(r['error']), r['plate']) for r in R]
print(len(P), 'plates,', P[0][0], 'to', P[-1][0])
q = [b for d, b, *_ in P if d > '1910' and not '1939-08' < d < '1942-01-15']
print(f'quiet: {len(q)} plates, median {st.median(q):.2f}, scatter {st.pstdev(q):.2f}, brightest {min(q):.2f}')
for a, b in (('1939-02', '1939-03'), ('1939-09', '1939-10'), ('1939-10', '1940-01-06'), ('1940-01-07', '1940-03'), ('1940-04', '1940-05'), ('1940-09', '1940-11-21'),
             ('1940-11-22', '1941-03'), ('1941-03', '1941-05'), ('1941-10', '1941-12'), ('1942-01', '1942-05'), ('1901', '1902')):
    z = [v for d, v, *_ in P if a <= d < b]
    print(f'{a} to {b}: {len(z)} plates, median {st.median(z):.2f}, range {min(z):.2f} to {max(z):.2f}')
C = list(csv.DictReader(open(H + '/comparison_stars.csv')))
d = [float(c['median_1940_1941']) - float(c['median_1910_1939']) for c in C]
print(f'{len(C)} comparison stars: change of the median from 1910-39 to 1940-41: median {st.median(d):+.2f}, largest {max(d, key=abs):+.2f}')
