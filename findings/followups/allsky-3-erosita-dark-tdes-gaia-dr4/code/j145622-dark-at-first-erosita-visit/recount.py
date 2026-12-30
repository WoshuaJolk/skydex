"""Counts the photons of eROSITA's first visit to J145622 again, and the dates and factors of this follow-up.

    python3 recount.py        plain Python 3, no packages, a few seconds

Reads photons.csv, places.csv, neighbors.csv, visits.csv and j064449.csv beside it.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PEAK = 58673.0            # day of Gaia's brightest look (first follow-up on the page)
BEFORE, AFTER = 58661.2, 58710.3      # the looks before and after it (gaia_hostsub.ecsv of the same follow-up)
REDSHIFT = 0.093          # eRO-ExTra, from a spectrum
PER_LIGHT = 1.074e12      # photons per second for 1 erg/s/cm2, the factor of both eROSITA catalogs
AUGUST = 6.09752e-13      # light of 15 August 2020 in eRO-ExTra
CIRCLE, INNER, OUTER, MASK = 30, 90, 240, 45      # arcseconds


def read(name):
    return list(csv.DictReader(open(os.path.join(HERE, name), encoding='utf-8')))


def poisson_up_to(n, mean):
    term = total = math.exp(-mean)
    for k in range(1, n + 1):
        term *= mean / k
        total += term
    return total


def limit(n, background, chance=0.0027):
    """The light that would give so few photons only in 27 of 10,000 cases (99.7 percent)."""
    low, high = 0.0, 500.0
    for _ in range(100):
        middle = (low + high) / 2
        low, high = (middle, high) if poisson_up_to(n, middle + background) > chance else (low, middle)
    return low


photons, neighbors = {}, {}
for r in read('photons.csv'):
    photons.setdefault(r['place'], []).append((float(r['east_arcsec']), float(r['north_arcsec']), int(r['energy_ev']), float(r['day_mjd'])))
for r in read('neighbors.csv'):
    neighbors.setdefault(r['place'], []).append((float(r['east_arcsec']), float(r['north_arcsec'])))


def count(place):
    """Photons in the circle, and the background there, from a ring without its known sources."""
    near = neighbors.get(place, [])
    free = lambda x, y: INNER < math.hypot(x, y) < OUTER and all(math.hypot(x - a, y - b) > MASK for a, b in near)
    ring = sum(free(x, y) for x, y, _, _ in photons[place])
    steps = [-OUTER + 3 * k for k in range(161)]
    area = 9 * sum(free(x, y) for x in steps for y in steps)
    share = math.pi * CIRCLE ** 2 / area
    inside = [p for p in photons[place] if math.hypot(p[0], p[1]) < CIRCLE]
    return inside, ring * share, share, free


places = read('places.csv')
target, listed = places[0], places[1:]
result = []
for r in listed:
    inside, background, _, _ = count(r['place'])
    result.append((r, len(inside), background, (len(inside) - background) / float(r['photons_by_the_list'])))
order = sorted(x[3] for x in result)
usual = (order[4] + order[5]) / 2       # the usual share of a source's photons that falls into the circle

print('THE TEST: ten listed sources of the same tile (usual share in the circle %.2f)' % usual)
print('  source                    photons  background  by the list  ours   agrees   inner 30 of 120 arcseconds')
agree = 0
for r, n, b, _ in result:
    mine, theirs = (n - b) / usual, float(r['photons_by_the_list'])
    ok = abs(mine - theirs) < max(0.25 * theirs, 2 * math.sqrt(n) / usual)
    agree += ok
    wide = sum(math.hypot(p[0], p[1]) < 120 for p in photons[r['place']]) - 16 * b
    print('  %-24s %5d %10.1f %11.1f %8.1f   %-5s %10.0f in 100' % (r['place'], n, b, theirs, mine, 'yes' if ok else 'no', 100 * (n - b) / wide))
print('  agree: %d of 10, the mark was 8' % agree)

inside, background, share, free = count(target['place'])
seconds = float(target['seconds_in_view'])
expected = AUGUST * PER_LIGHT * seconds * usual
most = limit(len(inside), background)
print('\nTHE FIRST VISIT TO J145622')
print('  %d photons in the circle, background %.1f, %.0f seconds in view' % (len(inside), background, seconds))
print('  the light of August 2020 would have given %.0f' % expected)
print('  at most %.1f photons from the source (99.7 percent), that is %.1e erg/s/cm2' % (most, most / usual / seconds / PER_LIGHT))
print('  at least %.1f times weaker than in August 2020 (%.1f to %.1f with the error of August)' % (
    expected / most, expected / most * (1 - 0.0651375 / 0.609752), expected / most * (1 + 0.0651375 / 0.609752)))
soft = sum(e < 600 for _, _, e, _ in inside)
print('  below 0.6 keV: %d of the %d, background %.1f' % (soft, len(inside), share * sum(free(x, y) and e < 600 for x, y, e, _ in photons[target['place']])))
print('  the first pass alone would have given %.0f photons without the limit of the circle; the second release lists 103 +- 11 for three passes' % (expected / usual))
days = [p[3] for p in photons[target['place']]]
print('  photons came from MJD %.1f to %.1f (13 to 18 February 2020)' % (min(days), max(days)))
print('  the five photons, in keV:', ', '.join('%.2f' % (e / 1000) for e in sorted(e for _, _, e, _ in inside)))

print('\nTHE VISITS (days after the optical peak, MJD %.0f)' % PEAK)
visits = read('visits.csv')
for r in visits:
    d = float(r['day_mjd']) - PEAK
    print('  %s  %s  %5.1f days, at rest %5.1f   %s %s  %s' % (r['visit'], r['date'], d, d / (1 + REDSHIFT), r['light_1e-13'], ('+- ' + r['error']) if r['error'] else '', r['kind']))
light = {r['visit']: float(r['light_1e-13']) for r in visits if r['error']}
faint = float(visits[3]['error'])
print('  from the second to the third visit: weaker by a factor of %.1f (%.0f to %.0f with the error of the third)' % (
    light['2'] / light['3'], light['2'] / (light['3'] + faint), light['2'] / (light['3'] - faint)))
first, second = (float(r['day_mjd']) for r in (visits[0], visits[2]))
print('  if the true peak lies anywhere between the looks before and after: %.0f to %.0f days at rest' % (
    (first - AFTER) / (1 + REDSHIFT), (second - BEFORE) / (1 + REDSHIFT)))

print('\nJ064449 IN THE SAME CATALOG')
for r in read('j064449.csv'):
    print('  %s  %s  %s %s  %s' % (r['visit'], r['date'], r['light_1e-13'], ('+- ' + r['error']) if r['error'] else '', r['kind']))
