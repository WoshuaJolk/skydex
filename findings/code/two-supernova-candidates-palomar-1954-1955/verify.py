#!/usr/bin/env python3
"""Recompute the quoted fades and the chance of lookalikes (standard library only)."""
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measurements.csv'))))
for g in ('NGC 337A', 'NGC 3344'):
    for c in ('red', 'blue'):
        a, b = ([r for r in R if r['galaxy'] == g and r['plate'] == p + c] for p in ('poss1_', 'poss2ukstu_'))
        old, new = [float(r['mag']) for r in a], b[0]; faint = new['is_limit'] == 'True' or float(new['signal_to_noise']) < 5
        print(f"{g} {c}: {', '.join(r['date'] + ' ' + r['mag'] for r in a)}; {new['date']} {new['mag']}{' (faint or not seen)' if faint else ''}; faded by about {float(new['mag']) - max(old):.1f} or more")
# control search: 95 sq deg outside galaxies, 8 inside; 3 objects there had faded strongly without explanation
m = 3 * 8 / 95; p0 = math.exp(-m)
print(f'Lookalikes expected in the galaxy area: {m:.2f}; chance of at least one {1 - p0:.0%}, at least two {1 - p0 * (1 + m):.1%}')
