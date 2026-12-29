"""Counts the numbers of this entry again from the tables beside it. Plain Python 3, no packages, no web."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {'magnesium': 4.4859, 'argon': 4.5282, 'hydrogen': 4.0523}   # where SPHEREx shows each line, micrometers
VISITS = ('August 2025', 'March 2026', 'August 2026')


def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))


def share(color, line):
    """Part of a narrow line that SPHEREx's color filter lets through, measured on 72 steady nebulae."""
    return math.exp(-0.5 * (abs(color - line) / 0.0145) ** 3.07)


def chance(k, n, p):
    """Chance of k or fewer hits among n."""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def limits(k, n):
    """Exact 95% range of a share, for k hits among n."""
    def solve(low_side):
        a, b = 0.0, 1.0
        for _ in range(80):
            m = (a + b) / 2
            if low_side:
                a, b = (m, b) if 1 - chance(k - 1, n, m) < 0.025 else (a, m)
            else:
                a, b = (m, b) if chance(k, n, m) > 0.025 else (a, m)
        return a
    return (0.0 if k == 0 else solve(True)), (1.0 if k == n else solve(False))


light = [dict(visit=r['visit'], date=r['date'], color=float(r['wavelength_um']), mjy=float(r['light_mjy']), err=float(r['error_mjy'])) for r in table('light.csv')]
print('1. The place in SPHEREx:', len(light), 'measurements,', light[0]['date'], 'to', light[-1]['date'])
printed = {(r['line'], r['visit']): (float(r['light_mjy']), float(r['error_mjy'])) for r in table('lines.csv')}
for name, at in LINES.items():
    for v in VISITS:
        use = [r for r in light if r['visit'] == v and share(r['color'], at) >= 0.45]
        w = [r['mjy'] / share(r['color'], at) for r in use]
        got = sum(w) / len(w)
        p, e = printed[name, v]
        print(f'   {name:9} {v:12} {got:6.1f} again, {p:6.1f} +- {e:4.1f} in the table; pictures:', ', '.join(f"{r['date']} at {r['color']} ({share(r['color'], at):.2f} of the line)" for r in use))
a, b = [next(r for r in light if r['visit'] == 'March 2026' and abs(r['color'] - c) < 1e-6) for c in (4.4718, 4.504)]
print(f"   19 March 2026: {a['mjy']} mJy as measured, {a['mjy'] / share(a['color'], 4.4859):.0f} for the whole line; 22 March: {b['mjy']}, {b['mjy'] / share(b['color'], 4.4859):.0f} +- {b['err'] / share(b['color'], 4.4859):.0f}")
print(f"   the same, if the line stands 0.003 micrometers off: {a['mjy'] / share(a['color'], 4.4829):.0f} or {a['mjy'] / share(a['color'], 4.4889):.0f}")
c = next(r for r in light if r['visit'] == 'August 2026' and abs(r['color'] - 4.4696) < 1e-6)
print(f"   nearly the same color, as measured: {a['mjy']:.0f} on {a['date']} at {a['color']}, {c['mjy']:.0f} on {c['date']} at {c['color']}")
for v in VISITS:
    off = [r['mjy'] for r in light if r['visit'] == v and 3.8 < r['color'] < 5.0 and all(abs(r['color'] - x) > 0.035 for x in (4.0523, 4.4859, 4.5282, 4.6525))]
    m = sum(off) / len(off)
    print(f"   beside the lines, 3.8 to 5.0 micrometers, {v}: {m:.1f} +- {(sum((x - m) ** 2 for x in off) / (len(off) - 1) / len(off)) ** 0.5:.1f} mJy ({len(off)} pictures)")
print(f"   with the lines moved by -0.012 micrometers the filter of 22 March lets through {100 * share(b['color'], 4.4859 - 0.012):.0f}% of magnesium and {100 * share(b['color'], 4.5282 - 0.012):.0f}% of argon")
fits = table('line-shift.csv')
for d in dict.fromkeys(r['lines_moved_by_um'] for r in fits):
    row = [r for r in fits if r['lines_moved_by_um'] == d]
    print(f"   fit with the lines moved by {d}: misfit {row[0]['misfit']}, magnesium", ', '.join(f"{r['magnesium_mjy']} +- {r['magnesium_error']}" for r in row), '| argon', ', '.join(f"{r['argon_mjy']} +- {r['argon_error']}" for r in row))

glows, visits = table('glows.csv'), table('glow-visits.csv')
main = [g for g in glows if g['area'] == 'main search']
practice = [g for g in glows if g['area'] == 'practice sky']
count = lambda rows, key, word: sum(r[key] == word for r in rows)
print('2. The search')
for r in table('counts.csv'):
    print('  ', r['area'] + ':', sum(int(v) for k, v in r.items() if k != 'area'), 'spots;', ', '.join(f'{k} {v}' for k, v in r.items() if k != 'area'))
for name, rows in (('main search', main), ('practice sky', practice)):
    print(f"   glows, {name}: {len(rows)}; listed as something else {count(rows, 'kind', 'listed as something else')}, listed novae {count(rows, 'kind', 'listed nova')}, unlisted {count(rows, 'kind', 'unlisted')}")
fell = [g for g in glows if g['taken_for_unlisted_at_first'] and 'candidate' not in g['outcome']]
print('   glows taken for unlisted that fell away:', len(fell), 'of them in HASH:', sum('HASH' in g['outcome'] for g in fell))
for g in main:
    if g['change'] in ('fades', 'grows'):
        print('   seems to change:', g['number'], g['change'], '| program says new:', g['program_says_new_since_2010'], '|', g['listed_as'] or g['outcome'])
moved = [abs(float(g['line_moved_by_um'])) for g in glows]
print(f"   lines moved by the fit: at the limit of 0.012 in {sum(m > 0.0119 for m in moved)} glows, at most 0.006 in {sum(m < 0.0061 for m in moved)} of {len(moved)}")
for g in glows:
    if g['listed_as'] == 'V5856 Sgr' or 'candidate' in g['outcome'] or g in fell:
        print('  ', g['number'], g['ra_deg'], g['dec_deg'], g['listed_as'] or g['outcome'], '|', '; '.join(f"{v['middle_day']} {v['light_mjy']} +- {v['error_mjy']} {v['line']}" for v in visits if v['number'] == g['number']))

print('3. Chance')
steady = count(main, 'change', 'steady or unsure')
low, high = limits(1, 115)
print(f'   1 of 115 test nebulae seemed to change. Times {steady} glows that look steady: {steady / 115:.1f} false finds expected (95% range {steady * low:.2f} to {steady * high:.1f}); allowed for one find: 0.2')
listed = count(glows, 'kind', 'listed nova')
for k, n, t in ((1, listed + 1, 'if the candidate counts'), (0, listed, 'if it does not')):
    lo, hi = limits(k, n)
    print(f'   share of unlisted novae, {t}: {k} of {n}, {100 * lo:.1f}% to {100 * hi:.1f}%')
print('4. Tests')
for r in table('tests.csv'):
    print('  ', r['test'] + ':', f"{r['round_1']} of {r['of_1']} ({r['word_1']}), then {r['round_2']} of {r['of_2']} ({r['word_2']}); mark: {r['mark']}")
print('   artificial glows left over by the first two steps:', ', '.join(f"{r['strength_mjy']} mJy {100 * int(r['left_over']) / int(r['planted']):.0f}%" for r in table('planted.csv')))
rep = table('repeat.csv')
for kind in dict.fromkeys(r['kind'] for r in rep):
    print(f"   repeat without names, {kind}:", ', '.join(f'{word} {n}' for word in ('yes', 'no', "can't tell") if (n := sum(r['kind'] == kind and r['line'] == word for r in rep))))
print('5. Is a dot shaped like a star? The star has to win by 9')
for r in table('dots.csv'):
    print('  ', r['date'], r['light'], r['wavelength_um'], f"star {r['chi2_star']}, one pixel {r['chi2_one_pixel']}, difference {float(r['chi2_one_pixel']) - float(r['chi2_star']):.1f}: {r['word']}")
