"""Counts every number of the entry that comes from the tables beside this file. Python 3, nothing else."""
import csv, os
from collections import Counter
median = lambda v: (sorted(v)[len(v) // 2] + sorted(v)[(len(v) - 1) // 2]) / 2      # not from the module statistics: Python would load this file instead of its own module numbers
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
R = rd('corrected.csv')
for t in ('Hamburg large Schmidt', 'Hamburg small Schmidt at Boyden', 'Potsdam Ross', ''):
    G = [r for r in R if t in r['telescope']]
    d = [abs(float(r['corrected_jd']) - float(r['recorded_jd'])) * 24 for r in G]
    n = lambda k: sum(r[k] == '1' for r in G)
    print('%-31s exposures %3d, plates %3d, impossible as recorded %3d, fit the night as recorded %3d, corrected %3d, middle error %.2f h, second clock agrees %d' % (
        t or 'together', len(G), len({(r['archive_id'], r['plate_number']) for r in G}), n('impossible_as_recorded'), n('fits_as_recorded'), n('fits_corrected'), median(d), sum(r['status'] == 'C' for r in G)))
for a, n in (('102', 'Hamburg'), ('5', 'Potsdam')):
    print('left out,', n, dict(Counter(r['what_the_envelope_says'] for r in rd('left_out.csv') if r['archive_id'] == a)))
K = rd('archives_checked.csv')
print('whole archive: judged', sum(int(k['exposures_judged']) for k in K), 'impossible', sum(int(k['impossible_as_recorded']) for k in K), 'still impossible', sum(int(k['still_impossible_after_all_known_corrections']) for k in K), 'rows of still_impossible.csv', len(rd('still_impossible.csv')))
