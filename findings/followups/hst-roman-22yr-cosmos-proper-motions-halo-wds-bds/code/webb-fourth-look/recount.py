"""recount.py : works out the numbers of the follow-up from the tables beside it (plain Python, no packages, about a second)."""
import csv, json, math, os
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name)))); num = lambda s: float(s) if s else None
M = {k: v for f in ('measurements.json', 'test-cases.json') for k, v in json.load(open(os.path.join(HERE, f))).items()}; START, ROMAN = 2004.35, 2026.84
def verdict(s):
    "the rule, fixed before the look. s: name, provenance, in Gaia, Hubble source found, listed motion east and north, Webb's pictures (filter, year, program, distance from the expected place, distance of the nearest source from the old place, place against the old one), years of Hubble and Roman"
    n, p, g, hubble, a, d, w, start, end = s
    if not hubble: return 'no picture'
    if any(x[4] is not None and x[4] < .10 for x in w): return 'star left behind'
    q = [(x[5][0] * a + x[5][1] * d) / (a * a + d * d) / (x[1] - start) for x in w if x[3] is not None and x[3] < .15]
    if q and sum(q) / len(q) > 1.09: return "at Roman's place"
    return 'on its way' if any(x[3] is not None and x[3] < .06 for x in w) else 'no source'
def count(title, S):
    c = {}
    for s in S: v = verdict(s); c[v] = c.get(v, 0) + 1
    c.pop('no picture', 0); n = sum(c.values()); print('  %-46s %4d: %s' % (title, n, ', '.join('%s %d (%.1f%%)' % (k, v, 100 * v / n) for k, v in sorted(c.items(), key=lambda q: -q[1])))); return c
def mid(x): m = median(x); s = 1.4826 * median(abs(y - m) for y in x); return '%+.2f +- %.2f (scatter %.2f, %d stars)' % (m, 1.2533 * s / len(x) ** .5, s, len(x))

print('1. THE TEST BEFORE THE LOOK'); count('real moving stars', M['P1']); count('made-up false movers', M['P2']); count('  close ones, 0.25 to 0.65 arcsec', M['P3a'] + M['P3b']); count('standing stars with an empty old place', [s for s in M['P4'] if any(x[3] is not None for x in s[6])])
print('2. THE LIST, jumps of 0.25 arcseconds or more'); L = [s for s in M['list658'] if math.hypot(s[4], s[5]) * (ROMAN - START) / 1000 >= .25]; T = read('stars.csv'); by = {r['hst_number_rom_id']: r for r in T}
for title, k in (('all', lambda q: True), ('new to Skydex', lambda q: q['page_provenance'] == 'new_to_skydex'), ('new and not in Gaia', lambda q: q['page_provenance'] == 'new_to_skydex' and q['in_gaia'] != 'True')):
    S = [s for s in L if k(by[s[0]])]; c = count(title, S); eye = [by[s[0]]['look_at_the_picture'] for s in S if verdict(s) == 'no source']; there = sum(e.startswith('there') for e in eye)
    print("      %d stars; on a Webb picture %d; at the expected place %d by the rule and %d by eye (%d only roughly); outside the pictures %d; places disagree %d" % (sum(1 for r in T if k(r)), len(S) - eye.count('outside') - sum(verdict(s) == 'no picture' for s in S), c['on its way'], there, eye.count('there, roughly'), eye.count('outside'), c.get("at Roman's place", 0)))
short = 36 / 44; seen = 322; print('  a wrong pair, if one star is left behind in %.0f of 100: at most 1 in %.0f of the %d, 1 in %.0f of the 130 new ones (95%%)' % (100 * short, seen * short / 3.0, seen, 130 * short / 3.0))
e = [verdict(q) for q in M['P4'] if any(x[3] is not None and x[3] < .15 for x in q[6])]; hidden = 6.3 * (e.count('on its way') + e.count("at Roman's place")) / e.count("at Roman's place")        # 6.3: the most that may lie behind two cases seen (95%)
print('  a source of 2004 that was never real: 2 seen at Roman\'s place, so at most %.1f in all = %.1f in 100' % (hidden, 100 * hidden / 326))
for n in ('179_6405', '429_1167'): print('  %s, place against the old one in each picture:' % n, '; '.join('%s/%s %.0f, %.0f' % (x[0], x[2], *x[5]) for x in next(s for s in L if s[0] == n)[6] if x[5]))

print('3. MOTIONS AGAINST GAIA DR4, milliarcseconds a year'); G = read('comparison-stars.csv'); d = lambda r, k, c: num(r[k + '_pm' + c]) - num(r['gaia_pm' + c])
A = [r for r in G if r['webb_pmra']]
for t, k in (('list', 'listed'), ('Webb', 'webb')): print('  %s minus Gaia: RA %s; Dec %s' % (t, mid([d(r, k, 'ra') for r in A]), mid([d(r, k, 'dec') for r in A])))
B = [r for r in A if r['first_list_pmra']]
for t, k in (('list', 'listed'), ('first list', 'first_list'), ('Webb', 'webb')): print('    stars in all: %s minus Gaia: RA %s; Dec %s' % (t, mid([d(r, k, 'ra') for r in B]), mid([d(r, k, 'dec') for r in B])))
def own(x, e):
    "the error that is left when Gaia's own errors are taken off"
    m = median(x); lo, hi = 0, 5
    for _ in range(50): z = (lo + hi) / 2; lo, hi = (z, hi) if median(abs(v - m) / math.hypot(z, u) for v, u in zip(x, e)) > .6745 else (lo, z)
    return z
for c in ('ra', 'dec'): print("  error of Webb's motions without Gaia's share, pm%s: %.2f" % (c, own([d(r, 'webb', c) for r in A], [num(r['gaia_pm' + c + '_error']) for r in A])))
print("4. WHERE DOES THE SHIFT COME FROM? What has to be added to the listed pmra, by the list's own rom_rms_mas and by the number of Roman detections"); P = read('roman-places.csv'); Q = [r for r in T if r['webb_pmra']]
add = {'Gaia': (G, lambda r: -d(r, 'listed', 'ra')), 'Webb': (Q, lambda r: num(r['webb_pmra']) - num(r['listed_pmra'])), 'first list, same Roman pictures': (P, lambda r: -num(r['roman_ra_mas']) / 22.49)}; bright = lambda r: num(r.get('i814', '0')) < 22        # all of Gaia's stars are bright
rms = lambda r: num(r['roman_rms_mas']); n = lambda r: int(r['roman_detections']); repair = lambda r: math.sqrt(max(rms(r) ** 2 - 7.5 ** 2, 0)) / 22.49
bins = [('rms below 11', lambda r: rms(r) < 11), ('rms 11 to 18', lambda r: 11 <= rms(r) < 18), ('rms 18 to 30', lambda r: 18 <= rms(r) < 30), ('rms 30 or more', lambda r: rms(r) >= 30)]
counts = [('5 or fewer detections', lambda r: n(r) <= 5), ('6 or 7', lambda r: 6 <= n(r) <= 7), ('8 or 9', lambda r: 8 <= n(r) <= 9), ('10 or 11', lambda r: 10 <= n(r) <= 11), ('12 or more', lambda r: n(r) >= 12)]
for title, side, B4 in (('brighter than I814 = 22', bright, bins + counts), ('fainter', lambda r: not bright(r), bins)):
    print('  ' + title)
    for t, k in B4:
        for ref, (R, a) in add.items():
            x = [a(r) for r in R if side(r) and k(r)]
            if len(x) > 4: print('    %-21s %-32s %s%s' % (t, ref, mid(x), '' if side is bright else '; size alone %.2f; up %d, down %d' % (median(abs(v) for v in x), sum(v > 0 for v in x), sum(v < 0 for v in x))))
print('  the repair, brighter than I814 = 22: add the square root of (rom_rms_mas^2 - 7.5^2) / 22.49 to pmra')
for ref, (R, a) in add.items(): x = [(a(r), a(r) - repair(r)) for r in R if bright(r)]; print('    %-32s before %s; after %s' % (ref, mid([v[0] for v in x]), mid([v[1] for v in x])))
R, a = add['Webb']; v = [(abs(a(r)), abs(a(r) - repair(r))) for r in R if bright(r)]; print('    star by star against Webb, %d stars: off by more than 1 mas a year before %d, after %d; worse by more than 0.2 after it: %d' % (len(v), sum(b > 1 for b, c in v), sum(c > 1 for b, c in v), sum(c - b > .2 for b, c in v)))
h = by['198_17053']; big = max(Q, key=lambda r: abs(add['Webb'][1](r))); print("  HWD-3: pmra %s in the list, %s by Webb; the largest difference between Webb and the list, %s: %.0f milliarcseconds in 22.49 years" % (h['listed_pmra'], h['webb_pmra'], big['hst_number_rom_id'], 22.49 * abs(add['Webb'][1](big))))
print('  Dec, all: Webb %s' % mid([num(r['webb_pmdec']) - num(r['listed_pmdec']) for r in Q])); print('  RA, all: Webb %s' % mid([num(r['webb_pmra']) - num(r['listed_pmra']) for r in Q]))
print("5. WHERE THE SHIFT SITS: the list minus the first list, milliarcseconds"); 
for t, k in (("Roman's place, RA ", 'roman_ra_mas'), ("Roman's place, Dec", 'roman_dec_mas'), ("Hubble's place after the tie to the galaxies, RA ", 'hubble_ra_mas'), ("Hubble's place after the tie to the galaxies, Dec", 'hubble_dec_mas')): print('  %s %s' % (t, mid([num(r[k]) for r in P])))
faint = [r for r in P if num(r['i814']) > 22]; print('  fainter than I814 = 22, Roman: RA %s; Dec %s' % (mid([num(r['roman_ra_mas']) for r in faint]), mid([num(r['roman_dec_mas']) for r in faint])))
print("  the page's own galaxies scatter by 1.084 in RA and 0.786 in Dec: %.0f milliarcseconds more in RA" % (22.49 * (1.084 ** 2 - .786 ** 2) ** .5)); print('  single precision at RA 150 degrees: steps of %.0f milliarcseconds; at Dec 2 degrees: %.1f' % (2 ** -16 * 3.6e6, 2 ** -22 * 3.6e6))
print('5b. NEW MOTIONS'); both = [r for r in Q if r['first_list_pmra']]
for t, a, b in (('list minus first list', 'listed', 'first_list'), ('Webb minus first list', 'webb', 'first_list')): print('  %s: RA %s; Dec %s' % (t, *(mid([num(r[a + '_pm' + c]) - num(r[b + '_pm' + c]) for r in both]) for c in ('ra', 'dec'))))
f2 = [r for r in both if num(r['i814']) > 22]; print('  fainter than I814 = 22, Webb minus first list: RA %s; Dec %s' % tuple(mid([num(r['webb_pm' + c]) - num(r['first_list_pm' + c]) for r in f2]) for c in ('ra', 'dec')))
print('  stars with a motion from Webb: %d; with Hubble\'s day %d; only from Webb (not in the first list) %d; pictures of one star lie apart by %.1f in the middle, more than 3 for %d' % (len(Q), sum(r['hubble_year'] != '' for r in Q), len(Q) - len(both), median(num(r['webb_spread']) for r in Q if int(r['webb_pictures']) > 1), sum(num(r['webb_spread']) > 3 for r in Q)))
