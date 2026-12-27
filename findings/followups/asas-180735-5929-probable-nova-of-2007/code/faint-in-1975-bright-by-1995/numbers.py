#!/usr/bin/env python3
"""Prints the numbers of the follow-up on the old photographic plates from its two tables. Standard Python."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
times = lambda m: 10 ** (0.4 * m)          # magnitudes to a factor in light
LEAST, ERRORS = 0.5, 3                     # marks fixed before the star was calibrated: at least 0.5 magnitudes and 3 errors
SAME = 0.4                                 # mark for 1995: as bright as in 2014 to 2017 if within 0.4 magnitudes
fainter = {'blue': 0, 'red': 0}
for r in rows('plates.csv'):
    m, e, lim = float(r['magnitudes_fainter_than_2014_to_2017']), float(r['error']), float(r['faintest_an_eclipse_makes_it_1_in_100'])
    if r['date'] < '1995':
        ok = m >= LEAST and m >= ERRORS * e and m > lim
        fainter[r['plate']] += ok
        word = 'fainter' if ok else 'not shown, an eclipse could do it'
    else:
        word = 'as bright as in 2014 to 2017' if abs(m) <= SAME else 'different'
    print('%s %-4s %5.2f +- %.2f magnitudes fainter = %.1f times, %4.1f errors, an eclipse makes up to %.2f: %s' % (r['date'], r['plate'], m, e, times(m), m / e, lim, word))
print('Mark "fainter before 1995" (both blue plates and at least 2 of 3 red ones):', 'passed' if fainter['blue'] == 2 and fainter['red'] >= 2 else 'missed')
COLOR = (18.63 - 18.18) - (19.79 - 18.48)  # Gaia's BP - RP, the star minus the comparison star about 9 arcseconds away
for r in rows('second_looks.csv'):
    if r['who'] == 'blind repeat':
        m = float(r['fainter'])
    else:                                  # listed difference minus the one expected from Gaia and the color term of the plate
        m = float(r['star_listed']) - float(r['neighbor_listed']) - float(r['star_minus_neighbor_in_gaia']) - float(r['color_term']) * COLOR
    print('%-12s %s %-4s %.2f magnitudes fainter' % (r['who'], r['date'], r['plate'], m))
