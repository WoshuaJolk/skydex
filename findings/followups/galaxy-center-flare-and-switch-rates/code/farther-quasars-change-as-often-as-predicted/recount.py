"""Counts the main numbers of the follow-up again from quasars.csv. Python 3 alone, about a second.

python3 recount.py
Ends with an error if a number doesn't fit.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'quasars.csv'), newline='') as f:
    ROWS = list(csv.DictReader(f))
TWOFOLD = 2.5 * math.log10(2)          # a factor of two in magnitudes
bad = []


def number(row, name):
    return float(row[name]) if row[name] else None


def check(what, value, printed, digits=0):
    ok = abs(value - printed) <= 0.5 * 10**-digits + 1e-9
    print('%-4s %-78s %s' % ('ok' if ok else 'NO', what, ('%.' + str(digits) + 'f') % value))
    if not ok:
        bad.append(what)


def two(v):
    return v is not None and abs(v) > TWOFOLD


def ranks(v):
    """Equal values share the middle rank"""
    order, out, i = sorted(range(len(v)), key=v.__getitem__), [0.0] * len(v), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k in range(i, j + 1):
            out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def correlation(a, b):
    p, q = sum(a) / len(a), sum(b) / len(b)
    return sum((x - p) * (y - q) for x, y in zip(a, b)) / math.sqrt(sum((x - p)**2 for x in a) * sum((y - q)**2 for y in b))


for r in ROWS:
    r['ours'], r['second'] = number(r, 'change_smaller_of_both'), number(r, 'second_program_smaller_of_both')
    r['dust'] = number(r, 'dust_change')

print('1. Shares in 100, and the ranges fixed beforehand')
marks = {'all': (4605, 1.4, 3.5, 2.5, 1.6, 4.0, 3.7), 'as bright': (1666, 2.5, 4.8, 4.4, 2.6, 5.0, 4.8), 'brighter': (2939, 0.8, 2.8, 1.5, 1.1, 3.7, 3.0)}
for group, (n, a, b, found, c, d, found2) in marks.items():
    part = [r for r in ROWS if group in ('all', r['group'])]
    seen = [r for r in part if r['second'] is not None]
    check('%s: quasars' % group, len(part), n)
    ours, second = 100 * sum(two(r['ours']) for r in part) / len(part), 100 * sum(two(r['second']) for r in seen) / len(seen)
    check('  our program (predicted %.1f to %.1f)' % (a, b), ours, found, 1)
    check('  second program (predicted %.1f to %.1f)' % (c, d), second, found2, 1)
    if not (a <= ours <= b and c <= second <= d):
        bad.append(group + ' outside its range')
seen = [r for r in ROWS if r['second'] is not None]
both = [r for r in seen if two(r['ours']) and two(r['second'])]
check('measured by the second program', len(seen), 4303)
check('twofold by both', len(both), 61)
check('  in 100 (predicted 0.6 to 2.3)', 100 * len(both) / len(seen), 1.4, 1)
check('twofold by at least one, of all', sum(two(r['ours']) or two(r['second']) for r in ROWS), 215)

print('\n2. Up and down')
for group, name, up, down in (('all', 'ours', 52, 65), ('brighter', 'ours', 20, 23), ('brighter', 'second', 74, 8)):
    part = [r[name] for r in ROWS if group in ('all', r['group']) and two(r[name])]
    check('%s, %s: up' % (group, name), sum(v > 0 for v in part), up)
    check('%s, %s: down' % (group, name), sum(v < 0 for v in part), down)
for group, want in (('all', 2.0), ('as bright', 4.4), ('brighter', 0.6)):
    part = [r['second'] for r in seen if group in ('all', r['group'])]
    check('second program, if as many rose as fell, %s' % group, 100 * 2 * sum(v < -TWOFOLD for v in part) / len(part), want, 1)
clear = [r for r in seen if float(r['strength']) >= 15]
print('     clearest humps (strength from 15 on), measured by both: %d; second program up %d, down %d; ours up %d, down %d'
      % (len(clear), sum(r['second'] > TWOFOLD for r in clear), sum(r['second'] < -TWOFOLD for r in clear),
         sum(r['ours'] > TWOFOLD for r in clear), sum(r['ours'] < -TWOFOLD for r in clear)))

print('\n3. Do the programs agree?')
mine, rest = [r for r in seen if two(r['ours'])], [r for r in seen if not two(r['ours'])]
check('changed twofold by ours, measured by both', len(mine), 106)
check('  of these 1.6 times or more the same way by the second', sum(abs(r['second']) > 2.5 * math.log10(1.6) and r['second'] * r['ours'] > 0 for r in mine), 86)
check('the others', len(rest), 4197)
check('  of these twofold by the second', sum(two(r['second']) for r in rest), 98)

print('\n4. The dust')
dust = [r for r in ROWS if r['dust'] is not None]
lot = [r for r in dust if r['dust_lot'] == '1']
check('quasars with a change of the dust', len(dust), 1641)
check('rank correlation of dust and line, quasars drawn by lot',
      correlation(ranks([r['dust'] for r in lot]), ranks([max(-3, min(3, float(r['change_scaled']))) for r in lot])), 0.48, 2)
hit = [r for r in dust if two(r['ours'])]
check('twofold by our program, with dust', len(hit), 109)
check('  dust went the same way', sum(r['dust'] * r['ours'] > 0 for r in hit), 98)
check('  line more than doubled', sum(r['ours'] > 0 for r in hit), 47)
check('    dust brighter, too', sum(r['ours'] > 0 and r['dust'] > 0 for r in hit), 43)
check('  line fell below half', sum(r['ours'] < 0 for r in hit), 62)
check('    dust fainter, too', sum(r['ours'] < 0 and r['dust'] < 0 for r in hit), 55)
for name, page in (('ours', 10.4), ('second', 5.2)):
    share = []
    for far in (True, False):
        part = [r for r in dust if r[name] is not None and (abs(r['dust']) > 0.4) == far]
        share.append(sum(float(r['dust_weight']) * two(r[name]) for r in part) / sum(float(r['dust_weight']) for r in part))
    times = share[0] / share[1]
    fits = times >= 4 and abs(times - page) <= 0.3
    print('%-4s twofold lines where the dust changed by more than 1.45 times: %.1f in 100, elsewhere %.1f: %.1f times (%s)'
          % ('ok' if fits else 'NO', 100 * share[0], 100 * share[1], times, name))
    if not fits:
        bad.append('dust as a pointer, ' + name)
print('     The page says 10.4 and 5.2 times. Four quasars lie exactly on the border here, because the')
print('     attached dust values are rounded to 0.001. With the full values two of them fall inside.')

print('\n' + ('All numbers fit.' if not bad else 'These do NOT fit: ' + '; '.join(bad)))
raise SystemExit(1 if bad else 0)
