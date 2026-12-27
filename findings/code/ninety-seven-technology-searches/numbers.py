"""Counts and limits quoted in the entry, from the two tables beside this file. Standard Python only."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); read = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8')))
s = read('searches.csv'); t = read('limits.csv'); n = lambda o: sum(x['outcome'] == o for x in s)
print('studies %d, searches %d, checks %d' % (len(s), len(s) - n('check'), n('check')))
print('nothing found %d, cannot tell %d, of these ended before the question was put to the data %d' % (n('nothing found'), n('cannot tell'), sum(x['ended before the question was put to the data'] == 'yes' for x in s)))
for g in dict.fromkeys(x['group'] for x in s):
    h = [x['outcome'] for x in s if x['group'] == g]; print('  %-55s nothing found %d, cannot tell %d, checks %d' % (g, h.count('nothing found'), h.count('cannot tell'), h.count('check')))
why = {}
for x in s:
    if x['outcome'] == 'cannot tell': why[x['why no answer']] = why.get(x['why no answer'], 0) + 1
print('why no answer:', why)
v = sorted(int(x['fewer than 1 in (95%)']) for x in s if x['fewer than 1 in (95%)']); print('limits of the kind "fewer than 1 in N": %d, N from %s to %s' % (len(v), format(v[0], ','), format(v[-1], ',')))
S = {x['study']: x for x in s}
for x in t:
    a, b = x['fewer_than_1_in_95pct'], S[x['study']]['fewer than 1 in (95%)']; assert a == b, x['study']; assert S[x['study']]['outcome'] == 'nothing found'
    print('%s  %-55s %12s  %s' % (x['study'], x['looked_for'], format(int(x['tested']), ','), 'fewer than 1 in ' + format(int(a), ',') if a else 'none'))
    print('        weakest sign: %s\n        not covered: %s' % (x['weakest_sign'], x['not_covered']))
