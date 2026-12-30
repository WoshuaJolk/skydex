"""Counts every number of this follow-up again from the attached tables. Plain Python 3, no packages, a second.

    python3 recount.py

The middle of each line is taken from novae.csv here. fit.py works it out again from the single light values.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ATOMS = [('aluminum that has lost eight', 4.4794), ('magnesium that has lost three', 4.4859),
         ('carbon', 4.4983), ('magnesium that has lost one', 4.524)]     # on SPHEREx's own scale
ALUMINUM, MAGNESIUM = ATOMS[0][1], ATOMS[1][1]


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name), encoding='utf-8')))


def up(x):
    """Four digits, a half rounded up, as on the page."""
    return '%.4f' % (math.floor(x * 1e4 + 0.5 + 1e-6) / 1e4)


def together(values):
    """The rule fixed before the opening: 0.0015 for each nova's own motion, 0.0007 for scale and dust."""
    w = [1 / (e * e + 0.0015 ** 2) for _, e in values]
    m = sum(a * x for a, (x, _) in zip(w, values)) / sum(w)
    scatter = sum(a * (x - m) ** 2 for a, (x, _) in zip(w, values)) / max(len(values) - 1, 1)
    return m, math.hypot(sum(w) ** -0.5 * max(1, math.sqrt(scatter)), 0.0007)


def fits_better(r):
    """How much worse aluminum fits than magnesium. Minus: aluminum fits better."""
    return float(r['misfit_worse_if_aluminum']) - float(r['misfit_worse_if_magnesium'])


def word(r):
    d = fits_better(r)
    return 'magnesium' if d >= 9 else 'aluminum' if d <= -9 else "can't tell"


def tally(rows):
    words = [word(r) for r in rows]
    return ', '.join('%s %d' % (k, words.count(k)) for k in ('magnesium', 'aluminum', "can't tell"))


def tell(title, values):
    m, e = together(values)
    print('%-44s %d novae  %.4f +- %.4f   from aluminum %.1f errors, from magnesium %.1f' % (
        title, len(values), m, e, (m - ALUMINUM) / e, abs(MAGNESIUM - m) / e))
    return m, e


table = read('novae.csv')
novae = [r for r in table if r['counts'] == 'yes']
first = [(float(r['middle_micrometers']), float(r['error'])) for r in novae]
second = [(float(r['nameless_middle']), float(r['nameless_error'])) for r in novae]

print('THE EIGHT NOVAE (%d have a strong line, %d count)' % (len(table), len(novae)))
for r in novae:
    d = fits_better(r)
    print('  %-10s days %-13s %2s pictures  %s +- %s   %-9s fits better by %4.1f   %-10s   without names %s +- %s' % (
        r['nova'], r['days_after_eruption'], r['pictures'], up(float(r['middle_micrometers'])), up(float(r['error'])),
        'magnesium' if d > 0 else 'aluminum', abs(d), word(r), up(float(r['nameless_middle'])), up(float(r['nameless_error']))))
print('  words:', tally(novae))

print('\nALL TOGETHER')
m, e = tell('first measurement', first)
for name, place in ATOMS:
    print('    %-32s %.4f   %4.1f errors away' % (name, place, abs(place - m) / e))
print('    inside the window for magnesium, 4.4835 to 4.4875:', 4.4835 <= m <= 4.4875)
print('    at least 5 errors from aluminum:', (m - ALUMINUM) / e >= 5)
tell('measured again without names', second)
tell('  without the two it called too uncertain', [v for r, v in zip(novae, second) if r['nova'] not in ('FM Cir', 'V691 Ser')])
earlier = ('V7992 Sgr', 'V691 Ser', 'V1724 Sco', 'V1725 Sco', 'V5856 Sgr')
tell('without the five of an earlier search', [v for r, v in zip(novae, first) if r['nova'] not in earlier])
far = [together([v for i, v in enumerate(first) if i != k]) for k in range(len(first))]
far = [(x - ALUMINUM) / y for x, y in far]
print('    any one nova left out: %.1f to %.1f errors from aluminum' % (min(far), max(far)))

print('\nCONTROLS')
nebulae = [r for r in read('nebulae.csv') if r['counts'] == 'yes']
print('  %d nebulae, mean %.4f (expected %.4f): %s' % (
    len(nebulae), sum(float(r['middle_micrometers']) for r in nebulae) / len(nebulae), MAGNESIUM, tally(nebulae)))
answers = read('nameless-answers.csv')
for what in ('nebula', 'made-up aluminum line'):
    rows = [r for r in answers if r['what'] == what]
    line = '  without names, %d x %s: mean %.4f' % (len(rows), what, sum(float(r['middle']) for r in rows) / len(rows))
    if what != 'nebula':
        line += ' (true mean %.4f)' % (sum(float(r['true_middle_if_made_up']) for r in rows) / len(rows))
    print(line)
print('  called too uncertain by the second agent:', ', '.join(r['name'] for r in answers if r['what'] == 'nova' and r['poor'] == 'yes'))

print("\nALUMINUM'S SECOND LINE, 2.045 micrometers, as a share of the energy at 4.49")
wide_4 = 2 * 0.0145 * 2 ** (1 / 3.07) * math.gamma(1 + 1 / 3.07)          # width of the color filter at 4.49
wide_2 = 2.045 / 41 * math.sqrt(math.pi / (4 * math.log(2)))              # and at 2.045 (one part in 41)
scale = (wide_2 / 2.045 ** 2) / (wide_4 / 4.487 ** 2)
looks = []
for r in read('second-line.csv'):
    if r['used'] == 'yes':
        a, da, b, db = (float(r[k]) for k in ('light_at_4.49', 'error_at_4.49', 'light_at_2.045', 'error_at_2.045'))
        looks.append((r['nova'], scale * b / a, scale * math.hypot(db, b * da / a) / a))
w = [1 / s ** 2 for _, _, s in looks]
share = sum(a * q for a, (_, q, _) in zip(w, looks)) / sum(w)
spread = sum(a * (q - share) ** 2 for a, (_, q, _) in zip(w, looks)) / (len(looks) - 1)
error = sum(w) ** -0.5 * max(1, math.sqrt(spread))
print('  %d visits of %d novae: %.2f +- %.2f, below %.2f (95 in 100)' % (
    len(looks), len({n for n, _, _ in looks}), share, error, share + 1.645 * error))
print('  the best single visit: error %.2f, so a line above %.1f would show (95 in 100)' % (
    min(s for _, _, s in looks), 1.645 * min(s for _, _, s in looks)))
print('  weight of V5856 Sgr and V606 Vul: %.0f in 100' % (
    100 * sum(a for a, (n, _, _) in zip(w, looks) if n in ('V5856 Sgr', 'V606 Vul')) / sum(w)))

print('\nTHE TABLE OF LEVELS OF THIS ALUMINUM (NIST)')
levels = sorted(float(r['level_per_cm']) for r in read('aluminum-levels.csv'))
pairs = [1e4 / (b - a) for i, a in enumerate(levels) for b in levels[i + 1:] if b > a]
low = levels[:15]
print('  %d levels, the pair nearest to 4.480 gives %.3f' % (len(levels), min(pairs, key=lambda x: abs(x - 4.4802))))
print('  the 15 lowest, from 1.5 to 6 micrometers:', ', '.join(
    '%.3f' % x for x in sorted(1e4 / (b - a) for i, a in enumerate(low) for b in low[i + 1:] if b > a) if 1.5 < x < 6))

print('\nTHE OLDER SPACE TELESCOPE ISO')
iso = [r for r in read('iso.csv') if r['kind'] == 'nova']
told = [r for r in iso if r['height_error']]            # in one spectrum the fit found no rise at all
limits = sorted(5 * float(r['height_error']) for r in told)
print('  %d spectra, %d with the line; limit %.1f jansky in the best, %.1f in a typical one' % (
    len(iso), sum(r['line_seen'] == 'yes' for r in iso), limits[0], limits[len(limits) // 2]))
best = max(told, key=lambda r: float(r['height_jansky']) / float(r['height_error']))
print('  highest rise: %s, %.1f errors' % (best['spectrum'], float(best['height_jansky']) / float(best['height_error'])))
print('  novae:', len({r['spectrum'].rsplit(' ', 1)[0] for r in iso}))
bright = max(read('light.csv'), key=lambda r: float(r['light_millijansky']))
print('  brightest picture of a line in our 14 novae: %.2f jansky (%s)' % (float(bright['light_millijansky']) / 1000, bright['nova']))
