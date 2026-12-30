"""recount.py : works out the numbers of the follow-up from the files beside it (plain Python, no packages, a few seconds)."""
import csv, json, math, os
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__)); num = lambda s: float(s) if s else None
def read(name):
    with open(os.path.join(HERE, name)) as f: return list(csv.DictReader(f))
CATALOG, STARS = read('catalog.csv'), read('stars.csv')
with open(os.path.join(HERE, 'measurements.json')) as f: RAW = json.load(f)
COLORS = ('f115w', 'f150w', 'f277w'); mean = lambda v: sum(v) / len(v)

def by_color(pictures, value):
    "one value per color (the mean of its pictures), then the mean of the colors"
    colors = [c for c in COLORS if any(p[0] == c for p in pictures)]
    each = [[mean([value(p)[k] for p in pictures if p[0] == c]) for k in (0, 1)] for c in colors]
    return [mean([e[k] for e in each]) for k in (0, 1)], len(colors)
def first_test(m, listed, error):
    "m: motion from Webb to Roman. c1: distance from the listed motion, c0: distance from standing still, squared, in units of the error"
    c1 = sum(((a - b) / error) ** 2 for a, b in zip(m, listed)); c0 = sum((a / error) ** 2 for a in m)
    return 'moves as listed' if c1 < 11.8 and c0 - c1 >= 9 else 'stands still' if c0 < 11.8 and c1 - c0 >= 9 else 'cannot tell'
def second_test(expected, old, along):
    "expected, old: arcseconds from the closest Webb source to the expected place and to the place of 2004. along: how far along the listed path, 1 = expected"
    if old is not None and old < .10: return 'star left behind'
    if along is not None and along > 1.09: return "at Roman's place"
    return 'on its way' if expected is not None and expected < .06 else 'open'
def closest(pictures, start, listed):
    "from the single pictures: the three numbers that the second test needs"
    low = lambda k: min((p[k] for p in pictures if p[k] is not None), default=None); s = sum(v * v for v in listed)
    g = [(p[5][0] * listed[0] + p[5][1] * listed[1]) / s / (p[1] - start) for p in pictures if p[3] is not None and p[3] < .15]
    return low(3), low(4), mean(g) if g else None
def count(values):
    c = {}
    for v in values: c[v] = c.get(v, 0) + 1
    return ', '.join('%s %d' % q for q in sorted(c.items(), key=lambda q: -q[1]))
rms = lambda v: math.sqrt(mean([x * x for x in v]))
size = lambda r: math.hypot(num(r['listed_pmra']), num(r['listed_pmdec']))
cat = {r['name']: r for r in CATALOG}

print('1. THE 76 STARS, worked out again from the single pictures (measurements.json)'); wrong = 0
for s in RAW['stars']:
    t = cat.get(s['name']); P = [p for p in s['first'] if p[0] in COLORS]
    if P:
        moved = [v * (s['roman'] - s['hubble']) for v in s['listed']]        # from Hubble to Roman, thousandths of an arcsecond
        m, n = by_color(P, lambda p: [(moved[k] - p[4 + k]) / (s['roman'] - p[1]) for k in (0, 1)]); h, n = by_color(P, lambda p: [p[4 + k] / (p[1] - s['hubble']) for k in (0, 1)])
        e = math.hypot({1: 8.5, 2: 7.7, 3: 7.4}[n] / mean([s['roman'] - p[1] for p in P]), s['listed_error'] or 1.)
        wrong += first_test(m, s['listed'], e) != t['first_test'] or max(abs(h[0] - num(t['hubble_to_webb_pmra'])), abs(h[1] - num(t['hubble_to_webb_pmdec']))) > .011
    if s['second'] and s['hubble_source']: wrong += second_test(*closest(s['second'], s['hubble'], s['listed'])) != t['second_test']
print('  answers or motions that differ from the tables: %d' % wrong)
for k in ('candidate', 'unverified', 'known object'):
    S = [r for r in STARS if r['page_status'] == k]; print('  %-12s %2d: %s' % (k, len(S), count(r['answer'] for r in S)))
    print('      first test / second test: ' + count(r['first_test'] + ' / ' + r['second_test'] for r in S if r['answer'] == 'moves'))
    print('      cannot tell, jump at most %.2f arcsec' % max([num(r['jump_arcsec']) for r in S if r['answer'] == 'cannot tell'], default=0))
m = [r for r in STARS if r['page_status'] == 'candidate' and r['answer'] == 'moves']; k = sum(r['first_test'] == 'moves as listed' or r['second_test'] == 'on its way' for r in m); print('  the %d candidates that move: %d passed a test, %d by judgment' % (len(m), k, len(m) - k))
up = [r for r in STARS if r['page_status'] == 'unverified' and r['answer'] == 'moves']; print('  the %d unverified stars that move: %s' % (len(up), count(r['page_class'] for r in up)))
for r in up: print('      %s  %s' % (r['name'], 'both tests' if r['second_test'] == 'on its way' else 'first test only'))
print('  three fast candidates that the second test left open, closest Webb source to the expected and to the old place (arcsec):')
for r in STARS:
    if r['second_test'] == 'open': print('      %s  %s  %s' % (r['name'], cat[r['name']]['expected_place_arcsec'], cat[r['name']]['old_place_arcsec'] or 'nothing within 1')); s = next(s for s in RAW['stars'] if s['name'] == r['name']); y = mean([p[1] for p in s['second'] if p[3] is not None]) - s['hubble']; print('          with the motion of the list of 658 it would be %.3f arcsec from the expected place' % (math.hypot(num(r['webb_pmra']) - num(r['list_of_658_pmra']), num(r['webb_pmdec']) - num(r['list_of_658_pmdec'])) * y / 1000) if r['name_in_list_of_658'] else '          not in the list of 658')
print('  also in the list of 658: %s' % count(r['page_status'] + ', ' + r['answer'] for r in STARS if r['name_in_list_of_658']))

print('2. THE WHOLE CATALOG'); bad = 0
for r in CATALOG:
    if r['webb_to_roman_pmra']: bad += first_test([num(r['webb_to_roman_pmra']), num(r['webb_to_roman_pmdec'])], [num(r['listed_pmra']), num(r['listed_pmdec'])], num(r['webb_to_roman_error'])) != r['first_test']
    if r['along'] or r['expected_place_arcsec'] or r['second_test'] == 'open': bad += second_test(num(r['expected_place_arcsec']), num(r['old_place_arcsec']), num(r['along'])) != r['second_test']
print('  answers that differ when worked out from the rounded values in the table: %d' % bad)
one = [r for r in CATALOG if r['webb_to_roman_pmra']]; print('  stars with a new motion: %d of 3,823 (without a Gaia DR3 motion: %d)' % (len(one), sum(not r['gaia_dr3_pmra'] for r in one)))
print('  first test, all: %s' % count(r['first_test'] for r in one)); fast = [r for r in one if size(r) >= 8 and num(r['f814w']) > 17.5]; print('  first test, listed with 8 mas/yr or more and fainter than F814W = 17.5: %d: %s' % (len(fast), count(r['first_test'] for r in fast)))
two = [r for r in CATALOG if r['second_test'] in ('on its way', "at Roman's place", 'star left behind') or r['second_test'] == 'open' and r['expected_place_arcsec']]
print('  second test (jump of 0.25 arcsec or more), a Webb source near: %d: %s' % (len(two), count(r['second_test'] for r in two))); print('      fainter than F814W = 22: %d; smallest distance of any Webb source from an old place: %.3f arcsec' % (sum(num(r['f814w']) >= 22 for r in two), min(num(r['old_place_arcsec']) for r in two if r['old_place_arcsec'])))
print("      in Webb's pictures already at Roman's place: " + '; '.join('%s (F814W %s, first test: %s)' % (r['name'], r['f814w'], r['first_test']) for r in two if r['second_test'] == "at Roman's place"))

print('3. HOW GOOD ARE THE TESTS?'); exam = [r for r in one if r['part'] == 'exam' and num(r['f814w']) > 17.5]
for t, S in (('listed with 11 or more', [r for r in exam if size(r) >= 11]), ('F814W 23 or fainter, listed with 8 or more', [r for r in exam if size(r) >= 8 and num(r['f814w']) >= 23])): print('  first test, %s: %d stars: moves as listed %.1f in 100, stands still %.1f' % (t, len(S), *(100 * sum(r['first_test'] == a for r in S) / len(S) for a in ('moves as listed', 'stands still'))))
still = [([num(r['webb_to_roman_pmra']), num(r['webb_to_roman_pmdec'])], num(r['webb_to_roman_error']), num(r['f814w'])) for r in exam if size(r) < 4]; moving = [([num(r['listed_pmra']), num(r['listed_pmdec'])]) for r in exam if size(r) >= 8]
print('  first test, made-up wrong pairs (every one of %d nearly standing stars given the motion of every one of %d moving stars): %.1f in 100 pass' % (len(still), len(moving), 100 * mean([first_test(m, L, e) == 'moves as listed' for m, e, x in still for L in moving])))
print('  first test, the unverified stars that move: how often would one of the standing stars pass with the same listed motion, in 100? ' + ', '.join('%s %.0f' % (r['name'][:10], 100 * mean([first_test(m, [num(r['listed_pmra']), num(r['listed_pmdec'])], e) == 'moves as listed' for m, e, x in still])) for r in up))
group = [r for r in STARS if r['page_status'] == 'unverified' and r['first_test']]
for t, T in (('all standing stars, middle F814W %.1f' % median(x for m, e, x in still), still), ('only those fainter than F814W = 22', [q for q in still if q[2] > 22])):
    share = {r['name']: mean([first_test(m, [num(r['listed_pmra']), num(r['listed_pmdec'])], e) == 'moves as listed' for m, e, x in T]) for r in group}; ten = [share[r['name']] for r in up]
    print('      %s (%d): %.0f to %.0f in 100 for the ten; if all %d unverified stars on a Webb picture stood still, %.1f of them would pass; %d passed' % (t, len(T), 100 * min(ten), 100 * max(ten), len(group), sum(share.values()), len(up)))
ten = [s for s in RAW['stars'] if s['name'] in {r['name'] for r in up}]; factor = {s['name']: (s['roman'] - s['hubble']) / mean([s['roman'] - p[1] for p in s['first'] if p[0] in COLORS]) for s in ten}
print("  a wrong center instead of a motion, the same ten: wrong in Hubble's picture, Webb to Roman shows 0 times the listed motion and %d pass; wrong in Roman's, %.1f to %.1f times and %d pass" % (sum(first_test([0, 0], s['listed'], num(cat[s['name']]['webb_to_roman_error'])) == 'moves as listed' for s in ten), min(factor.values()), max(factor.values()), sum(first_test([v * factor[s['name']] for v in s['listed']], s['listed'], num(cat[s['name']]['webb_to_roman_error'])) == 'moves as listed' for s in ten)))
def slope(c):
    "Webb to Roman against Gaia DR3, stars that Gaia lists with 8 or more: a straight line, points beyond 4 times the scatter left out"
    P = [(num(r['gaia_dr3_pm' + c]), num(r['webb_to_roman_pm' + c])) for r in exam if r['gaia_dr3_pmra'] and math.hypot(num(r['gaia_dr3_pmra']), num(r['gaia_dr3_pmdec'])) >= 8]; keep = P
    for _ in range(5):
        x, y = mean([q[0] for q in keep]), mean([q[1] for q in keep]); b = sum((q[0] - x) * (q[1] - y) for q in keep) / sum((q[0] - x) ** 2 for q in keep); d = [q[1] - y - b * (q[0] - x) for q in P]
        inside = [v for q, v in zip(P, d) if q in keep]; m = median(inside); s = 1.4826 * median(abs(v - m) for v in inside); keep = [q for q, v in zip(P, d) if abs(v - m) < 4 * s]
    return len(P), b
print('  first test, against Gaia DR3: %d stars, slope %.3f in RA; %d stars, %.3f in Dec' % (*slope('ra'), *slope('dec')))
pairs = [second_test(*closest(p[5], p[1], p[3:5])) for p in RAW['close_pairs']]; print('  second test, made-up close pairs of standing stars or galaxies: %d: %s' % (len(pairs), count(pairs)))
share = pairs.count('star left behind') / len(pairs); table = [r for r in two if r['name'] in {s['name'] for s in STARS if s['page_status'] == 'candidate'}]
for t, n in (('of the catalog', len(two)), ('candidates', len(table))): print('  none left behind among %d %s: wrong pairs at most %.1f in 100, 1 in %.0f (95%%)' % (n, t, 100 * (1 - .05 ** (1 / n)) / share, share / (1 - .05 ** (1 / n))))

print('4. MOTIONS, mas/yr'); W = [r for r in STARS if r['webb_pmra']]; off = lambda r, a, b: [num(r[a + '_pm' + c]) - num(r[b + '_pm' + c]) for c in ('ra', 'dec')]
for ch in ('default', 'wide'): S = [r for r in W if r['channel'] == ch]; print('  %s channel, %d stars: page minus Webb %.1f per axis (root mean square)' % (ch, len(S), rms([v for r in S for v in off(r, 'listed', 'webb')])))
S = [r for r in W if r['channel'] == 'wide' and r['list_of_658_pmra']]; print('  %d wide stars also in the list of 658: that list minus Webb %.1f, page minus Webb %.1f' % (len(S), rms([v for r in S for v in off(r, 'list_of_658', 'webb')]), rms([v for r in S for v in off(r, 'listed', 'webb')])))
for r in sorted(W, key=lambda r: r['name']):
    if r['channel'] == 'wide': print('      %s  F814W %s  %s, %s  Webb %s, %s' % (r['name'], r['f814w'], r['listed_pmra'], r['listed_pmdec'], r['webb_pmra'], r['webb_pmdec']))
def middle(v): m = median(v); s = 1.4826 * median(abs(x - m) for x in v); return '%+.2f +- %.2f (scatter %.2f)' % (m, 1.2533 * s / len(v) ** .5, s)
for a, b in ((16.5, 17.5), (17.5, 18), (18, 20), (20, 22), (22, 24), (24, 27)): S = [r for r in one if a <= num(r['f814w']) < b and r['listed_error']]; print('  Webb minus page, F814W %s to %s, %d stars: RA %s, Dec %s; middle of the listed errors %.2f' % (a, b, len(S), *(middle([num(r['hubble_to_webb_pm' + c]) - num(r['listed_pm' + c]) for r in S]) for c in ('ra', 'dec')), median(num(r['listed_error']) for r in S)))
S = [r for r in one if r['gaia_dr3_pmra'] and 17.5 < num(r['f814w']) < 19]; print('  Webb minus Gaia DR3, F814W 17.5 to 19, %d stars: RA %s, Dec %s' % (len(S), *(middle([num(r['hubble_to_webb_pm' + c]) - num(r['gaia_dr3_pm' + c]) for r in S]) for c in ('ra', 'dec'))))
gap = lambda r, a, b: math.hypot(*(num(r[a + '_pm' + c]) - num(r[b + '_pm' + c]) for c in ('ra', 'dec'))); S = [r for r in one if r['listed_error']]; big = [r for r in S if gap(r, 'hubble_to_webb', 'listed') > 2]; k = [r for r in big if r['gaia_dr3_pmra']]; far = max(big, key=lambda r: gap(r, 'hubble_to_webb', 'listed'))
print('  Webb and page differ by more than 2: %d of %d stars; color_spread above 1 for %d; Gaia DR3 has %d, closer to the page for %d; largest %s, %.1f' % (len(big), len(S), sum(num(r['color_spread']) > 1 for r in big), len(k), sum(gap(r, 'listed', 'gaia_dr3') < gap(r, 'hubble_to_webb', 'gaia_dr3') for r in k), far['name'], gap(far, 'hubble_to_webb', 'listed')))
print('5. GAIA DR4 where the page has no Gaia motion, or where Webb puts a star at Roman\'s place')
for g in read('gaia-dr4.csv'): r = cat[g['name']]; print('  %s  G %s  Gaia %s +- %s, %s +- %s | page %s, %s | Webb %s, %s | second test: %s' % (g['name'], g['g'], g['pmra'], g['pmra_error'], g['pmdec'], g['pmdec_error'], r['listed_pmra'], r['listed_pmdec'], r['hubble_to_webb_pmra'], r['hubble_to_webb_pmdec'], r['second_test']))
