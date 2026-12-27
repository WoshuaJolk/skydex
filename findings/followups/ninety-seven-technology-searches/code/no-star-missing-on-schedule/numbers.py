#!/usr/bin/env python3
"""Works out the limits of the follow-up from its counts. Python 3, nothing to install.

It does not repeat the search: the shares of invented shells found (shells.csv) come from our simulation, and the counts
below from our run on Gaia's tables. With no star left, 95% sure means: fewer than 3.0 shells would have been found."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(here, name), encoding='utf-8')))
PAIRS, SIDES, WEIGHTED = 137696, 169655, 91160   # a side counts 1 where we know that it is the front, else one half
NONE_LEFT = 3.0

unknown = 2 * (SIDES - WEIGHTED)
print(f'{PAIRS:,} pairs, {SIDES:,} sides of orbits: {SIDES - unknown:,} known to be the front, {unknown:,} not known; together they count as {WEIGHTED:,}')
for row in read('shells.csv'):
    orbits, found = float(row['share_of_orbits_counted']), float(row['share_found'])
    print(f"{row['shells']}: {100 * found:.0f} of 100 found, fewer than 1 in {WEIGHTED * orbits * found / NONE_LEFT:,.0f}")
for wrong in (3, 5):
    share = 0.42 * (22 - wrong) / 22
    print(f'if {wrong} of 22 orbits give a wrong date: {100 * share:.0f} of 100 found, fewer than 1 in {WEIGHTED * share / NONE_LEFT:,.0f}')

sides = read('sides.csv')
total = lambda column: sum(int(row[column]) for row in sides)
right, early, late = total('called'), total('called_quarter_round_later'), total('called_three_quarters_later')
none = sum(row['empty_periods_with_two_or_more_looks'] == '0' for row in sides)
print(f'light curves: {len(sides)} sides, {none} without an empty period; picked on the right dates {right}, on wrong dates {early} and {late}')
# the pairs were chosen for their true dates, so chance alone picks 1.4 times as often there as on one set of wrong dates
p, n = 1.4 / 3.4, right + early + late
print(f'chance of at least {right} of these {n} on the right dates: {1 - (1 - p) ** n:.2f}')
