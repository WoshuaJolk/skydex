"""Counts and distances of this entry again, from the tables beside this file. Plain Python 3: python3 numbers.py"""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
num = lambda s: float(s) if s else None
middle = lambda v: sorted(v)[len(v) // 2]

# From which distance on a filter sees only ionizing light (limits from the papers), and the filter as a box in angstroms
LIMIT = {'F336W': 3.0, 'F275W': 2.38, 'NB3727': 3.11, 'NB396': 3.41}
BOX = {'F336W': (3099, 3610), 'F275W': (2507, 2912), 'NB3727': (3698, 3748), 'NB396': (3890, 4022)}
def ionizing(filt, z):
    a, b = BOX[filt]
    return max(0., min(1., (911.8 * (1 + z) - a) / (b - a)))

G = table('galaxies.csv')
print('1. THE 16 GALAXIES, the rule applied again')
count = {}
agree = 0
for g in G:
    ours, second, paper = num(g['distance_ours']), num(g['distance_second']), num(g['distance_paper'])
    coarse = '(G' not in g['lines_ours_times_noise']
    clear = ours is not None and float(g['next_best_score']) < .8 * float(g['score'])
    same = clear and abs(ours - second) <= (.02 if coarse else .005) * (1 + ours)
    agree += same
    near = .3 if g['distance_paper_from'] == 'colors' else .01 * (1 + paper) if coarse else .02
    if not clear: word = "can't tell"
    elif abs(ours - paper) <= near: word = 'distance holds'
    elif ours < LIMIT[g['filter']] and same and float(g['arcsec_webb_from_published']) <= .2: word = "doesn't stand as published"
    else: word = 'another case'
    assert g['verdict'].startswith(word), (g['galaxy'], word, g['verdict'])
    count[word] = count.get(word, 0) + 1
    share = '' if ours is None else '%3.0f in 100 of the filter see only ionizing light' % (100 * ionizing(g['filter'], ours))
    print('  %-33s paper %-6s ours %-7s second %-7s %-27s %s' % (g['galaxy'], g['distance_paper'], g['distance_ours'] or '-', g['distance_second'], word, share))
print('  ', count, '| same distance from the second measurer:', agree, 'of', sum(v for k, v in count.items() if k != "can't tell"))

print('\n2. SINGLE LINES in the fine spectra (highest point of each window, middle of the peak, strength in units of the noise)')
W = {}
for r in table('line-windows.csv'):
    W.setdefault((r['galaxy'], r['window'], r['line'], r['rest_angstrom'], r['grating'], r['archive_file']), []).append((float(r['micrometers']), float(r['light_microjansky']), float(r['error'])))
found = {}
for (galaxy, window, line, rest, grating, _), p in W.items():
    base = middle([f for w, f, e in p])
    c = len(p) // 2
    best = max(range(max(2, c - 8), min(len(p) - 2, c + 9)), key=lambda i: sum(f - base for w, f, e in p[i - 1:i + 2]))
    peak = p[best - 2:best + 3]
    light = sum(f - base for w, f, e in peak)
    noise = sum(e * e for w, f, e in peak) ** .5
    place = sum(w * max(f - base, 0) for w, f, e in peak) / sum(max(f - base, 0) for w, f, e in peak)
    z = place * 1e4 / float(rest) - 1 if rest else None
    print('  %-11s %-33s %-10s %-6s %.4f micrometers, %6.1f times the noise%s' % (galaxy, window, line, grating, place, light / noise, '' if z is None else ', distance %.4f' % z))
    if z is not None and light / noise >= 8 and window.startswith('Webb'): found.setdefault(galaxy, []).append(z)
for galaxy, z in found.items(): print('  %s: middle of %d lines %.4f, from %.4f to %.4f' % (galaxy, len(z), middle(z), min(z), max(z)))

print('\n3. ALL DISTANCES TRIED on the coarse spectrum of F336W-1013')
S = [(float(r['micrometers']), float(r['brightness_microjansky']), float(r['error'])) for r in table('spectrum-F336W-1013.csv')]
S = [s for s in S if s[0] < 5.45]
over = []
for i, (w, f, e) in enumerate(S):
    around = S[max(0, i - 15):i + 16]
    base = middle([x[1] for x in around])
    noise = max(e, middle([abs(x[1] - base) for x in around]) * 1.48)
    over.append((w, (f - base) / noise))
LINES = (3728.8, 4996.2, 6564.6, 9533.2, 10833.2, 12821.6, 18756.1)
def score(z):
    total = 0
    for l in LINES:
        x = l * 1e-4 * (1 + z)
        near = [s for w, s in over if abs(w - x) < .012]
        if near and max(near) > 3: total += min(max(near), 12) ** 2
    return total
scan = sorted(((score(z / 1000), z / 1000) for z in range(100, 6000)), reverse=True)
top = scan[0][0]
best = [z for s, z in scan if s == top]
rest = max(s for s, z in scan if abs(z - best[0]) > .06)
print('  best distance %.3f to %.3f, score %.0f. Next best elsewhere: %.0f. At the published 2.98 at most %.0f' % (min(best), max(best), top, rest, max(score(z / 1000) for z in range(2960, 3001))))

print('\n4. THE 60 ORDINARY GALAXIES of the test')
T = table('test-galaxies.csv')
for name, col in (('full light', 'full'), ('dimmed to a third', 'third'), ('dimmed to 15 in 100', 'fifteen')):
    right = wrong = none = 0; enough = [0, 0]
    for t in T:
        a = t['answer_' + col]
        right += a == 'right'; wrong += a == 'clear but wrong'; none += a == 'not clear'
        if t['enough_to_see_' + col] == 'yes': enough[0] += 1; enough[1] += a == 'right'
    print('  %-20s right %d, clear but wrong %d, not clear %d. Enough to see: %d of %d right (%.0f in 100)' % (name, right, wrong, none, enough[1], enough[0], 100 * enough[1] / enough[0]))
print('  a second galaxy where the archive has none: %d of %d' % (sum(t['second_galaxy_full'] != '' for t in T), len(T)))
print('  chance that at 1 wrong in 60 at least one of 16 is wrong: %.0f in 100' % (100 * (1 - (59 / 60) ** 16)))

print('\n5. THE SECOND MEASUREMENT, 40 sets without names')
def same(z, r, need_sure=False):
    for a, sure in ((r['distance_second'], r['sure']), (r['other_galaxy_second'], r['sure_other'])):
        if a and abs(float(a) - z) <= (.02 if r['only_coarse_spectrum'] == 'yes' else .005) * (1 + z) and (sure == 'yes' or not need_sure): return True
    return False
B = table('second-measurement.csv')
plain = [r for r in B if r['kind'] == 'ordinary']; pairs = [r for r in B if r['kind'] == 'invented second galaxy']
print('  ordinary galaxies: archive distance in %d of %d, marked sure in %d' % (sum(same(float(r['distance_archive_table']), r) for r in plain), len(plain), sum(same(float(r['distance_archive_table']), r, True) for r in plain)))
print('  sets with an invented galaxy: the real one in %d of %d, the invented one in %d' % (sum(same(float(r['distance_archive_table']), r) for r in pairs), len(pairs), sum(same(float(r['distance_invented_galaxy']), r) for r in pairs)))
print('  a second galaxy where none was laid: %d times, marked sure %d times' % (sum(r['other_galaxy_second'] != '' for r in B if r not in pairs), sum(r['sure_other'] == 'yes' for r in B if r not in pairs)))
