"""Recalculates the limits and lists the places of this entry. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def upper(k):
    """largest mean count that still gives k or fewer in 5 of 100 cases (Poisson)"""
    lo, hi = 0.0, 50.0
    for _ in range(60):
        m = (lo + hi) / 2
        p = sum(math.exp(-m) * m ** i / math.factorial(i) for i in range(k + 1))
        lo, hi = (m, hi) if p > .05 else (lo, m)
    return lo


W = {r['faintest_magnitude_that_counts']: r for r in table('watch.csv')}
r = W['21.0']
years = int(r['asteroid_years'])
print('Looked at: %d + %d = %d asteroids' % (388642, 450307, 388642 + 450307))
print('Loss would show for', r['asteroids_whose_loss_would_show'], '| watch: %.2f million asteroid-years, ends for half of them in %.0f' % (years / 1e6, float(r['watch_ends_for_half'])))
for k, name in ((1, 'the comet counts as a possible loss'), (0, 'without the comet')):
    print('  %-36s fewer than 1 in %.2f million a year (95%%)' % (name, years / upper(k) / 1e6))
print('Other limits of brightness:', '; '.join('%s: %s asteroids, %.2f million years' % (m, x['asteroids_whose_loss_would_show'], int(x['asteroid_years']) / 1e6) for m, x in W.items()))
L = [int(x['chances_missed_in_a_row_while_lost']) for x in table('once_lost.csv')]
print('Once lost asteroids: %d, all noticed: %s, chances missed %d to %d' % (len(L), min(L) >= 2, min(L), max(L)))
print('Planted losses still open at the end: 299 of 300 = %.1f%%' % (100 * 299 / 300))
print('False alarms among empty places of the last check: 0 of 28, so at most %.0f%% (95%%)' % (100 * (1 - .05 ** (1 / 28))))
print('Places of (168044) 2005 SG:')
for p in table('positions.csv'):
    h = float(p['ra_deg']) / 15
    d = float(p['dec_deg'])
    s = (h * 60 % 1) * 60
    t = (d * 60 % 1) * 60
    print('  %s UTC  %02d %02d %06.3f  +%02d %02d %05.2f  %s %s' % (p['middle_of_exposure_utc'], int(h), int(h * 60 % 60), s, int(d), int(d * 60 % 60), t, p['filter'], p['magnitude']))
