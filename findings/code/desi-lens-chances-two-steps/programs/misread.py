"""How often does Haden Wasserbaech's test flag candidates with and without a measured star speed?

Get the table first: rows.csv of https://skydex.org/desi-single-fiber-lens-list-audit (license CC BY 4.0), here
https://github.com/macrogrants/skydex/blob/66c880d468a36971f9c8b56b5a09c76631280ff7/findings/code/desi-single-fiber-lens-list-audit/rows.csv
python3 misread.py rows.csv

Only the rows that Wasserbaech's rule was not built on ("unseen"). Flagged: the public spectrum fits another reading
better than the published pair of galaxies. Some of these may still be lenses. Not planned: counted after the fact.
Writes data/misread.txt and data/misread.csv (the 245 rows with a printed chance above 0.9).
"""
import csv
import sys
from collections import Counter
from scipy.stats import beta
from lens import DATA

theirs = [r for r in csv.DictReader(open(sys.argv[1])) if r['sample'] == 'unseen']
ours = {}
for r in csv.DictReader(open(DATA / 'candidates.csv')):
    ours.setdefault(r['desi_target_id'], []).append(r)
log = open(DATA / 'misread.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


def speed(r):
    return next((x['speed_km_s'] for x in ours[r['targetid']] if x['speed_km_s']), '')


def share(k, n):
    """k of n, with the 95 percent range from counting alone"""
    return '%3d of %3d (%.0f percent, %.0f to %.0f)' % (k, n, 100 * k / n, 100 * beta.ppf(0.025, k, n - k + 1), 100 * beta.ppf(0.975, k + 1, n - k))


say("Flagged by Haden Wasserbaech's tests, https://skydex.org/desi-single-fiber-lens-list-audit")
high = [r for r in theirs if float(r['p_lens']) > 0.9]
low = [r for r in theirs if float(r['p_lens']) <= 0.9]
for name, rows, tests in (('printed chance above 0.9', high, ('rule', 'second')), ('printed chance 0.9 or below', low, ('rule',))):
    for test in tests:
        say('\n%s, %s' % (name, {'rule': 'first test', 'second': 'second test'}[test]))
        say('  all                       ' + share(sum(r[test] != 'none' for r in rows), len(rows)))
        for label, part in (('without a measured speed', [r for r in rows if not speed(r)]), ('with a measured speed', [r for r in rows if speed(r)])):
            kinds = Counter(r[test] for r in part if r[test] != 'none')
            say('  %-24s  %s: %s' % (label, share(sum(kinds.values()), len(part)), ', '.join('%s %d' % k for k in kinds.most_common())))
say('\nflagged by both tests, above 0.9: %d' % sum(r['rule'] != 'none' and r['second'] != 'none' for r in high))
top = [v[0] for v in ours.values() if float(v[0]['chance_listed']) > 0.9]          # 21 galaxies are listed twice: the first row counts
say('Whole list, printed chance above 0.9, each galaxy once: %d of %d have no measured speed' % (sum(not r['speed_km_s'] for r in top), len(top)))
with open(DATA / 'misread.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['name', 'desi_target_id', 'chance_listed', 'speed_km_s', 'first_test', 'second_test'])
    for r in high:
        w.writerow([r['name'], r['targetid'], ours[r['targetid']][0]['chance_listed'], speed(r), r['rule'], r['second']])
