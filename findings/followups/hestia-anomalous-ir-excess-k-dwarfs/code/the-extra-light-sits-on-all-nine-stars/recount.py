"""recount.py : counts the numbers of the follow-up again from the attached tables (plain Python, no packages)."""
import csv, math, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
LIST = {r['name']: r for r in read('stars-list.csv')}; CENTER = {r['name']: r for r in read('centers.csv')}; USED = {r['name']: r for r in read('stars.csv')}
without_star = lambda w1, w: -2.5 * math.log10(10 ** (-.4 * w) - 10 ** (-.4 * (w1 - .05)))      # magnitude of the extra light
def chance(distance, error, true):
    "chance to measure at most this distance when the light truly stands 'true' arcseconds away (errors of the same size in both directions)"
    x, half = (distance / error) ** 2 / 2, (true / error) ** 2 / 2; total = 0; weight = math.exp(-half); term = math.exp(-x); tail = term
    for j in range(200): total += weight * (1 - tail); weight *= half / (j + 1); term *= x / (j + 1); tail += term
    return total
def farthest(distance, error):
    d = max(distance, 1.1774 * error); a, b = 0, d + 6 * error
    for _ in range(60): m = (a + b) / 2; a, b = (m, b) if chance(d, error, m) > .05 else (a, m)
    return a
at_least = lambda mean, k: 1 - sum(math.exp(-mean) * mean ** i / math.factorial(i) for i in range(k))

print('1. THE NINE'); G = {'hot': [], 'cool': []}
for name, r in LIST.items():
    w1, w3, w4 = (float(r[k]) for k in ('w1', 'w3', 'w4')); m, color = without_star(w1, w3), without_star(w1, w3) - without_star(w1, w4); c = CENTER[name]; d, e = float(c['distance_arcsec']), float(c['error_arcsec']); far = farthest(d, e); g = 'hot' if color < 1.8 else 'cool'; G[g].append((m, color, d, far))
    print('  %-20s extra light: magnitude %.2f, W3-W4 %.2f (%s), %s errors strong; %.2f +- %.2f arcseconds away (%.1f errors), farthest %.2f' % (name, m, color, g, c['strength_in_errors'], d, e, d / e, far))
print('  ordinary stars in each picture: %s to %s; shifts of the pictures up to %.2f arcseconds' % (min(int(r['ordinary_stars']) for r in USED.values()), max(int(r['ordinary_stars']) for r in USED.values()), max(math.hypot(float(r['shift_x_arcsec']), float(r['shift_y_arcsec'])) for r in USED.values())))

D1 = {r['gaia_dr3']: float(r['frac_W3_on_star']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'd1-sed-screen', 'd1_survivors_21.csv')))}
print('  share of the light on the star in the table of the D1 note: %.2f to %.2f' % (min(D1[k] for k in LIST), max(D1[k] for k in LIST)))

print('2. THE COUNT'); C = read('circles.csv'); A = math.pi; SKY = 41252.96 * (1 - math.sin(math.radians(20))); lot = [c for c in C if c['circle'].startswith('lot')]; nine = [c for c in C if c['circle'].startswith('nine')]
print('  %d circles by lot, %.1f stars per square degree, %.0f over the sky farther than 20 degrees from the plane' % (len(lot), sum(int(c['stars']) for c in lot) / len(lot) / A, sum(int(c['stars']) for c in lot) / len(lot) / A * SKY))
def expected(circles, g, radius): return sum(int(c[g + '_group']) * int(c['stars']) for c in circles) / len(circles) / A ** 2 * SKY * math.pi * (radius / 3600) ** 2
near, near9 = 0, 0
for g, Q in G.items():
    r = max(q[3] for q in Q); a = expected(lot, g, r); near += a; near9 += expected(nine, g, r)
    print('  %-4s %d stars; %.1f such sources per square degree (halves: %.1f and %.1f); expected behind all stars within 2 arcseconds %.1f, within %.2f arcseconds %.2f' % (g, len(Q), *(sum(int(c[g + '_group']) for c in S) / len(S) / A for S in (lot, lot[:20], lot[20:])), expected(lot, g, 2), r, a))
print('  together %.1f and %.2f; from the circles around the nine %.2f and %.2f' % (expected(lot, 'hot', 2) + expected(lot, 'cool', 2), near, expected(nine, 'hot', 2) + expected(nine, 'cool', 2), near9))
for x in (near, near9): print('  with %.2f expected: chance of one or more %.0f, two or more %.0f, three or more %.1f in 100' % (x, *(100 * at_least(x, k) for k in (1, 2, 3))))
print('  the page: 5.6e-4 galaxies per square arcsecond, so %.0f per square degree, and %.1f in 100 stars have one within 2 arcseconds' % (5.6e-4 * 3600 ** 2, 100 * 5.6e-4 * math.pi * 4))

print('3. TESTS'); M = read('made-up.csv'); n = Counter(r['answer'] for r in M); print('  made-up galaxies:', dict(n), 'of', len(M), '= %.0f in 100 beside, %.0f on the star; farther out than 0.8 arcseconds: %d, of them "on the star" %d' % (100 * n['beside'] / len(M), 100 * n['on the star'] / len(M), sum(float(r['true_distance']) > .8 for r in M), sum(float(r['true_distance']) > .8 and r['answer'] == 'on the star' for r in M)))
other = 0
for g, Q in G.items():
    top = max(q[2] for q in Q); names = [k for k, r in LIST.items() if (without_star(float(r['w1']), float(r['w3'])) - without_star(float(r['w1']), float(r['w4'])) < 1.8) == (g == 'hot')]; L = [r for r in M if r['star'] in names]; s = sum(float(r['distance']) <= top for r in L); other += expected(lot, g, 2) * s / len(L)
    print('  %-4s made-up galaxies that came out as near as the group\'s farthest star (%.2f): %d of %d' % (g, top, s, len(L)))
print('  so counted another way, %.2f chance objects are expected to look as near as the nine do' % other)
D = Counter(r['answer'] for r in read('disks.csv')); print('  stars with known disks:', dict(D), 'and %d lost at the edge of its picture' % (40 - sum(D.values())))
h = next(r for r in read('hephaistos.csv') if r['name'] == 'Hephaistos D'); galaxy = (351.9638354, 5.1074602)       # Webb, 10 micrometers: Zackrisson and others 2026 (arXiv 2607.09460), table A1
# The star moves, so its place is taken for 2010.4, the year of WISE's pictures (Gaia DR3: place of 2016, motion in milliarcseconds a year). The first version of this file took the star's place of 2025
star = (351.9637283640838, 5.107261950673839); motion = (-30.6737, -21.6114); years = 2010.4 - 2016; c = math.cos(math.radians(star[1])); star = (star[0] + motion[0] * years / 3.6e6 / c, star[1] + motion[1] * years / 3.6e6)
east, north = 3600 * (galaxy[0] - star[0]) * c, 3600 * (galaxy[1] - star[1]); apart = math.hypot(float(h['east']) - east, float(h['north']) - north)
print('  Hephaistos D: %s east, %s north, error %s; Webb\'s galaxy in 2010 %.2f east, %.2f north; %.2f apart = %.1f errors' % (h['east'], h['north'], h['error'], east, north, apart, apart / float(h['error'])))
print('  measured again (again.csv):')
apart = []
for r in read('again.csv'):
    c = CENTER[r['gaia_dr3']]; east, north = float(r['east_arcsec']), float(r['north_arcsec']); a, b = float(c['east_arcsec']), float(c['north_arcsec']); apart.append(math.hypot(east - a, north - b))
    print('    %s, %s: %s arcseconds from the star (from its two numbers %.2f), ours %.2f; the two places lie %.2f apart; our columns as in centers.csv: %s' % (r['gaia_dr3'], r['measured_by'], r['distance'], math.hypot(east, north), float(c['distance_arcsec']), apart[-1], abs(float(r['our_east']) - a) < .002 and abs(float(r['our_north']) - b) < .002 and abs(float(r['our_distance']) - float(c['distance_arcsec'])) < .006))
print('    %d places of %d stars, farthest apart %.2f' % (len(apart), len({r['gaia_dr3'] for r in read('again.csv')}), max(apart)))

print('4. CHART'); T = {r['star']: r for r in read('chart.csv')}
print('  chart.csv holds the same values:', all(abs(float(T[k]['distance']) - float(c['distance_arcsec'])) < .006 and abs(float(T[k]['error']) - float(c['error_arcsec'])) < .006 and abs(float(T[k]['farthest']) - farthest(float(c['distance_arcsec']), float(c['error_arcsec']))) < .008 and abs(float(T[k]['magnitude_of_extra_light']) - without_star(float(LIST[k]['w1']), float(LIST[k]['w3']))) < .006 for k, c in CENTER.items()))
