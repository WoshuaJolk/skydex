#!/usr/bin/env python3
"""Recomputes the numbers quoted in the entry from plates.csv and stars.csv (standard library only)."""
import csv, math, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = list(csv.DictReader(open('plates.csv'))); ok = True
def check(what, got, want, tol=0.0):
    global ok; good = abs(got - want) <= tol; ok &= good; print('ok  ' if good else 'BAD ', what, round(got, 2), 'quoted', want)
E = {}
for r in R: E.setdefault((r['star'], r['outburst']), []).append(r)
on = {k: [r for r in v if r['state'] != 'not in outburst'] for k, v in E.items()}; off = {k: [r for r in v if r['state'] == 'not in outburst'] for k, v in E.items()}
check('stars', len({k[0] for k in E}), 16); check('outbursts', len(E), 20)
check('stars listed as dwarf novae or CVs', len({k[0] for k in E if not k[0].startswith('Gaia')}), 14)
check('plates in outburst', sum(map(len, on.values())), 80); check('fewest plates per outburst', min(map(len, on.values())), 2)
cam = {k: {re.match('[a-z]+', r['plate'])[0] for r in v} for k, v in on.items()}
check('outbursts seen by two or more cameras', sum(len(c) > 1 for c in cam.values()), 16)
check('outbursts with a plate without it within 47 days', sum(bool(v) for v in off.values()), 20)
B = lambda s, o: [float(r['B']) for r in E[s, o] if r['B']]
J = B('SDSS J101421.55+063857.7', '1940'); check('J1014 on 29 April 1940', J[0], 10.7, .05); check('J1014 on 30 April 1940', J[1], 11.4, .05)
plx = 5.3522; check('distance of J1014 from its companion, pc', 1000 / plx, 187, .5); check('absolute B of J1014', J[0] + 5 + 5 * math.log10(plx / 1000), 4.4, .06)
g = 'Gaia DR4 6019383509892755456'; b = B(g, '1941'); check('G6019 first plates 1941', sum(b[:3]) / 3, 15.8, .06); check('G6019 last plates 1941', sum(b[-3:]) / 3, 14.9, .06)
check('G6019 mean 1942', sum(B(g, '1942')) / 3, 15.1, .05)
print('ALL OK' if ok else 'SOMETHING DIFFERS'); raise SystemExit(not ok)
