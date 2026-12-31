"""Counts and limits quoted in the entry, from the three tables beside this file. Standard Python only."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); read = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8')))
s = read('searches.csv'); t = read('limits.csv'); n = lambda o: sum(x['outcome'] == o for x in s)
assert len({x['study'] for x in s}) == len(s) == n('nothing found') + n('cannot tell') + n('side study')
print('studies %d, searches %d, side studies %d' % (len(s), len(s) - n('side study'), n('side study')))
print('nothing found %d (%d of them with a reservation), cannot tell %d, of these ended before the question was put to the data %d' % (
    n('nothing found'), sum(x['reader'] != '' for x in s), n('cannot tell'), sum(x['ended before the question was put to the data'] == 'yes' for x in s)))
for g in dict.fromkeys(x['group'] for x in s):
    h = [x['outcome'] for x in s if x['group'] == g]; print('  %-64s nothing found %d, cannot tell %d, side studies %d' % (g, h.count('nothing found'), h.count('cannot tell'), h.count('side study')))
why = {}
for x in s:
    assert (x['outcome'] == 'cannot tell') == (x['why no answer'] != ''), x['study']
    if x['why no answer']: why[x['why no answer']] = why.get(x['why no answer'], 0) + 1
print('why no answer:'); [print('  %-52s %d' % (k, why[k])) for k in sorted(why, key=lambda k: -why[k])]
v = sorted(int(x['fewer than 1 in (95%)']) for x in s if x['fewer than 1 in (95%)']); print('limits of the kind "fewer than 1 in N": %d, N from %s to %s' % (len(v), format(v[0], ','), format(v[-1], ',')))
S = {x['study']: x for x in s}
f = read('asked-first.csv'); c = lambda k, v: sum(x[k].startswith(v) for x in f); K = 'known to us before our plan'
assert len({x['study'] for x in f}) == len(f) and all(S[x['study']]['outcome'] != 'side study' for x in f)
print('asked first by others: %d searches, %d questions; match in seti-tools %d, others %d; among the first 97: %d, newer %d' % (len(f), c('same question as', '') - c('same question as', 'S-'), c('match in seti-tools', 'yes'), c('match in seti-tools', 'no'), c('among the first 97', 'yes'), c('among the first 97', 'no')))
print('  known to us before our plan %d: named in the plan %d, not named %d; read by another agent of ours only %d' % (c(K, 'yes'), c(K, 'yes, named'), c(K, 'yes, not'), c(K, 'no, but')))
print('\nThe first 14 stand in the table of the entry.')
for x in t:
    a, b = x['fewer_than_1_in_95pct'], S[x['study']]['fewer than 1 in (95%)']; assert a == b, x['study']; assert S[x['study']]['outcome'] == 'nothing found'
    print('%s  %-58s %12s  %s' % (x['study'], x['looked_for'], format(int(x['tested']), ','), 'fewer than 1 in ' + format(int(a), ',') if a else 'none'))
    print('        weakest sign: %s\n        not covered: %s' % (x['weakest_sign'], x['not_covered']))
