#!/usr/bin/env python3
"""Shares, agreement with the dust and controls of the follow-up, from quasars.csv. Python 3, nothing to install.

It does not measure the spectra or the infrared light again. Changes are in magnitudes, plus means brighter; a factor of
two is 0.7526. A line counts as halved or doubled if it changed by more than that both as measured and scaled by the
sharp lines: the column change_smaller_of_both holds the smaller of the two. The list gives the strength of the hump
rounded to 0.1, so up to eight quasars fall into a neighboring step here and the shares by strength differ a little from
the page."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, 'quasars.csv'), encoding='utf-8')))
OURS, SECOND, TWOFOLD, DUST = 'change_smaller_of_both', 'second_program_smaller_of_both', 0.7526, 0.5
value = lambda r, k: float(r[k])
have = lambda some, k: [r for r in some if r[k]]
twofold = lambda some, k: [r for r in have(some, k) if abs(value(r, k)) > TWOFOLD]
share = lambda some, k: f'{len(twofold(some, k))} of {len(have(some, k))} = {100 * len(twofold(some, k)) / len(have(some, k)):.1f} in 100'

def ranks(v):
    order, out, i = sorted(range(len(v)), key=v.__getitem__), [0.0] * len(v), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in order[i:j + 1]:
            out[k] = (i + j) / 2
        i = j + 1
    return out

def correlation(some, a, b):
    x, y = ranks([value(r, a) for r in some]), ranks([value(r, b) for r in some])
    m, n = sum(x) / len(x), sum(y) / len(y)
    return sum((p - m) * (q - n) for p, q in zip(x, y)) / (sum((p - m) ** 2 for p in x) * sum((q - n) ** 2 for q in y)) ** 0.5

print(f'halved or doubled: our program {share(rows, OURS)}, second program {share(rows, SECOND)}')
for low, high in ((6, 8), (8, 10), (10, 15), (15, 99)):
    step = [r for r in rows if low <= value(r, 'strength') < high]
    print(f'  hump at {low} to {high} errors: {len(step)} quasars, ours {share(step, OURS)}, second {share(step, SECOND)}')
a, b = ({r['number'] for r in twofold(have(rows, SECOND), k)} for k in (OURS, SECOND))
print(f'  by both {len(a & b)}, by at least one {len(a | b)}')
for name, k in (('ours', OURS), ('second', SECOND)):
    up = sum(value(r, k) > 0 for r in twofold(rows, k))
    print(f'  {name}: {up} doubled, {len(twofold(rows, k)) - up} fell below half')

dust = [r for r in rows if r['dust_state'] == 'counted']
big = twofold(dust, OURS)
same = sum(value(r, 'dust_change') * value(r, OURS) > 0 for r in big)
print(f'dust: {len(dust)} quasars; the same way in {same} of the {len(big)} that halved or doubled')
print(f"  rank correlation with the line {correlation(dust, 'dust_change', 'change_scaled'):.2f}, "
      f"with sulfur against oxygen {correlation(have(dust, 'sulfur_against_oxygen'), 'dust_change', 'sulfur_against_oxygen'):.2f}")
changed = [r for r in dust if abs(value(r, 'dust_change')) > DUST]
others = [r for r in dust if abs(value(r, 'dust_change')) <= DUST]
for name, k in (('second program', SECOND), ('our program', OURS)):
    print(f'  infrared light changed by more than 1.6 times: {share(changed, k)} halved or doubled; others {share(others, k)} ({name})')
