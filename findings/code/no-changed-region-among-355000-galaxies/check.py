#!/usr/bin/env python3
"""Counts the numbers of the entry again: regions of galaxies that all give off too much heat, and what hides in the holes.
Plain Python 3, no packages, no network. License: Apache-2.0."""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))

def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))

def number(text):
    try:
        return float(text)
    except ValueError:
        return None

ok = bad = 0
def show(what, got, said):
    global ok, bad
    good = abs(got - said) < 1e-9
    ok, bad = ok + good, bad + (not good)
    print(f"{'ok ' if good else 'NOT'} {what}: {got:g}" + ('' if good else f' (the entry says {said:g})'))

print('1. The count')
with open(os.path.join(HERE, 'counts.json')) as f:
    counts = json.load(f)
said = {('too warm', 65): (15200, 4.9, 6.8, 31), ('too warm', 130): (30475, 4.7, 6.0, 86),
        ('too warm', 260): (43786, 4.6, 5.1, 3), ('too warm', 520): (5766, 3.5, 4.9, 31),
        ('too dim', 130): (25923, 4.6, 5.8, 69), ('too dim', 260): (5302, 4.3, 5.5, 64),
        ('too dim', 520): (519, 3.5, 5.8, 20)}
least = 1.0
for c in counts:
    key = (c['kind'], c['radius_million_light_years'])
    balls, high, bar, times = said[key]
    pushes = [p for p in c['highest_in_shuffled_skies'] if p is not None]
    name = f'{key[0]}, {key[1]} million light-years'
    mark = max(max(pushes), c['highest_cold'])
    reached = sum(p >= c['highest_real'] for p in pushes)
    show(name + ', balls', c['balls'], balls)
    show(name + ', highest in the real sky', round(c['highest_real'], 1), high)
    show(name + ', what a find must pass', round(mark, 1), bar)
    show(name + ', shuffled skies as high', reached, times)
    least = min(least, reached / len(c['highest_in_shuffled_skies']))
    if c['highest_real'] > mark:
        print('    ABOVE THE MARK')
show('balls, too warm', sum(c['balls'] for c in counts if c['kind'] == 'too warm'), 95227)
show('balls, too dim', sum(c['balls'] for c in counts if c['kind'] == 'too dim'), 31744)
show('chance that the best of seven counts is as odd, one in', round(1 / (1 - (1 - (3 + 1) / 200) ** 7)), 8)
w80 = [c for c in counts if c['kind'] == 'too warm' and c['radius_million_light_years'] == 260][0]
show('strength of the highest warm ball of 260 million light-years, percent', round(w80['strength_percent'], 2), 0.14)

print('2. The planted balls (found of 60)')
planted = table('planted.csv')
zones = ['to 1.4', '1.4 to 2.8', '2.8 to 4.0', '4.0 to 5.2']
said = {(130, 3): [57, 36], (130, 10): [60, 57], (260, 1): [58, 20, 0, 0], (260, 3): [60, 51, 14, 0],
        (260, 10): [60, 59, 54, 37], (520, 1): [60, 49, 24, 2], (520, 3): [60, 59, 54, 41], (520, 10): [60, 60, 60, 58]}
for (radius, share), want in said.items():
    for zone, w in zip(zones, want):
        got = [p for p in planted if p['kind'] == 'too warm' and int(p['radius_million_light_years']) == radius
               and abs(float(p['share_of_starlight_percent']) - share) < 1e-6 and p['temperature_kelvin'] == '300'
               and float(p['stretched']) == 1 and p['distance_billion_light_years'] == zone]
        assert len(got) == 1 and got[0]['planted'] == '60', (radius, share, zone, len(got))
        show(f'{radius} million light-years, {share} %, {zone} billion', int(got[0]['found']), w)

for zone, w in zip(zones, [57, 60]):
    got = [p for p in planted if p['kind'] == 'too dim' and p['radius_million_light_years'] == '260'
           and float(p['share_of_starlight_percent']) == 20 and float(p['stretched']) == 1 and p['distance_billion_light_years'] == zone]
    assert len(got) == 1 and got[0]['planted'] == '60'
    show(f'too dim, 260 million light-years, a fifth missing, {zone} billion', int(got[0]['found']), w)

print('3. The holes')
holes = table('holes.csv')
bootes = [h for h in holes if h['name'].startswith('Bootes')]
rest = [h for h in holes if not h['name'].startswith('Bootes') and not h['not_judged_because']]
for h, (n, usual, full, share, worst) in zip(bootes, [(732, 773, 16200, 0.6, 5), (221, 228, 2700, 1.6, 9)]):
    show(h['name'] + ', sources', int(h['sources']), n)
    show(h['name'] + ', usual', round(float(h['sources_usual'])), usual)
    show(h['name'] + ', if full, to the nearest hundred', round(float(h['sources_if_full_150K']), -2), full)
    show(h['name'] + ', hidden at most, percent', round(100 * float(h['hidden_share_at_most_95']), 1), share)
    show(h['name'] + ', if every source were one, percent', round(100 * float(h['share_if_every_source_were_one'])), worst)
show('other holes judged', len(rest), 1157)
for limit, w in ((0.1, 185), (0.2, 773), (0.5, 1125)):
    show(f'holes that can hide at most {limit:g} of the usual number', sum(float(h['hidden_share_at_most_95']) <= limit for h in rest), w)
volume = sum(4 / 3 * math.pi * float(h['radius_mpc']) ** 3 for h in rest if float(h['hidden_share_at_most_95']) <= 0.2)
show('those with at most a fifth, together as one ball with a radius of so many million light-years',
     round((volume * 3 / 4 / math.pi) ** (1 / 3) * 3.2616, -1), 570)

print('4. The odd holes and the false sources')
odd = table('odd-holes.csv')
mark = 0.01 / (len(rest) + len(bootes))      # 1 in 100 for all judged holes together
show('holes with more sources than chance allows', sum(float(h['chance_of_so_many']) < mark for h in rest), 20)
total = sum(int(h['sources']) for h in odd); near = sum(int(h['near_mars_saturn_asteroids_comet']) for h in odd)
moon = sum(int(h['rest_touched_by_moonlight_at_12_microns']) for h in odd); usual = sum(float(h['sources_usual']) for h in odd)
show('sources in them', total, 5617); show('near Mars, Saturn, the asteroids or the comet', near, 4817)
show('of the others marked by moonlight', moon, 576); show('left', total - near - moon, 224); show('usual', round(usual), 447)
bodies = table('false-sources.csv')
for b, (name, n, reach) in zip(bodies, [('Mars', 1103, .42), ('Vesta', 496, .09), ('Saturn', 267, .21), ('Hygiea', 244, .06), ('29P', 84, .03), ('Herculina', 44, .03)]):
    assert name in b['body'], b['body']
    show(name + ', false sources', int(b['false_sources']), n)
    show(name + ', 90 percent within, degrees', float(b['reach_deg_90_percent']), reach)
show('false sources in the six groups', sum(int(b['false_sources']) for b in bodies), 2238)
print('5. How much space was judged, and how often it can begin')
# flat universe, 70 kilometers a second per million parsecs, 0.3 matter. x: 1 + redshift
H, OM = 70 / 299792.458, 0.3
STEP = 0.0005
far, age = [0.0], []
size = lambda x: 2 / (3 * math.sqrt(1 - OM)) * 9.7779 / 0.7 * math.asinh(math.sqrt((1 - OM) / OM) * x ** -1.5)      # age in billion years
speed = lambda x: 1 / math.sqrt(OM * x ** 3 + 1 - OM)
for i in range(16000):
    a, b = 1 + i * STEP, 1 + (i + 1) * STEP
    far.append(far[-1] + STEP * (speed(a) + speed(b)) / 2 / H)
def distance(z):      # in million parsecs, as space is stretched today
    i = z / STEP
    return far[int(i)] + (i - int(i)) * (far[int(i) + 1] - far[int(i)]) if int(i) + 1 < len(far) else far[int(i)]
def age_when_light_left(d):
    lo, hi = 0, len(far) - 1
    if d >= far[hi]:
        return 0.0
    while hi - lo > 1:
        m = (lo + hi) // 2
        lo, hi = (m, hi) if far[m] <= d else (lo, m)
    return size(1 + (lo + (d - far[lo]) / (far[hi] - far[lo])) * STEP)
judged = {(c['kind'], int(c['radius_mpc']), c['distance_billion_light_years']): c for c in table('coverage.csv')}
space = lambda z0, z1: 4 / 3 * math.pi * (distance(z1) ** 3 - distance(z0) ** 3) / 1e6
part = lambda r, zs: sum(float(judged['too warm', r, z]['judged_centers_million_cubic_mpc']) for z in zs)
show('260 million light-years, to 1.4 billion: percent of space', round(100 * part(80, zones[:1]) / space(0, .1)), 24)
show('520 million light-years, to 2.8 billion: percent of space', round(100 * part(160, zones[:2]) / space(0, .2)), 28)
def found_share(r, zone, stretched):
    got = [p for p in planted if p['kind'] == 'too warm' and int(p['radius_mpc']) == r and p['temperature_kelvin'] == '300' and float(p['share_of_starlight_percent']) == 3
           and float(p['stretched']) == stretched and p['distance_billion_light_years'] == zone]
    assert len(got) == 1
    return int(got[0]['found']) / 60
def galaxies_times_time(v, stretched, density, first, radii=(80, 160)):
    """volume of the balls x share found x galaxies in it x the time in which a region could begin and be seen today with a radius between the two; none before the age `first`"""
    total = 0.0
    for zone, z0, z1 in zip(zones[:2], (0.02, 0.1), (0.1, 0.2)):
        share = found_share(80, zone, stretched) if stretched == 1 else min(found_share(r, zone, stretched) for r in radii)
        d = distance((z0 + z1) / 2)
        late, early = [max(first, age_when_light_left(d + r / v)) for r in radii]
        total += part(80, [zone]) * 1e6 * share * density * (late - early)
    return total
slow, fast = galaxies_times_time(.1, 1, .004, 3), galaxies_times_time(.9, 2.3, .004, 3)
show('a tenth of the speed of light: at most one start a billion years in so many million big galaxies', round(slow / 3 / 1e6, 1), 1.0)
show('nine tenths: in so many thousand, to the nearest ten', round(fast / 3 / 1e3, -1), 140)
kipping = galaxies_times_time(.1, 1, .01, 4.5) * 1e-6 / (size(1) - 4.5)
print(f'    exactly: {slow / 3:,.0f} and {fast / 3:,.0f} big galaxies; Kipping: {kipping:.2f} regions expected, {3 / kipping:.1f} times rarer than our limit')
show('Kipping, one start in a million galaxies, 0.01 of them in a cubic million parsecs: less than one region expected (1: yes)', kipping < 1, 1)
show('three to four times rarer than our limit (1: yes)', 3 <= 3 / kipping <= 4, 1)

print('6. The later tests')
later = table('later-tests.csv')
bigger = [t for t in later if t['what'] == 'larger region']
show('kinds of larger regions', len(bigger), 12)
show('of them with every try above the mark', sum(t['ball_above_the_mark'] == t['tries'] for t in bigger), 12)
few = [t for t in later if t['share_of_galaxies_changed_percent'] == '10']
show('a tenth of the galaxies changed, seen in how many tries', sum(int(t['ball_above_the_mark']) for t in few), 0)

print(f'{ok} numbers as in the entry, {bad} not')
raise SystemExit(bad > 0)
