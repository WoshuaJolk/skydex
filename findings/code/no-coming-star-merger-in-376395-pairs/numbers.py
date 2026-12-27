"""Recalculates the counts and limits of this entry from the tables beside it. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


C = table('counts.csv')
n = [int(r['pairs_searched']) for r in C]
print('Searched and counted: %d + %d = %d pairs; on the list only later: %d' % (n[0], n[1], n[0] + n[1], n[2]))
for r in C:
    print('  %-22s too little light: %d (%.0f%%)' % (r['group'], int(r['too_little_light']), 100 * int(r['too_little_light']) / int(r['pairs_searched'])))
print('Passed the first rule: shrinking', [int(r['passed_shrinking']) for r in C], '| growing', [int(r['passed_growing']) for r in C])
s, g = (sum(int(r[k]) for r in C) for k in ('even_change_shrinking', 'even_change_growing'))
print('Fast but even change: %d pairs, %d shrink, %d grow' % (s + g, s, g))

P = table('planted.csv')
for since, size in (('2001', n[0]), ('2010', n[1])):
    q = [r for r in P if r['light_since'] == since]
    m = int(q[0]['practice_pairs'])
    first = [int(r['found']) for r in q if int(r['planted_merger']) <= 2047]
    both = [int(r['found_and_past_odd_even_check']) for r in q]
    share = sum(both) / len(both) / m
    print('Light since %s: planted mergers of 2032 to 2047 found %.0f%%; found and past the check, 2032 to %s: %.0f%%' % (since, 100 * sum(first) / len(first) / m, q[-1]['planted_merger'], 100 * share),
          '| none seen, so fewer than %.1f of %d (95%%)' % (-math.log(.05) / share, size))

K = table('candidates.csv')
G = table('growing_pairs.csv')
TEN = '139622 154749 169991 218355 272254 288979 299145 339765 344477 347999'.split()
no = "not on V1309 Scorpii's way"
for name, x in (('Candidates', K), ('  the ten chosen beforehand', [r for r in K if r['pair'] in TEN]), ('Growing pairs, sign turned', G)):
    print('%s: %d, yes %d, not on its way %d, cannot tell %d' % (name, len(x), sum(r['answer'].startswith('yes') for r in x), sum(r['answer'] == no for r in x), sum(r['answer'] == 'cannot tell' for r in x)))
for name, x in (('candidates', K), ('growing pairs', G)):
    calm = [r for r in x if r['extra_scatter_orbits'] not in ('', '-', 'nan') and float(r['extra_scatter_orbits']) <= .01 and r['growth_days_per_year2'] not in ('', '-', 'nan')]
    slow = sum(float(r['growth_days_per_year2']) < -3 * float(r['error_growth']) for r in calm)
    print('Calm clocks among the %s: %d, change slows down by more than 3 errors in %d' % (name, len(calm), slow))
for p in ('299145', '161150'):
    r = [r for r in K if r['pair'] == p][0]
    x, e, v, w = (float(r[k]) for k in ('growth_days_per_year2', 'error_growth', 'growth_by_V1309_way', 'growth_by_theory'))
    print('OGLE-BLG-ECL-%s: loses %.1f seconds a year; growth %.1f errors, %.1f times V1309 Scorpii\'s way, %.1f times the theory formula, off the way by %.1f errors'
          % (p, float(r['shrink_days_per_year']) * 86400, x / e, x / v, x / w, abs(v - x) / e))
