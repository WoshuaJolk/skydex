"""recount.py : works out the numbers of the follow-up from the tables beside it (plain Python, no packages, about a second)."""
import csv, os
from math import cos, hypot, log10, radians
from statistics import quantiles
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding='utf-8'))); num = lambda s: float(s) if s else None
EIGHT = ['Fresh_008', 'Fresh_017', 'Fresh_022', 'Fresh_051', 'Fresh_095', 'Fresh_153', 'Fresh_185', 'Fresh_283']
def off(a, b): "from a to b: arcseconds east, north, total"; x, y = (b[0] - a[0]) * cos(radians(a[1])) * 3600, (b[1] - a[1]) * 3600; return x, y, hypot(x, y)
def moved(place, speed, years): return place[0] + speed[0] * years / 3.6e6 / cos(radians(place[1])), place[1] + speed[1] * years / 3.6e6

print("1. THE AUDIT'S SURVIVORS"); A = {r['name']: r for r in read('survivors.csv')}; both = [n for n in A if A[n]['both_bands'] == '1']; plain = [n for n in both if A[n]['hydrogen_line_flag'] == '0']
ASIDE = {'Pleiades': ('Fresh_006', 'Fresh_012', 'Fresh_169', 'Fresh_239'), 'before the Orion cloud': ('Fresh_047',), 'too bright': ('Fresh_027', 'Fresh_224')}        # the audit's REPORT.md, part 4
left = [n for n in plain if not any(n in v for v in ASIDE.values())]; print('  pass the hard checks %d, with both bands %d, of these without a hydrogen flag %d, not set aside by the report %d: %s' % (len(A), len(both), len(plain), len(left), ', '.join(left))); assert left == EIGHT

print('2. PLACE OF THE LIGHT AT 12 MICROMETERS (arcseconds from the star)')
for r in read('centers.csv'): print('  %s %.2f +- %.2f, at most %.2f: %s (east %+.2f, north %+.2f)' % (r['name'], float(r['distance_arcsec']), float(r['error_arcsec']), float(r['farthest_arcsec']), r['answer'], float(r['east_arcsec']), float(r['north_arcsec'])))

print('3. THE TWO WITH A BRIGHT NEIGHBOR'); W22 = {r['name']: r for r in read('at-22.csv')}; NB = {}
for r in read('neighbors.csv'): NB.setdefault(r['name'], []).append(r)
for r in read('at-12.csv'):
    n = r['name']; g = min(NB[n], key=lambda q: num(q['w3']) or 99); k = W22[n]; w3 = num(k['allwise_w3']); want = float(r['neighbor']) * 10 ** (-.4 * (w3 - float(g['w3']))); e = float(r['other_places_scatter'])
    print('  %s: neighbor AllWISE J%s, %.1f arcsec away, %.1f mag brighter at 12 micrometers' % (n, g['allwise'].lstrip('J'), float(g['distance_arcsec']), w3 - float(g['w3'])))
    print("     12 micrometers: left at the star %.2f, other places %.2f +- %.2f, highest %.2f; AllWISE's value would give %.2f (%.1f errors more)" % (float(r['at_the_star']), float(r['other_places_middle']), e, float(r['other_places_highest']), want, (want - float(r['at_the_star'])) / e))
SHIFT = 1.44; Z = [(n, float(W22[n]['magnitude_in_picture']) - float(W22[n]['allwise_w4'])) for n in ('Fresh_008', 'Fresh_017', 'Fresh_051', 'Fresh_153')]
print("  22 micrometers: the pictures' scale minus AllWISE's for the four strong stars: %s; within %.2f of %.2f" % (', '.join('%.2f' % z for _, z in Z), max(abs(z - SHIFT) for _, z in Z), SHIFT))
for n in ('Fresh_022', 'Fresh_185'): k = {a: num(b) for a, b in W22[n].items() if a != 'name'}; want = k['strength_AllWISE_would_give'] * 10 ** (-.4 * SHIFT); print("     %s: at the star %.3f +- %.3f; AllWISE's value would give %.3f (%.1f errors more)" % (n, k['strength_at_the_star'], k['error'], want, (want - k['strength_at_the_star']) / k['error']))

print('4. A WIDER CHECK FOR NEIGHBORS: at least 1 mag brighter at 12 micrometers within 25 arcsec'); hit = [n for n in A if any(num(q['w3']) and num(q['w3_error']) and float(q['distance_arcsec']) > 2 and float(q['w3']) <= float(A[n]['w3']) - 1 for q in NB[n])]
print('  among the %d: %s; among the other %d: %s' % (len(both), ', '.join(n for n in hit if n in both), len(A) - len(both), ', '.join(n for n in hit if n not in both)))

print('5. FRESH_283: A SECOND OBJECT IN THE GLARE?')
for r in read('second-object-283.csv'): print('  %s: misfit with one object %s, with two %s (largest of %s lone stars with one: %s); second object %s arcsec away, east %s, north %s, magnitude %s, %.1f percent of the star' % (r['color'], r['misfit_one_object'], r['misfit_two_objects'], r['lone_stars'], r['lone_stars_misfit_one_largest'], r['distance_arcsec'], r['second_object_east'], r['second_object_north'], r['second_object_magnitude'], 100 * float(r['share_of_the_star'])))

T = 2018 - 2010.4; S2 = [(float(r['second_object_east']), float(r['second_object_north'])) for r in read('second-object-283.csv')]; m = (sum(q[0] for q in S2) / 4, sum(q[1] for q in S2) / 4); c = next((float(r['east_arcsec']), float(r['north_arcsec']), float(r['error_arcsec'])) for r in read('centers.csv') if r['name'] == 'Fresh_283')
go = (-75.21e-3 * T, 7.11e-3 * T); w = (m[0] + go[0], m[1] + go[1]); d = hypot(w[0] - c[0], w[1] - c[1])        # the star's motion: Gaia DR3
print('  the star moved %.2f arcsec from 2010 to 2018; if the second object (middle of the four colors) stands still, it was %.1f from the star in 2010 and %.1f from the light at 12 micrometers (%.1f errors); if it moves along, %.1f' % (hypot(*go), hypot(*w), d, d / c[2], hypot(m[0] - c[0], m[1] - c[1])))

print('6. FRESH_008: DOES IT MOVE WITH THE SCORPIUS-CENTAURUS GROUP?'); speed = lambda r: (4.74 * float(r['pmra']) / float(r['parallax']), 4.74 * float(r['pmdec']) / float(r['parallax'])); M = {r['gaia_edr3']: speed(r) for r in read('group-members.csv') if r['parallax']}
span = lambda v: (quantiles(v, n=20)[0] - 1, quantiles(v, n=20)[-1] + 1); E, N = span([v[0] for v in M.values()]), span([v[1] for v in M.values()]); same = lambda v: E[0] <= v[0] <= E[1] and N[0] <= v[1] <= N[1]
F = {r['gaia_dr3']: r for r in read('field-stars-008.csv') if float(r['parallax']) / float(r['parallax_error']) > 8}; me = F.pop(A['Fresh_008']['gaia_dr3']); with_it = [i for i in F if same(speed(F[i]))]; new = [i for i in with_it if i not in M]; rest = len(F) - (len(with_it) - len(new))
print('  %d members; Fresh_008 %.1f and %.1f km/s, on the member list: %s, moves with them: %s; other stars at its distance %d, with the same motion %d, not on the list %d of %d = %.1f in 100' % (len(M), *speed(me), A['Fresh_008']['gaia_dr3'] in M, same(speed(me)), len(F), len(with_it), len(new), rest, 100 * len(new) / rest))

print('7. HEPHAISTOS D'); STAR, SPEED = (351.9637283640838, 5.107261950673839), (-30.673711508561695, -21.611354308043072)        # Gaia DR3 2660349163149053824, year 2016, milliarcseconds a year
WEBB = (351.9638354, 5.1074602); LOTSS, LE = (351.963351274027, 5.10780249370254), (.907, .504)        # galaxy at 10 micrometers: Zackrisson and others 2026, arXiv 2607.09460; radio source ILTJ232751.20+050628.0
for year, what in ((2010.4, "WISE's pictures"), (2025.57, "Webb's pictures")): print("  Webb's galaxy from the star in the year of %s: %.2f east, %.2f north, %.2f in all" % (what, *off(moved(STAR, SPEED, year - 2016), WEBB)))
g = off(moved(STAR, SPEED, 2010.4 - 2016), WEBB); r = next(r for r in read('hephaistos-12-micron.csv') if r['name'] == 'Hephaistos D'); d = hypot(float(r['east']) - g[0], float(r['north']) - g[1]); print('  light at 12 micrometers from the star: %s east, %s north, error %s; %.2f from the galaxy = %.1f errors; %.2f along the line to it, %.2f off it' % (r['east'], r['north'], r['error'], d, d / float(r['error']), (float(r['east']) * g[0] + float(r['north']) * g[1]) / g[2], abs(float(r['east']) * g[1] - float(r['north']) * g[0]) / g[2]))
print("  LoTSS source from Webb's galaxy: %.2f east, %.2f north, %.1f in all (its own errors %.1f and %.1f)" % (*off(WEBB, LOTSS), *LE))

print("8. THE GALAXY BEHIND FRESH_017"); G = read('galaxies.csv'); P = [r for r in G if r['near'] == 'Fresh_017']; c = next((float(r['east_arcsec']), float(r['north_arcsec'])) for r in read('centers.csv') if r['name'] == 'Fresh_017'); flux = lambda m: 10 ** (-.4 * float(m)); YEARS = 2016 - 2010.4; go = (32.82e-3 * YEARS, -34.47e-3 * YEARS)        # the star's motion since WISE's pictures: Gaia DR3
for what in ('halfway', 'g', 'r', 'i', 'z'):
    w = [1 if what == 'halfway' else flux(p[what]) for p in P]; e, n = (sum(x * float(p[k]) for x, p in zip(w, P)) / sum(w) + v for k, v in zip(('east_arcsec', 'north_arcsec'), go)); print('  middle of its two pieces (%s): %.2f east, %.2f north of the star in 2010; %.2f from the light at 12 micrometers' % ('halfway' if what == 'halfway' else 'by light in ' + what, e, n, hypot(e - c[0], n - c[1])))
share = next(1 - float(r['star_share_at_12um']) for r in read('centers.csv') if r['name'] == 'Fresh_017'); W3 = {r['allwise'].lstrip('J'): r['w3'] for r in read('neighbors.csv')}
energy = lambda r, w3: 31.674 * flux(w3) / 11.56 / (3631 * r / .642)        # WISE's zero point 31.674 Jy at 11.56 micrometers, r on the AB scale at 0.642
rr = sum(flux(p['r']) for p in P); print('  r = %.1f in all; heat at 12 micrometers over red light, in energy: %.2f' % (-2.5 * log10(rr), share * energy(rr, W22['Fresh_017']['allwise_w3'])))
for q in G:
    if q['near'] != 'Fresh_017': print('  the same for the galaxy beside %s: %.2f' % (q['near'], energy(flux(q['r']), W3[q['piece'].lstrip('J')])))
