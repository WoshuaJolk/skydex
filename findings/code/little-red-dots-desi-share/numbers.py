# How many nearby point-like little red dots exist for each one found among DESI's targets? Plain Python 3, no other package.
# Mark and catch again: the mark is DESI's own list of point sources that flicker in the infrared.
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))

KINDS = ['list only', 'list and quasar color', 'list and galaxy color', 'quasar color only', 'red galaxy only', 'emission galaxy only']
# Share of the survey's area (dark nights) that DESI passed over once, twice, ... five times or more
AREA = [0.4276, 0.2318, 0.1140, 0.0690, 0.1575]
GRID = [0.005 * i for i in range(1, 200)]  # possible shares of all dots on the flicker list


def chance_table():
    """Share of DESI's targets that got a spectrum, by kind of mark and number of passes."""
    t = {k: [0.0] * 5 for k in KINDS}
    for r in read('chances.csv'):
        t[r['picked_because']][int(r['desi_passes']) - 1] = int(r['with_spectrum']) / int(r['targets'])
    return t


def mixed(table, weights):
    return {k: sum(a * w for a, w in zip(table[k], weights)) for k in KINDS}


def harmonic(chances):
    return len(chances) / sum(1 / c for c in chances) if chances else 0.7


def failures(g, successes, p):
    """How many were missed while `successes` were found, each with chance p."""
    lp = math.log1p(-p)
    return sum(int(math.log(1.0 - g.random()) / lp) for _ in range(successes))


def exist_for_each_found(only, both, color, f_only, f_both, f_color, on, of, more=1.0, d_more=0.0, draws=40000, seed=1, blocks=40):
    """only / both / color: dots found, on the list only / on it and picked by color / picked by color only.
    on, of: dots found by others that are on the list, and all of them. Gives the 5, 50 and 95% points."""
    g = random.Random(seed)
    keep = lambda x: min(max(x, 0.03), 0.99)
    out = []
    for _ in range(blocks):
        a, b, c = (keep(g.gauss(x, 0.0115)) for x in (f_only, f_both, f_color))  # 0.0115: error of the chances
        r = max(0.3, g.gauss(more, d_more))
        logs = []
        for q in GRID:
            qa = min(max(q * r, 0.001), 0.995)
            s = qa * b / (qa * b + (1 - qa) * c)  # share on the list among color-picked dots WITH a spectrum
            logs.append(both * math.log(s) + color * math.log(1 - s) + on * math.log(q) + (of - on) * math.log(1 - q))
        top = max(logs)
        for q in g.choices(GRID, [math.exp(x - top) for x in logs], k=draws // blocks):
            listed = only + both
            listed += failures(g, only, a) if only else int(math.log(1.0 - g.random()) / math.log1p(-a))
            listed += failures(g, both, b) if both else int(math.log(1.0 - g.random()) / math.log1p(-b))
            out.append(listed + failures(g, max(listed, 1), q))
    out.sort()
    return [out[int(len(out) * p)] / (only + both + color) for p in (0.05, 0.5, 0.95)]


def kind_of(on_list, rule):
    if on_list:
        return {'none': KINDS[0], 'quasar': KINDS[1]}.get(rule, KINDS[2])
    return {'quasar': KINDS[3], 'red galaxy': KINDS[4], 'emission galaxy': KINDS[5]}[rule]


def fisher(a, b, c, d):
    w = lambda x: math.comb(a + b, x) * math.comb(c + d, a + c - x)
    return sum(w(x) for x in range(max(0, a - d), min(a + b, a + c) + 1) if w(x) <= w(a) * (1 + 1e-9)) / math.comb(a + b + c + d, a + c)


def count(found, chance, on, of, **more):
    """found: list of (on the list?, color rule)."""
    k = [kind_of(*x) for x in found]
    only = [x for x in k if x == KINDS[0]]
    both = [x for x in k if x in KINDS[1:3]]
    color = [x for x in k if x in KINDS[3:]]
    return exist_for_each_found(len(only), len(both), len(color), chance[KINDS[0]], harmonic([chance[x] for x in both]), harmonic([chance[x] for x in color]), on, of, **more)


show = lambda r: '%.2f (%.2f to %.2f)' % (r[1], r[0], r[2])
table = chance_table()
chance = mixed(table, AREA)
print('Chance of a spectrum:', ', '.join('%s %.2f' % (k, chance[k]) for k in KINDS))

dots = read('dots.csv')
used = [(d['on_flicker_list_by_mark'] == '1', d['color_rule']) for d in dots if d['counted'] == '1']
others = [d['on_flicker_list'] == '1' for d in read('comparison-dots.csv')]
on, of = sum(others), len(others)
picked = [x for x in used if x[1] != 'none']
pa = sum(x[0] for x in picked)
print('\nDots in all %d, on the list by place %d, counted %d' % (len(dots), sum(d['on_flicker_list_by_place'] == '1' for d in dots), len(used)))
print('Picked by color %d, of these on the list %d | from the list alone %d | found by others %d, on the list %d' % (len(picked), pa, len(used) - len(picked), of, on))

# How much more often are color-picked things on the list? Measured with the red quasars.
quasars = [(q['kind'], q['on_flicker_list'] == '1', q['color_rule'], int(q['desi_passes']), q['desi_spectrum'] == '1') for q in read('known-quasars.csv')]


def more_often(kind):
    q = [x for x in quasars if x[0] == kind]
    ratio = lambda s: (sum(x[1] for x in s if x[2] != 'none') / sum(x[2] != 'none' for x in s)) / (sum(x[1] for x in s) / len(s))
    g = random.Random(1)
    b = [ratio([g.choice(q) for _ in q]) for _ in range(400)]
    m = sum(b) / len(b)
    return ratio(q), math.sqrt(sum((x - m) ** 2 for x in b) / len(b))


r, dr = more_often('red')
much = dict(draws=200000, blocks=200)  # many draws: the lower end lies between 28 and 29 dots
plain = count(used, chance, on, of, **much)
shifted = count(used, chance, on, of, more=r, d_more=dr, **much)
low, high = min(plain[0], shifted[0]), max(plain[2], shifted[2])
print('\nTHE ANSWER: %.2f exist for each one found (%.2f to %.2f), top/bottom %.2f' % (plain[1], low, high, high / low))
print('  in DESI\'s fields about %.0f (%.0f to %.0f); hidden %.0f%% (%.0f to %.0f%%)' % (*(len(used) * x for x in (plain[1], low, high)), *(100 * (1 - 1 / x) for x in (plain[1], low, high))))

# Why were the others missed? For each possible sky: dots on a target list without a fiber, and dots on no list.
g = random.Random(5)
fb, fc = harmonic([chance[kind_of(*x)] for x in picked if x[0]]), harmonic([chance[kind_of(*x)] for x in picked if not x[0]])
logs = []
for q in GRID:
    s = q * fb / (q * fb + (1 - q) * fc)
    logs.append(pa * math.log(s) + (len(picked) - pa) * math.log(1 - s) + on * math.log(q) + (of - on) * math.log(1 - q))
no_fiber, no_list = [], []
for q in g.choices(GRID, [math.exp(x - max(logs)) for x in logs], k=40000):
    a = failures(g, len(used) - len(picked), chance[KINDS[0]]) + failures(g, pa, fb)
    c = failures(g, len(picked) - pa, fc)
    no_fiber.append(a + c)
    no_list.append(max(0, failures(g, len(used) - len(picked) + pa + a, q) - (len(picked) - pa) - c))
for name, x in (('chosen, but no fiber so far', no_fiber), ('on no list of targets', no_list)):
    x.sort()
    print('  of the missed ones, %-27s about %d (%d to %d)' % (name, x[20000], x[2000], x[38000]))
print('Dots picked by color alone:', show(count(used, chance, 0, 0)))
listed = [x for x in used if x[0]]
f = harmonic([chance[kind_of(*x)] for x in listed])
b = exist_for_each_found(len(listed), 0, 0, f, 0.7, 0.7, on, of, **much)
print('Dots found by others alone:', show([x * len(listed) / len(used) for x in b]))
print('Do the groups agree? Chance %.0f in 100' % (100 * fisher(pa, len(picked) - pa, on, of - on)))
binom = lambda n, k, p: math.comb(n, k) * p ** k * (1 - p) ** (n - k)
power = sum(binom(len(picked), i, pa / len(picked)) * binom(of, j, on / of) for i in range(len(picked) + 1) for j in range(of + 1) if fisher(i, len(picked) - i, j, of - j) < 0.05)
print('  a true difference of this size would be noticed in %.0f of 100 cases' % (100 * power))

print('\nOther choices, looked at afterwards:')
print('  one more of the eight on the list ', show(count(used, chance, on + 1, of)))
print('  one fewer                         ', show(count(used, chance, on - 1, of)))
print('  without J1227                     ', show(count(used, chance, on, of - 1)))
print('  only the three dots of Lin I      ', show(count(used, chance, 1, 3)))
w = count([x for x in used if x[1] != 'red galaxy'], chance, on, of)
print('  without the two red galaxies      ', show(w), 'top/bottom %.2f' % (w[2] / w[0]))
for name, m in (('all chances 15% lower ', 0.85), ('all chances 15% higher', 1.15)):
    print('  ' + name + '            ', show(count(used, {k: min(0.97, v * m) for k, v in chance.items()}, on, of)))

print('\nKnown answer: SDSS quasars instead of dots, 200 draws of 24 found and 8 from elsewhere')
for kind, other in (('red', 'ordinary'), ('ordinary', 'red')):
    q = [x for x in quasars if x[0] == kind]
    ps = [x[3] for x in q]
    ch = mixed(table, [ps.count(p) / len(ps) for p in range(1, 6)])
    found = [x for x in q if x[4]]
    truth = len(q) / len(found)
    r, dr = more_often(other)
    g = random.Random(9)
    held, middle = 0, []
    for t in range(200):
        f = [(x[1], x[2]) for x in g.sample(found, 24)]
        e = sum(x[1] for x in g.sample(q, 8))
        a = count(f, ch, e, 8, draws=600, seed=t, blocks=10)
        c = count(f, ch, e, 8, draws=600, seed=t, blocks=10, more=r, d_more=dr)
        held += min(a[0], c[0]) <= truth <= max(a[2], c[2])
        middle.append(a[1] / truth)
    middle.sort()
    print('  %-8s %d known, %d with a spectrum: true %.2f | range holds it in %.0f of 100, middle/truth %.2f' % (kind, len(q), len(found), truth, held / 2, middle[100]))
