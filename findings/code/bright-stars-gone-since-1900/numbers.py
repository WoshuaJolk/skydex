"""Recalculates the counts and limits of this entry. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    return list(csv.DictReader(open(os.path.join(HERE, name))))


def count(rows, column):
    z = {}
    for r in rows:
        z[r[column]] = z.get(r[column], 0) + 1
    return z


def at_most(k, level=.95):
    """the largest expected number that still gives k or fewer in 5 of 100 tries (Poisson)"""
    lo, hi = 0., 50.
    for _ in range(80):
        m = (lo + hi) / 2
        p = sum(math.exp(-m) * m ** j / math.factorial(j) for j in range(k + 1))
        lo, hi = (m, hi) if p > 1 - level else (lo, m)
    return lo


if __name__ == '__main__':
    entries = 856013
    print('1. The limit, if none of the 76 open entries is a star that went out')
    keep = entries * (1 - .008) * (1 - .05)
    print('   %d entries, less 0.8%% hidden by a chance star and 5%% whose plates disagree: %.0f' % (entries, keep))
    print('   two gone (one of them a supernova), at most %.2f expected: fewer than 1 in %s' % (at_most(2), format(int(keep / at_most(2) / 1000) * 1000, ',')))
    print('   one gone without a supernova, also less 1.4%% explained by chance: fewer than 1 in %s' % format(int(keep * (1 - .014) / at_most(1) / 1000) * 1000, ','))
    print('2. From 242 to 76')
    print('   242 - 78 without a cause - 1 light that did not last + 2 (alpha Centauri) + 1 (SAO 244567) = %d explained, %d open' % (242 - 78 - 1 + 2 + 1, 242 - (242 - 78 - 1 + 2 + 1)))
    E = table('explained.csv')
    print('   explained.csv, %d of them:' % len(E), count(E, 'word'))
    print('3. Wrong digits')
    W = table('wrong-digits.csv')
    print('   %d rows, by chance about %.0f of them' % (len(W), sum(float(r['chance']) for r in W) / 100))
    print('   date (o other, m mean of several, n no entry of its own):', count(W, 'date'))
    print('   steps:', dict(sorted(count(W, 'step').items(), key=lambda x: int(x[0]))))
    print('4. Known stars caught by the old plates')
    print('  ', count(table('caught-in-eruption.csv'), 'word'))
