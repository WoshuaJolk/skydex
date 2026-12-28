"""Counts the numbers of this entry again from the tables beside it: python3 numbers.py. Needs Python 3, nothing else, and takes about ten seconds.
The expected number comes from the same curve as in the study: supernovae per galaxy without a jet, by mass, distance, place in the group and size of the group, in each part of the sky alone."""
import collections, csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
def table(n): return list(csv.DictReader(open(os.path.join(HERE, n + '.csv'), encoding='utf-8')))
J, N, L, C = table('jets'), table('supernovae'), table('lights-without-class'), table('cells')

# 1. the lists
for choice in ('by_shape', 'without_young_stars'):
    n = [r for r in N if r[choice] == '1']
    print('%-20s galaxies with jets %d, supernovae in them %d, in the galaxies without %d' % (choice, sum(r[choice] == '1' for r in J), sum(r['jet_galaxy'] == '1' for r in n), sum(r['jet_galaxy'] == '0' for r in n)))
l = [r for r in L if r['by_shape'] == '1' and r['jet_galaxy'] == '1']; print('lights without a class in jet galaxies: %d, called an active center by the survey %d, within 2,000 parsecs of the center %d' % (len(l), sum(r['called'] == 'AGN' for r in l), sum(float(r['kpc_from_center']) < 2 for r in l)))
x = [float(r['log_mass']) for r in N if r['by_shape'] == '1' and r['jet_galaxy'] == '1']; print('mass of the 28 galaxies: %d below 10^11.1 Suns, %d above 10^11.3' % (sum(m < 11.1 for m in x), sum(m > 11.3 for m in x)))

# 2. the curve
def solve(A, b):
    "linear equations, by elimination"
    n = len(b); M = [A[i][:] + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            for j in range(i, n + 1): M[k][j] -= f * M[i][j]
    x = [0.] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def terms(r):
    m, z = float(r['log_mass']) - 10.8, (float(r['redshift']) - .065) * 20; e = r['place']; return (1., m, m * m, z, z * z, float(e == 'center'), float(e == 'member'), float(r['log_members']) if e != 'alone' else 0.)
def expected(choice, what='supernovae', keep=lambda r: True):
    "expected number in the jet galaxies and its relative error. With fewer than 60 events in a part of the sky the curve comes from both parts together and only its level from the part"
    total = var = 0.; few = min(sum(int(r[what]) for r in C if r[choice] == '1' and r['jet'] == '0' and r['older_lists_sky'] == part) for part in '01') < 60
    for part in '01':
        R = [r for r in C if r[choice] == '1' and (few or r['older_lists_sky'] == part)]; Q = [(terms(r), int(r['galaxies']), int(r[what])) for r in R if r['jet'] == '0']; k = len(Q[0][0])
        b = [math.log(sum(q[2] for q in Q) / sum(q[1] for q in Q))] + [0.] * (k - 1); pull = [0.] + [.01] * (k - 1)
        def good(b): return sum(y * sum(p * c for p, c in zip(t, b)) - n * math.exp(sum(p * c for p, c in zip(t, b))) for t, n, y in Q) - sum(p * c * c for p, c in zip(pull, b)) / 2
        v = good(b)
        for _ in range(40):
            H = [[pull[i] * (i == j) for j in range(k)] for i in range(k)]; g = [-pull[i] * b[i] for i in range(k)]
            for t, n, y in Q:
                mu = n * math.exp(sum(p * c for p, c in zip(t, b)))
                for i in range(k):
                    g[i] += t[i] * (y - mu)
                    for j in range(k): H[i][j] += t[i] * t[j] * mu
            d = solve(H, g); s = 1.
            while s > 1e-6 and not good([c + s * e for c, e in zip(b, d)]) >= v: s /= 2
            b = [c + s * e for c, e in zip(b, d)]; w = good(b)
            if w - v < 1e-8: break
            v = w
        E = [(terms(r), int(r['galaxies'])) for r in R if r['jet'] == '1' and r['older_lists_sky'] == part and keep(r)]; G = [0.] * k; level = 1.
        if few: own = [(terms(r), int(r['galaxies']), int(r[what])) for r in R if r['jet'] == '0' and r['older_lists_sky'] == part]; level = sum(q[2] for q in own) / sum(n * math.exp(sum(p * c for p, c in zip(t, b))) for t, n, y in own)
        for t, n in E:
            mu = level * n * math.exp(sum(p * c for p, c in zip(t, b))); total += mu
            for i in range(k): G[i] += t[i] * mu
        var += sum(a * c for a, c in zip(G, solve(H, G)))
    return total, math.sqrt(var) / total

# 3. small-number ranges
def below(a, x):
    "share of a gamma distribution of shape a that lies below x"
    if x <= 0: return 0.
    s = t = 1 / a; n = a
    while abs(t) > 1e-15 * abs(s): n += 1; t *= x / n; s += t
    return s * math.exp(-x + a * math.log(x) - math.lgamma(a))
def point(a, p):
    lo, hi = 0., a + 20 * math.sqrt(a) + 30
    for _ in range(200):
        m = (lo + hi) / 2
        if below(a, m) < p: lo = m
        else: hi = m
    return lo
def limits(seen, e, s):
    "95% range of seen / expected, widened by the error s of the expected number"
    q, lo, hi = seen / e, point(seen, .025) / e, point(seen + 1, .975) / e; w = 1.96 * s; return q * math.exp(-math.hypot(math.log(q / lo), w)), q * math.exp(math.hypot(math.log(hi / q), w))
print('\nmain count and galaxies without young stars')
for choice in ('by_shape', 'without_young_stars'):
    o = sum(int(r['supernovae']) for r in C if r[choice] == '1' and r['jet'] == '1'); e, s = expected(choice); lo, hi = limits(o, e, s); print('  %-20s seen %d, expected %.1f +- %.0f%%, %.2f times (%.2f to %.2f)' % (choice, o, e, 100 * s, o / e, lo, hi))
    if choice == 'by_shape': main = o, e, s
for name, f in (('center of the group', lambda r: r['place'] == 'center'), ("older list's sky", lambda r: r['older_lists_sky'] == '1'), ('nearer than 0.075', lambda r: float(r['redshift']) < .075), ('below 10^11.1 Suns', lambda r: float(r['log_mass']) < 11.1), ('above 10^11.3 Suns', lambda r: float(r['log_mass']) > 11.3)):
    print('  %-20s seen %d, expected %.1f' % (name, sum(int(r['supernovae']) for r in C if r['by_shape'] == '1' and r['jet'] == '1' and f(r)), expected('by_shape', keep=f)[0]))

# 4. the upper limit: older stars and faint supernovae 1.15, missed and false jets 1.064, lights without a class above the expected number
def top(choice, more=0, lights=True):
    o = sum(int(r['supernovae']) for r in C if r[choice] == '1' and r['jet'] == '1') + more; e, s = expected(choice); u = sum(int(r['lights']) for r in C if r[choice] == '1' and r['jet'] == '1'); x = expected(choice, 'lights')[0]
    return 1.15 * 1.0638 * limits(o + lights * max(0, u - x), e, s)[1], u, x
P = 9.5 / 2199 / (.609 * 4 / 1770 + .391 * 7.5 / 7127); m, u, x = top('by_shape'); q = top('without_young_stars')[0]
print('\nupper limit: lights without a class %d, expected %.1f; at most %.2f times, for galaxies without young stars %.2f; the larger one counts' % (u, x, m, q))
print('without the lights %.2f; with one supernova more %.2f' % (max(top('by_shape', lights=False)[0], top('without_young_stars', lights=False)[0]), top('by_shape', 1)[0]))
print('the table of 2005 (9.5 supernovae in radio-loud galaxies, 4 in faint, 7.5 in quiet ones; control times 2199, 1770, 7127) with 60.9%% faint ones, as among our galaxies: %.2f times; with 64%%: %.2f' % (P, 9.5 / 2199 / (.64 * 4 / 1770 + .36 * 7.5 / 7127)))
print('ten twins for each jet galaxy (from the study): seen 24, expected 21.7: %.2f times' % (24 / 21.7))
