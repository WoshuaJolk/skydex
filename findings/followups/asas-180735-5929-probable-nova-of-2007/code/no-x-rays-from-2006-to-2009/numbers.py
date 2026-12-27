#!/usr/bin/env python3
"""Prints the numbers of the follow-up "no X-rays from 2006 to 2009" from its two tables. Standard Python."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
SHARE = 0.69                      # part of the star's light that would count at Swift's entry 7.1 arcminutes away
swift = [(r['place'], int(r['year']), int(r['month']), float(r['value_mcrab']), float(r['error_mcrab'])) for r in rows('swift_monthly.csv')]
for name, first, last in (('SWIFT J1807.2-5936', (2006, 9), (2007, 8)), ('SWIFT J1807.2-5936', (2007, 9), (2008, 12))):
    s = [r for r in swift if r[0] == name and first <= r[1:3] <= last]
    top = max(s, key=lambda r: r[3] + 3 * r[4])
    lim = (top[3] + 3 * top[4]) / SHARE / 10
    print('Swift %d-%02d to %d-%02d: %d months, highest value plus 3 errors, for the star: %.1f%% of the Crab nebula (%d-%02d)' % (first + last + (len(s), lim) + top[1:3]))
top = max((r for r in swift if r[0] == 'GX 339-4'), key=lambda r: r[3])
print('For comparison GX 339-4: %.0f%% of the Crab nebula in %d-%02d' % (top[3] / 10, top[1], top[2]))
for r in rows('xmm_passes.csv'):
    print('XMM-Newton', r['date'], r['seconds'], 's:', r['xrays_0.2_to_2_keV'], 'X-rays,', r['expected_from_background'], 'expected, less than', r['limit_95_per_second'], 'per second')
p = [r for r in rows('xmm_passes.csv') if r['date'] == '2008-04-01'][0]
for d in (6000, 7500, 9000):      # V598 Puppis: 50 per second at 1,730 parsecs, the same dust assumed
    rate = 50 * (1730 / d) ** 2
    print('V598 Puppis at %d parsecs: %.1f per second, %.0f X-rays in the pass of 2008, %.1f times our limit' % (d, rate, rate * float(p['seconds']), rate / float(p['limit_95_per_second'])))
