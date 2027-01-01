"""Counts the numbers of the follow-up again from the four tables beside this file.  Plain Python 3, no packages, no network, a few seconds.
Written by the reader, not by the author of the search.  Not counted again here: the light of each picture, the looks at empty places and at wrong colors, looks without a usable picture."""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); KG = 7.308          # 1e26 molecules of carbon dioxide in kilograms
good = bad = 0


def tell(what, text, here, near=.5):
    global good, bad
    ok = abs(text - here) <= near; good += ok; bad += not ok
    print('  %-82s text %8.5g   here %8.5g   %s' % (what, text, here, 'ok' if ok else 'DIFFERS'))


def table(name): return list(csv.DictReader(open(os.path.join(HERE, name))))


BELT, OTHER, FIRST, PLANTED = table('belt.csv'), table('others.csv'), table('first-search.csv'), table('planted.csv')
for q in BELT: q['group'] = 'outer belt'
NEW = BELT + OTHER; belt = [q for q in NEW if q['group'] in ('outer belt', 'Cybeles')]; rest = [q for q in NEW if q['group'] not in ('outer belt', 'Cybeles')]
bodies = lambda rows: len({q['asteroid'] for q in rows})

# ---- how often a glow of a given strength (in errors) is called, from the planted ones
STEPS = [4, 5, 6, 7, 8, 10, 1e9]; kind = lambda on, beside: 'nothing beside' if beside == '0' else 'two' if int(on) > 1 else 'one'; CALLED = {}
for k in ('two', 'one', 'nothing beside'):
    for a, b in zip(STEPS, STEPS[1:]):
        p = [int(q['found']) for q in PLANTED if q['turning'] == '0' and kind(q['in_band'], q['beside']) == k and a <= float(q['strength_errors']) < b]; CALLED[k, a] = sum(p) / len(p)


def chance(q, leak, error):
    "the chance that this look would have called a leak of so many kilograms a second"
    if float(q.get('hidden_below_kg_s') or 0) > leak: return 0.       # the body's own changing light could imitate it
    x = leak / error; return 0. if x < 4 else CALLED[kind(q['in_band'], q['beside']), max(s for s in STEPS if s <= x)]


def would_show(rows, leak, error='error_kg_s', near=0, far=99):
    "sum over the bodies: the chance that at least one look of a body would have been called.  leak: a function of size and distance"
    miss = {}
    for q in rows:
        if q[error] and near <= float(q['sun_au']) < far: miss[q['asteroid']] = miss.get(q['asteroid'], 1.) * (1 - chance(q, leak(float(q['size_km']), float(q['sun_au'])), float(q[error])))
    return sum(1 - m for m in miss.values())


kilograms = lambda kg: lambda size, sun: kg
for_size = lambda f: lambda size, sun: f * 1.1 * KG * (size / 18.4) ** 2 * (1.23 / sun) ** 2     # Kondojiro in June 2025 and April 2026: f = 1.2 to 1.4


def between(seen, n):
    "smallest and largest share of leaking bodies that still fits so many seen among n (95 in 100)"
    def upto(k, p): return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(k + 1))
    def solve(f):
        a, b = 1e-9, 1 - 1e-9
        for _ in range(100): m = math.sqrt(a * b); a, b = (m, b) if f(m) else (a, m)
        return a
    return solve(lambda p: 1 - upto(seen - 1, p) < .025), solve(lambda p: upto(seen, p) > .025)


if __name__ == '__main__':
    print('The looks'); tell('asteroids with a usable look', 5093, bodies(NEW), 0); tell('usable looks', 9627, len(NEW), 0); tell('asteroids of the belt among them', 4331, bodies(belt), 0)
    n = {}
    for q in belt: n[q['asteroid']] = n.get(q['asteroid'], 0) + 1
    print('   belt: ' + ', '.join('%d with %d' % (sum(v == k for v in n.values()), k) for k in range(1, 6)) + ' looks'); tell('belt asteroids with one to three looks, in 100', 98, 100 * sum(v < 4 for v in n.values()) / len(n))
    high = [q for q in NEW if float(q['leak_kg_s']) / float(q['error_kg_s']) >= 4.98]      # the tables are rounded; 5 is the mark
    tell('looks of 5 errors or more', 16, len(high), 0); tell('   of these without a reason against them, so called', 0, sum(not q['why_not_called'] for q in high), 0); tell('   single bright pixel', 14, sum('bright pixel' in q['why_not_called'] for q in high), 0)

    print('Planted glows'); strong = [q for q in PLANTED if q['set'] == 'test' and q['turning'] == '0' and float(q['strength_errors']) >= 8]; f = lambda L: sum(int(q['found']) for q in L); a, b = [q for q in strong if q['beside'] == '1'], [q for q in strong if q['beside'] == '0']
    tell('strong ones (8 errors or more)', 185, len(strong), 0); tell('   found', 173, f(strong), 0); tell('   with a picture beside the band: found, of 137', 136, f(a), len(a) - 137); tell('   without one: found, of 48', 37, f(b), len(b) - 48)

    print('Bodies that would have shown 5 kilograms a second'); E = (('search, lines as planned', 'error_kg_s'), ('second agent, right lines, 50 kelvin', 'second_error_50K'), ('second agent, right lines, 100 kelvin', 'second_error_100K')); five = {}
    for name, e in E: v = [would_show(L, kilograms(5), e) for L in (belt, rest, FIRST)]; five[e] = sum(v); print('   %-38s belt %.0f, others %.0f, first search %.0f, together %.0f' % (name, *v, sum(v)))
    v = [would_show(L, kilograms(5)) for L in (belt, rest, FIRST)]
    for what, t, h in zip(('belt', 'others of this search', 'first search, comet-like paths', 'together'), (4021, 709, 4128, 8858), v + [sum(v)]): tell(what, t, h, 1.5)
    tell('together, second agent, 50 kelvin', 8730, five['second_error_50K'], 15); tell('together, second agent, 100 kelvin', 8660, five['second_error_100K'], 15)
    for kg, low, high in ((5, 3900, 4000), (2, 2200, 2800), (1, 240, 460)): v = [would_show(belt, kilograms(kg), e) for _, e in E]; tell('belt, %d kilograms, lowest' % kg, low, min(v), 40 if kg > 1 else 5); tell('   highest', high, max(v), 40 if kg > 1 else 5)
    tell('first search, lowest', 4100, would_show(FIRST, kilograms(5), 'second_error_100K'), 50)

    print("Bodies that would have shown one and a half times Kondojiro's leak for its size, 2.7 to 3.5 au from the Sun"); size = {}
    for name, e in E: size[e] = [would_show(L, for_size(2), e, 2.7, 3.5) for L in (belt, FIRST)]; print('   %-38s belt %.0f, comet-like paths %.1f' % (name, *size[e]))
    tell('belt, highest', 1791, max(s[0] for s in size.values()), 2); tell('belt, lowest', 1340, min(s[0] for s in size.values()), 15); tell('comet-like paths, highest', 18, max(s[1] for s in size.values())); tell('comet-like paths, lowest', 9, min(s[1] for s in size.values()))

    v = [[would_show(L, for_size(1.2), e, 2.7, 3.5) for L in (belt, FIRST)] for _, e in E]; tell("belt at Kondojiro's own strength, lowest", 760, min(a for a, _ in v), 5); tell('   highest', 1000, max(a for a, _ in v), 5); tell('comet-like paths at that strength, lowest', 5, min(b for _, b in v)); tell('   highest', 7, max(b for _, b in v))

    print('What that allows'); k = lambda n: -math.log(.05) / n
    tell('belt, by size: fewer than 1 in (95 in 100 sure), lowest count', 450, 1 / k(min(s[0] for s in size.values())), 10)
    lo, hi = between(1, 18)[0], between(1, 9)[1]; tell('1 of 9 to 18: least, in 100', .1, 100 * lo, .06); tell('   most, in 100', 48, 100 * hi, 1)
    tell('new search alone, 5 kilograms: fewer than 1 in, lowest count', 1500, 1 / k(min(would_show(NEW, kilograms(5), e) for _, e in E)), 50)
    lo, hi = between(2, 8858); tell('2 of 8,858: at least 1 in', 37000, 1 / lo, 800); tell('   at most 1 in', 1200, 1 / hi, 50)
    tell('two among the 4,128 and none among the 4,021 by chance, one case in', 4, 1 / (math.comb(4128, 2) / math.comb(4128 + 4021, 2)), .15)
    print('\n%d of %d agree' % (good, good + bad))
