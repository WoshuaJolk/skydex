"""Recalculates the main numbers of this entry from colors.csv. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'colors.csv')) as f:
    R = list(csv.DictReader(f))

print('band          month     lost         light left')
for r in R:
    d = float(r['magnitudes_lost'])
    if r['faint_magnitude'] and r['normal_magnitude']:
        assert abs(float(r['faint_magnitude']) - float(r['normal_magnitude']) - d) < .006, r['band']
    print('%-13s %-10s %.2f +- %s  %4.1f%%' % (r['band'], r['when'], d, r['error'], 100 * 10 ** (-.4 * d)))


def lost(band, when=''):
    r = [r for r in R if r['band'] == band and r['when'].startswith(when)][0]
    return float(r['magnitudes_lost']), float(r['error'])


def ratio(a, b):
    return '%.2f +- %.2f' % (a[0] / b[0], a[0] / b[0] * math.hypot(a[1] / a[0], b[1] / b[0]))


print('Loss at 3.4 against 0.96 micron, autumn 2010:', ratio(lost('WISE W1', '2010-10'), lost('Pan-STARRS y')), '(ordinary dust: at most 0.2)')
print('Loss at 2.16 against 0.75 micron, June 2010:', ratio(lost('UKIDSS K'), lost('Pan-STARRS i')), '(ordinary dust: at most 0.2)')
print('Heat seen against light missing: %.1f%% (limit 10%%)' % (100 * 1.7e-14 / 5.8e-13))
for n, name in ((58718, 'all'), (11281, 'periods of 180 to 260 days')):
    print('No other star among %d (%s), 92%% of planted dimmings found: fewer than 1 in %d (95%%)' % (n, name, -.92 * n / math.log(.05)))
