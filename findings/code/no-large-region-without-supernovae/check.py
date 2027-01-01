#!/usr/bin/env python3
"""Counts the numbers of the entry "No large region of space without supernovae" again.
Plain Python 3, no packages, no network. License: Apache-2.0."""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
MLY = 3.26156      # million light-years in a megaparsec

def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))

ok = bad = 0
def show(what, got, said):
    global ok, bad
    good = abs(got - said) < 1e-9
    ok, bad = ok + good, bad + (not good)
    print(f"{'ok ' if good else 'NOT'} {what}: {got:g}" + ('' if good else f' (the entry says {said:g})'))

def middle(v):
    v = sorted(v); n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2

def arrow(ra, de):
    ra, de = math.radians(ra), math.radians(de)
    return math.cos(de) * math.cos(ra), math.cos(de) * math.sin(ra), math.sin(de)

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def few(n, due, nature=0.15):
    """minus the natural logarithm of the chance for n or fewer: chance and nature's ups and downs of 15% in a ball"""
    r = 1 / nature ** 2; p = r / (r + due)
    return -math.log(sum(math.exp(math.lgamma(k + r) - math.lgamma(r) - math.lgamma(k + 1) + r * math.log(p) + k * math.log(1 - p)) for k in range(n + 1)))

print('1. The supernovae')
SN = table('supernovae.csv')
for r in SN:
    r['u'] = arrow(float(r['right_ascension_deg']), float(r['declination_deg'])); r['white dwarf'] = r['type'].startswith('Ia')
    v = float(r['redshift']) * 299792.458; r['d'] = v / 70 * (1 - .225 * v / 299792.458)
near = [r for r in SN if r['distance_near']]; far = [r for r in SN if r['distance_far']]; any_ = [r for r in SN if r['distance_near'] or r['distance_far']]
show('  nearer part', len(near), 2661)
show('  farther part', len(far), 2679)
show('  in both, because the parts overlap', len(near) + len(far) - len(any_), 477)
show('  together', len(any_), 4863)
show('  type Ia, of 100, nearer part', round(100 * sum(r['white dwarf'] for r in near) / len(near)), 48)
show('  type Ia, of 100, farther part', round(100 * sum(r['white dwarf'] for r in far) / len(far)), 86)
show('  nearer to us than 40 megaparsecs (130 million light-years), all directions', sum(r['d'] < 40 for r in SN), 172)

print('2. The balls')
# distances are megaparsecs for 70 km/s per megaparsec; (from, to, balls, middle number due, lowest share in percent)
said = {
    'near-all': ('all supernovae, radius 130 million light-years', 10.2, 3.7, 40, [(0, 80, 106, 102, 68), (80, 120, 234, 93, 66), (120, 999, 472, 62, 60)]),
    'near-cc': ('massive stars only, radius 130', 10.0, 3.9, 40, [(0, 80, 91, 76, 81), (80, 120, 197, 63, 72), (120, 999, 218, 44, 62)]),
    'far-all': ('all supernovae, radius 200', 8.4, 3.8, 60, [(0, 230, 210, 85, 71), (230, 290, 356, 65, 65), (290, 999, 362, 48, 71)])}
total = 0
for key, (name, mark, emptiest, radius, bands) in said.items():
    balls = table(f'balls-{key}.csv'); rows = [(float(r['distance_megaparsecs']), float(r['expected']), int(r['seen']), float(r['unlikely_so_few'])) for r in balls]
    print(name)
    show('  score of the emptiest ball', round(max(r[3] for r in rows), 1), emptiest)
    show('  largest difference between that column and my own sum, above 0.01', int(max(abs(few(r[2], r[1]) - r[3]) for r in rows) > .01), 0)
    show('  balls above the mark', sum(r[3] > mark for r in rows), 0)
    for a, b, n, due, low in bands:
        some = [r for r in rows if a <= r[0] < b and r[1] >= 30]; total += len(some)
        show(f'  {a} to {b} megaparsecs, balls with 30 or more due', len(some), n)
        show('    middle number due', round(middle([r[1] for r in some])), due)
        show('    lowest share seen, percent', round(100 * min(r[2] / r[1] for r in some)), low)
    planted = [(float(r['expected']), int(r['seen'])) for r in table(f'emptied-{key}.csv')]
    show('  emptied balls in invented skies', len(planted), 200)
    show('  highest share seen in an emptied ball, percent, below 20', int(100 * max(s / e for e, s in planted) < 20), 1)
    # seen, counted again: the middles lie on a grid of half a radius, so the rounded places in the table are moved to the nearest grid point
    col = 'distance_far' if key == 'far-all' else 'distance_near'
    P = [tuple(float(r[col]) * x for x in r['u']) for r in SN if r[col] and not (key == 'near-cc' and r['white dwarf'])]
    first = radius / 5 - 380; same = worst = 0
    for b in balls:
        c = [first + round((float(b['distance_megaparsecs']) * x - first) / (radius / 2)) * radius / 2 for x in arrow(float(b['right_ascension_deg']), float(b['declination_deg']))]
        n = sum((x - c[0]) ** 2 + (y - c[1]) ** 2 + (z - c[2]) ** 2 < radius ** 2 for x, y, z in P); worst = max(worst, abs(n - int(b['seen']))); same += n == int(b['seen'])
    print(f'    seen, counted again from supernovae.csv: the same in {same} of {len(balls)} balls, the others differ by rounding')
    show('  largest difference in supernovae, at most 1', int(worst <= 1), 1)
show('balls with 30 or more due, together', total, 2246)
show('nearest middle of a ball, million light-years', round(min(float(r['distance_megaparsecs']) for r in table('balls-near-all.csv')) * MLY, -1), 150)
show('farthest middle, nearer part', round(max(float(r['distance_megaparsecs']) for r in table('balls-near-all.csv') if float(r['expected']) >= 30) * MLY, -1), 550)
show('nearest middle, farther part', round(min(float(r['distance_megaparsecs']) for r in table('balls-far-all.csv') if float(r['expected']) >= 30) * MLY, -1), 590)
show('farthest middle, farther part', round(max(float(r['distance_megaparsecs']) for r in table('balls-far-all.csv') if float(r['expected']) >= 30) * MLY, -1), 1110)

print('3. Emptied balls in invented skies')
T = table('planted.csv'); E = [r for r in T if r['test'].startswith('exam')]
left = lambda x: [int(r['found']) for r in E if float(r['share_of_explosions_left']) == x]
for x, lo, hi in ((0, 173, 192), (.1, 112, 180), (.25, 24, 99), (.5, 0, 10)):
    show(f'  {x:g} of the explosions left, fewest found of 200', min(left(x)), lo); show('    most', max(left(x)), hi)
due = [float(r['number_due_left_in_the_sky_with_the_hole']) for r in E if r['number_due_left_in_the_sky_with_the_hole']]
show('  a hole lowers the number due by, percent, least', round(100 * (1 - max(due))), 14); show('    most', round(100 * (1 - min(due))), 28)
for part, kind, lo, hi in (('nearer', 'all', 74, 90), ('nearer', 'massive stars', 34, 85), ('farther', 'all', 42, 59)):
    c = [round(100 * float(r['share_of_space_judged']) * int(r['found']) / 200) for r in E if (r['part'], r['supernovae'], float(r['share_of_explosions_left'])) == (part, kind, 0)]
    show(f'  {part} part, {kind}: one region at a random place shows in, of 100, least', min(c), lo); show('    most', max(c), hi)
sizes = {('nearer', 'all'): {25: 1, 30: 6, 35: 29, 40: 57, 50: 60, 60: 60, 100: 60, 130: 53, 160: 37}, ('nearer', 'massive stars'): {25: 0, 30: 5, 35: 18, 40: 53, 50: 60, 60: 60, 100: 51, 130: 19, 160: 8},
         ('farther', 'all'): {30: 0, 40: 1, 50: 14, 60: 30, 100: 30, 130: 30, 160: 30, 200: 26}}
for (part, kind), want in sizes.items():
    for R, n in want.items():
        show(f'  {part} part, {kind}: radius {R} megaparsecs ({R * MLY:.0f} million light-years), found', sum(int(r['found']) for r in T if r['test'].endswith('sizes') and (r['part'], r['supernovae'], r['emptied_radius_mpc']) == (part, kind, str(R))), n)
oph = [int(r['found']) for r in T if 'toward' in r['test'] and r['supernovae'] == 'massive stars']
show('  toward Ophiuchus, massive stars, found of 100, least', min(oph), 2); show('    most', max(oph), 17)

print('4. Toward Ophiuchus: circles on the sky with a radius of 12 degrees')
POLE = (-.867666149, -.198076373, .455983776)      # north pole of the Milky Way
def circle(ra, a, b):
    u, c = arrow(ra, -13), math.cos(math.radians(12)); return sum(a <= r['d'] < b and dot(u, r['u']) > c for r in SN)
others = [ra for ra in range(0, 360, 5) if abs(math.degrees(math.asin(dot(arrow(ra, -13), POLE)))) > 24]
for name, a, b, here, there in (('at its distance, 100 to 170 megaparsecs', 100, 170, 14, 37), ('behind it, 190 to 370', 190, 370, 25, 82.5)):
    show(f'  {name}: supernovae', circle(250, a, b), here); show(f'    middle of {len(others)} other circles at the same declination', middle([circle(ra, a, b) for ra in others]), there)
print(ok, 'numbers as in the entry,', bad, 'not')
