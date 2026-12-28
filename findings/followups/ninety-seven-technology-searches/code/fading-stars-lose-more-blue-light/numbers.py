#!/usr/bin/env python3
"""Counts, comparison with the control and limits of the follow-up, from stars.csv. Python 3, nothing to install.

It does not measure the light curves again. chance_planted_... is each star's own chance that we would have recognized
plates around it (40 planted changes a star). The limit is the number of shells that could still be there at 95%
(3.0 if no star is left unexplained, 4.74 for one, 6.30 for two, 7.75 for three, 9.15 for four) divided by the sum of
these chances. Stars that changed by less than 0.08 magnitudes in Gaia's years don't count for it."""
import csv, os
from math import comb
here = os.path.dirname(os.path.abspath(__file__))
stars = list(csv.DictReader(open(os.path.join(here, 'stars.csv'), encoding='utf-8')))
number = lambda row, column: float(row[column] or 0)
groups = {side: [r for r in stars if r['side'] == side] for side in ('fading', 'brightening')}
judged, even = {}, {}
for side, rows in groups.items():
    words = {}
    for r in rows:
        words[r['word']] = words.get(r['word'], 0) + 1
    judged[side], even[side] = len(rows) - words['cannot tell'], words['like plates']
    print(f'{side}: {len(rows)} stars, {judged[side]} judged;', ', '.join(f'{w} {n}' for w, n in sorted(words.items())))
    print(f"  smallest color number of a star called 'not even': {min(number(r, 'c') for r in rows if r['word'] == 'not even'):.2f}")

fading = groups['fading']
missing = [r for r in fading if r['why'] == 'no light curve']
small = [r for r in fading if r['slow_change_G'] and number(r, 'slow_change_G') < 0.08]
print(f"fading stars not judged: {len(missing)} without a light curve, {len(small)} changed too little, "
      f"{len(fading) - judged['fading'] - len(missing) - len(small)} with errors too large")

a, b, n, m = even['fading'], even['brightening'], judged['fading'], judged['brightening']
chance = sum(comb(n, k) * comb(m, a + b - k) for k in range(a, a + b + 1)) / comb(n + m, a + b)
print(f'like plates: {a} of {n} fading, {b} of {m} brightening; chance of that many or more among the fading ones {chance:.2f}')

still_open = [r for r in fading if 'shell' in r['word_S-0073'] or r['word_S-0073'] == 'none of these']
count = lambda word: sum(r['word'] == word for r in still_open)
print(f"open in the infrared search: {len(still_open)}; now not even {count('not even')}, like plates {count('like plates')}, cannot tell {count('cannot tell')}")

counted = [r for r in fading if r not in small]
alone, on_top = (sum(number(r, 'chance_planted_' + k) for r in counted) for k in ('alone', 'on_top'))
print(f'sum of chances: {alone:.1f} if plates make the whole change, {on_top:.1f} on top of the own change')
for left, what in ((4.744, 'the open star'), (6.296, 'also the double star'), (7.754, 'the open star and two with hotter plates'), (9.154, 'all four')):
    print(f'  unexplained: {what}: fewer than {100 * left / alone:.1f} in 100 alone, {100 * left / on_top:.1f} in 100 on top')
