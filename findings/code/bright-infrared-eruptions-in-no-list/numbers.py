"""Recalculates the share and the rate of this entry. Plain Python 3, no packages: python3 numbers.py
The ranges come from 200,000 random tries, as in the study. The last digit can change with the version of Python."""
import csv, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
g = random.Random(1)
M = 200000


def three(z):
    z = sorted(z)
    return z[M // 2], z[int(.025 * M)], z[int(.975 * M)]


def share(k, n):
    """k of n with its exact 95% range (Clopper and Pearson)"""
    lo = three([g.betavariate(k, n - k + 1) for _ in range(M)])[1]
    hi = three([g.betavariate(k + 1, n - k) for _ in range(M)])[2]
    return '%d of %d: %.0f%%, range %.0f to %.0f%%' % (k, n, 100 * k / n, 100 * lo, 100 * hi)


def beta(k, n):
    return g.betavariate(k + .5, n - k + .5)


def corrected(unlisted):
    """7 of 8 stars of an earlier search came out again; the reader took 0 of 20 empty places for an eruption"""
    return '%.0f (range %.0f to %.0f)' % three([g.gammavariate(unlisted + .5, 1) * (1 - beta(0, 20)) / beta(7, 8) for _ in range(M)])


def rate(n, kept=50, of=93):
    """eruptions a year: the exact rule keeps 50 of 93 known novae, the quick rule finds 189 of 200 tries, 10.6 years"""
    return '%.1f a year (range %.1f to %.1f)' % three([g.gammavariate(n + .5, 1) * (1 - beta(0, 20)) / (beta(kept, of) * beta(189, 200)) / 10.6 for _ in range(M)])


if __name__ == '__main__':
    print('In no list, as counted              ', share(11, 35))
    print('  if J1732-3326 counts as unlisted  ', share(12, 35))
    print('  with stars seen half a year before', share(14, 41))
    print('Corrected for missed and false ones: 11 become', corrected(11), '| 14 become', corrected(14))
    print('All 35:', '%.1f a year as counted;' % (35 / 10.6), 'corrected', rate(35))
    print('  with the share for novae that WISE saw above magnitude 8 (47 of 55):', rate(35, 47, 55))
    S = list(csv.DictReader(open(os.path.join(HERE, 'stars.csv'))))
    print('stars.csv:', len(S), 'stars, in no list that we found:', sum(r['listed_by'] == 'nobody that we found' for r in S))
    print('listed.csv:', len(list(csv.DictReader(open(os.path.join(HERE, 'listed.csv'))))), 'listed ones')
