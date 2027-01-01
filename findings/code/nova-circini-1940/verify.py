#!/usr/bin/env python3
"""Recompute the quoted numbers from plates.csv and control.csv (standard library only)."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(H + '/plates.csv'))); K = list(csv.DictReader(open(H + '/control.csv')))
for n in sorted({r['nova'] for r in R}, key=lambda n: n[-4:]):
    r = [x for x in R if x['nova'] == n]; s = [x for x in r if x['state'] == 'seen']; b = [x for x in r if x['state'] == 'not seen before']; m = min(s, key=lambda x: float(x['g']))
    cam = sorted({''.join(c for c in x['plate'] if c.isalpha()) for x in s}); e = b[-1] if b else None
    print(f"{n}: seen on {len(s)} plates of {len(cam)} telescope series ({', '.join(cam)}), {s[0]['date']} to {s[-1]['date']}")
    print(f"   last plate without it: {e['date']} (limit {e['limit']}, {-float(e['days']):.0f} days before); deepest within 100 days before: {max([float(x['limit']) for x in b if float(x['days']) > -100], default=None)}")
    print(f"   brightest: g {m['g']} +/- {m['error']} on {m['date']} ({m['how']})")
    print('   fade (days, g):', ', '.join(f"{float(x['days']):.0f}: {float(x['g']):.1f}" for x in s[1::max(1, len(s) // 9)]) + f"; last {float(s[-1]['days']):.0f}: {float(s[-1]['g']):.1f}")
    k = [x for x in K if x['nova'] == n]; print(f"   control, other years: {len(k)} plates, {k[0]['date']} to {k[-1]['date']}; brighter than 12.5 at the place:", [x['plate'] for x in k if x['g_at_place'] and float(x['g_at_place']) < 12.5])
print('control plates in all:', len(K))
