"""Recounts the numbers of this entry from sources.csv, strips.csv and the counts printed in the entry. Plain Python 3, no packages, a few seconds: python3 numbers.py"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'strips.csv')) as f:
    S = [(int(r['longitude_from']), int(r['bright_msx_sources']), int(r['not_in_akari']), float(r['faintest_checked_jy'])) for r in csv.DictReader(f)]


def cdf(k, n, p):
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(k + 1))


def solve(f):
    lo, hi = 1e-12, 1 - 1e-12
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) else (lo, m)
    return lo


def share(k, n):
    """k of n in percent, with its exact 95% range (Clopper and Pearson)"""
    low = solve(lambda p: 1 - cdf(k - 1, n, p) < .025) if k else 0
    return 100 * k / n, 100 * low, 100 * solve(lambda p: cdf(k, n, p) > .025)


def line(name, first, last):
    g = [s for s in S if first <= s[0] < last]
    n, k = sum(s[1] for s in g), sum(s[2] for s in g)
    print('%-12s %5d checked, %4d not in AKARI, %.1f%% (%.1f to %.1f%%), faintest %.1f to %.1f Jy' % ((name, n, k) + share(k, n) + (min(s[3] for s in g), max(s[3] for s in g))))


print('Strips:', len(S), '| sources checked:', sum(s[1] for s in S), '| not in AKARI:', sum(s[2] for s in S))
for a, b in ((340, 350), (350, 360), (0, 10), (10, 20), (20, 30), (70, 130), (220, 240)):
    line('%d to %d' % (a, b), a, b)
top = sorted(S, key=lambda s: -s[2])[:4]
print('Four strips with most missing sources: from', ', '.join(str(s[0]) for s in sorted(top)), '| %.0f%% of all missing' % (100 * sum(s[2] for s in top) / sum(s[2] for s in S)))
print('Missing sources of 0 to 10 degrees as a share of all 5,708 bright MSX sources there: %.1f%%' % (100 * 401 / 5708))

# the missing sources lie in patches
with open(os.path.join(HERE, 'sources.csv')) as f:
    Q = [(float(r['longitude']), float(r['latitude']), r['in_akari'] == '0') for r in csv.DictReader(f)]
count = {s[0]: [0, 0] for s in S}
for l, b, missing in Q:
    count[int(l // 10) * 10][0] += 1
    count[int(l // 10) * 10][1] += missing
print('sources.csv gives the numbers of strips.csv in all strips:', all(count[s[0]] == [s[1], s[2]] for s in S))

# nearest other checked source, within 20 degrees of the center (flat sky, good enough for less than a degree)
near = []
for l, b, missing in Q:
    x = (l + 180) % 360 - 180
    if abs(x) < 20:
        near.append((x * math.cos(math.radians(b)), b, missing))
near.sort()
beside = {True: [0, 0], False: [0, 0]}
for i, (x, y, missing) in enumerate(near):
    best, other = 1e9, None
    for step in (1, -1):
        j = i + step
        while 0 <= j < len(near) and (near[j][0] - x) ** 2 < best:
            d = (near[j][0] - x) ** 2 + (near[j][1] - y) ** 2
            if d < best:
                best, other = d, near[j][2]
            j += step
    beside[missing][0] += 1
    beside[missing][1] += other
print('Nearest other checked source is missing too: beside a missing source %.0f%% of %d, beside a listed one %.0f%% of %d' % tuple(v for m in (True, False) for v in (100 * beside[m][1] / beside[m][0], beside[m][0])))

# the ranges once more, with whole patches of 2 by 2 degrees drawn by lot instead of single sources
random.seed(1)
for first, last in ((340, 350), (350, 360), (0, 10), (10, 20), (20, 30), (70, 130)):
    cells = {}
    for l, b, missing in Q:
        if first <= l < last:
            c = cells.setdefault((l // 2, b // 2), [0, 0])
            c[0] += 1
            c[1] += missing
    cells, shares = list(cells.values()), []
    for _ in range(40000):
        d = random.choices(cells, k=len(cells))
        shares.append(100 * sum(c[1] for c in d) / sum(c[0] for c in d))
    shares.sort()
    print('%-12s %3d patches, 95%% range %.1f to %.1f%%' % ('%d to %d' % (first, last), len(cells), shares[999], shares[-1000]))

# second step: WISE. 13 of the 1,007 are not in its lists, 5 of 944 steady sources aren't either
gone, all_, false, steady = 13, 1007, 5, 944
print('In WISE: %d of %d = %.1f%%' % (all_ - gone, all_, 100 * (all_ - gone) / all_))
s = share(false, steady)
print('Steady sources wrongly called gone: %.1f%% -> %.0f of %d (%.0f to %.0f)' % (s[0], all_ * s[0] / 100, all_, all_ * s[1] / 100, all_ * s[2] / 100))
t, c = gone + false, lambda n, k: math.comb(n, k)
print('Chance of %d or more if the missing ones were no different: %.3f (one-sided)' % (gone, sum(c(all_, i) * c(steady, t - i) for i in range(gone, t + 1)) / c(all_ + steady, t)))
