#!/usr/bin/env python3
"""Table, checks and counts of the follow-up, from regions.csv and too-bright.csv. Python 3, nothing to install.

It does not measure the stars again. An offset q in magnitudes (plus: too faint) means that 1 - 10^(-0.4 q) of the light
is missing. Rule of both checks: the lack is "gone" if less than half of the first offset is left."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(here, name), encoding='utf-8')))
missing = lambda q: 100 * (1 - 10 ** (-0.4 * q))

gone = {'no map': 0, 'second map': 0}
shrinks = []
for r in read('regions.csv'):
    q, second, free, error = (float(r[k]) for k in ('first_map_all', 'second_map_all', 'no_map_yellow_orange', 'no_map_error'))
    gone['no map'] += free < q / 2
    gone['second map'] += second < q / 2
    if second >= q / 2:
        shrinks.append(100 * (1 - second / q))
    print(f"{r['toward']:10} {r['radius_pc']} pc: first map {missing(q):.1f}%, second map {missing(second):.1f}%, "
          f"without a map {missing(free):+.1f}% +- {0.921 * error * (100 - missing(free)):.1f}; "
          f"the same yellow and orange stars with the first map {missing(float(r['first_map_yellow_orange'])):.1f}%")
print('gone (less than half left):', ', '.join(f'{n} of 7 with {k}' for k, n in gone.items()))
print(f'in the others the second map shrinks the lack by {min(shrinks):.0f} to {max(shrinks):.0f}%')

bright = read('too-bright.csv')
others = [float(r['dust_in_front']) for r in bright if r['known_as'] != 'Praesepe']
print(f"too bright by as much: {len(bright)} regions at {len({r['place'] for r in bright})} places, {len(bright) - len(others)} of them Praesepe; "
      f"the other {len(others)} have {min(others)} to {max(others)} magnitudes of dust in front")
