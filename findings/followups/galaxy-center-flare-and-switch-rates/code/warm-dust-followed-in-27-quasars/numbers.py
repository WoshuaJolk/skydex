#!/usr/bin/env python3
"""Prints the numbers of the follow-up from quasars.csv. Python 3, nothing to install.

quasars.csv, 532 quasars: group; line = what H beta did; change_at_4.6_um = magnitudes brighter (+) or fainter (-)
than in 2010 and early 2011, within 400 days after the new spectrum; change_toward_line = the same with the drift of
steady quasars taken off, counted as plus where the infrared light went the way of the line, limited to 1. A steady
quasar takes the direction of the one it is set beside. repeat_1 and repeat_2 = the two blind repeats.
Empty = not measured. years.csv = the graph, mean of each group in magnitudes against 2010."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(here, 'quasars.csv'), encoding='utf-8')))
mean = lambda v: sum(v) / len(v)


def values(groups, column='change_toward_line'):
    return [max(-1.0, min(1.0, float(r[column]))) for r in ROWS if r['group'] in groups and r[column]]


def error(a, b):
    """One error of the difference of the two means. For our 31 this gives 0.054. The study drew the quasars anew
    10,000 times instead and got 0.055, which the text rounds to 0.06."""
    var = lambda v: mean([(x - mean(v)) ** 2 for x in v])
    return (var(a) / len(a) + var(b) / len(b)) ** 0.5


def line(label, groups, column='change_toward_line', beside=None):
    a, b = values(groups, column), values(beside or ['steady, beside ' + g for g in groups], column)
    n = mean(a) - mean(b)
    print(f'{label}: {len(a)} quasars, {n:.2f} +- {error(a, b):.3f} magnitudes beyond {len(b)} steady ones = {10 ** (0.4 * n):.1f} times; '
          f'the way of the line: {sum(x > 0 for x in a)} of {len(a)}, steady ones {sum(x > 0 for x in b)} of {len(b)}')


PUBLISHED = ['published, first half', 'published, second half']
line('Our 31', ['our 31'])
line('Published by the DESI team', PUBLISHED)
line('Nearer ones', ['nearer'])
# Not in the text: 25 more switched by our rule, but were not sure enough to count. With directions given to all steady
# quasars by lot the study has 0.32 +- 0.06 for them.
line('Switched, but not counted', ['not counted'], beside=sorted({r['group'] for r in ROWS if r['group'].startswith('steady')}))
line('Known answer, second half of the published ones', PUBLISHED[1:])
line('Our 31, first blind repeat', ['our 31'], 'repeat_1')
line('Our 31, second blind repeat', ['our 31'], 'repeat_2')

LIMIT = 0.42  # set by the steady quasars beside the published ones, before our 31 were opened
other = values(['steady, beside our 31', 'steady, beside nearer'])
print(f'Beyond {LIMIT} magnitudes: {sum(x > LIMIT for x in values(["our 31"]))} of our 27; of {len(other)} other steady ones '
      f'{sum(x > LIMIT for x in other)} in the given direction and {sum(x < -LIMIT for x in other)} the other way')
steady = values(['steady, beside our 31'])
print(f'If five of the 27 were steady quasars, all 27 would go the right way in {100 * mean([x > 0 for x in steady]) ** 5:.0f} of 100 cases')
