"""recount.py : counts the numbers of the follow-up again from the attached tables (plain Python, no packages, about 10 seconds)."""
import csv, json, math, os, random
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__)); load = lambda n: json.load(open(os.path.join(HERE, n))); STAR, TEST = load('star.json'), load('tests.json'); ONE, TWO = STAR['series 1'], STAR['series 2']
NAME = {'hd': 'HD 192310', 'hd13': 'HD 130322', 'hd15': 'HD 150281', 'hd21': 'HD 218566', 'tau2': 'tau Ceti'}; CALM = ('hd', 'hd13', 'hd15'); C = 299792.458
pick = lambda x, share: sorted(x)[min(len(x) - 1, int(share * len(x)))]; span = lambda x: '%.2f (%.2f to %.2f)' % tuple(pick(x, s) for s in (.5, .16, .84))
def solve(A, b):
    n = len(b); M = [r[:] + [y] for r, y in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]; M[k] = [x - f * y for x, y in zip(M[k], M[i])]
    x = [0] * n
    for i in reversed(range(n)): x[i] = (M[i][n] - sum(M[i][j] * x[j] for j in range(i + 1, n))) / M[i][i]
    return x
def least(X, y, w=None): w = w or [1] * len(y); n = len(X[0]); return solve([[sum(q * r[i] * r[j] for q, r in zip(w, X)) for j in range(n)] for i in range(n)], [sum(q * r[i] * v for q, r, v in zip(w, X, y)) for i in range(n)])

print('1. SPEED (km/s)'); T0, P0, ESO = 2457849.40384523, .3383382, (2460413.60184, 2460413.60539)      # the page's clock; middle of the two series (prediction.py)
G = [r for r in csv.DictReader(open(os.path.join(HERE, *['..'] * 4, 'code', 'asas-j091029-4855-single-lined-dark-companion', 'gaia_epoch_rv.csv'))) if r['valid'] == '1']; turn = lambda t: 2 * math.pi * (t - T0) / P0
row = lambda t: [1, math.cos(turn(t)), math.sin(turn(t))]; k = least([row(float(r['obs_time_bjd_tcb'])) for r in G], [float(r['rv_kms']) for r in G], [1 / (float(r['rv_err_kms']) ** 2 + 23.4 ** 2) for r in G])
print("  %d of Gaia's speeds: swing %.0f, middle %.0f, ahead of the light clock by %.3f of a turn" % (len(G), math.hypot(k[1], k[2]), k[0], math.atan2(-k[1], -k[2]) / 2 / math.pi))
fixed = [-24.7 - 215.7 * math.sin(turn(t) + 2 * math.pi * .0275) for t in ESO]; full = [sum(a * b for a, b in zip(k, row(t + .0275 * P0))) for t in ESO]
for o, a, b, name in ((ONE, fixed[0], full[0], 'first'), (TWO, fixed[1], full[1], 'second')): print('  %-6s series: measured %.0f (by calm star %.0f to %.0f); fixed prediction %.0f, difference %.0f; with both shifts %.0f, difference %.0f' % (name, o['V'], min(v[2] for v in o['speed'].values()), max(v[2] for v in o['speed'].values()), a, o['V'] - a, b, o['V'] - b))
print('2. SMEARING'); width = [median(median(v) for v in o['width'].values()) for o in (ONE, TWO)]; print('  %.0f and %.0f km/s, middle %.0f; as for a round star (1.8 to 3.6 percent less) %.0f to %.0f' % (*width, sum(width) / 2, 86 / 1.036, 86 / 1.018))
Z = [r for r in csv.DictReader(open(os.path.join(HERE, 'spectrum.csv'))) if r['stretch'] == 'metals']; calm = [float(r['calm_star_hd150281']) for r in Z]; n = len(Z); pad = calm[:1] * 40 + calm + calm[-1:] * 40
def smear(v):
    """a turning star with an edge darkened by 0.6, then the coarser sharpness of the star's spectrum (11,333 to 8,750); steps of 5 km/s"""
    m = int(v / 5) + 1; g = [sum(.8 * math.sqrt(u) + .3 * math.pi * u for d in range(-5, 6) for u in [max(0, 1 - ((j + d / 10) * 5 / v) ** 2)]) for j in range(-m, m + 1)]; s = C / 2.3548 * math.sqrt(1 / 8750 ** 2 - 1 / 11333 ** 2) / 5; h = [math.exp(-.5 * (j / s) ** 2) for j in range(-8, 9)]
    a = [sum(q * pad[i + j] for j, q in enumerate(g, -m)) / sum(g) for i in range(m, len(pad) - m)]; a = a[:1] * m + a + a[-1:] * m; return [sum(q * a[min(max(i + 40 + j, 0), len(a) - 1)] for j, q in enumerate(h, -8)) / sum(h) for i in range(n)]
V = range(50, 126, 5); B = {v: smear(v) for v in V}
for s in ('star_series_1', 'star_series_2'):
    y = [float(r[s]) for r in Z]; left = {}
    for v in V: X = [[t, t * x, 1, x] for i, t in enumerate(B[v]) for x in [2 * i / (n - 1) - 1]]; c = least(X, y); left[v] = sum((q - sum(a * b for a, b in zip(c, r))) ** 2 for q, r in zip(y, X))
    b = min(left, key=left.get); p, q, r = left[b - 5], left[b], left[b + 5]; print('  own fit of the stretch in the figure, %s: %.0f km/s; leftover at 50, best and 125 km/s: %.1f, %.1f and %.1f percent' % (s, b + 5 * (p - r) / 2 / (p - 2 * q + r), *(100 * math.sqrt(left[v] / n) for v in (50, b, 125))))
print('3. MASSES (Suns), if the star turns once per orbit and fills 90 to 100 percent of its room'); random.seed(1); GRID = [.05 + .002 * i for i in range(726)]; room = [(1 + q) * .49 * q ** (2 / 3) / (.6 * q ** (2 / 3) + math.log(1 + q ** (1 / 3))) for q in GRID]
def ratio(x):
    a, b = 0, len(room) - 1
    while b - a > 1: m = (a + b) // 2; a, b = (m, b) if room[m] < x else (a, m)
    return GRID[a] + .002 * (x - room[a]) / (room[b] - room[a])
Q, L, M2, M1 = [], [], [], []
for _ in range(60000):
    f = random.uniform(.9, 1); K = random.gauss(215.7, 7); v = random.gauss(86, 4) / random.uniform(1.018, 1.036); q = ratio(v / K / f); low = 1.0361e-7 * K ** 3 * P0 * (1 + q) ** 2; s = math.sqrt(1 - random.uniform(0, math.cos(math.radians(65))) ** 2); Q.append(q); L.append(low); M2.append(low / s ** 3); M1.append(q * low / s ** 3)
print('  star : partner', span(Q)); print('  partner, orbit seen edge-on', span(L), '; 97.5 of 100 above %.2f' % pick(L, .025)); print('  tilt 65 to 90 degrees: partner', span(M2), ', star', span(M1))
print('4. SECOND STAR (share of the light)'); S = [o['second'][n] for o in (ONE, TWO) for n in o['second']]; print("  at the partner's speed %.3f to %.3f; largest at any speed the partner could have %.3f; largest at impossible speeds %.3f; a planted star of 0.10 that turns once per orbit comes back as 0.053 to 0.090 (second_star.py)" % (min(s['at88'] for s in S), max(s['at88'] for s in S), max(s['best'] for s in S), max(s['far'] for s in S)))
print('5. HYDROGEN (angstroms)'); H = [o['H alpha'][n] for o in (ONE, TWO) for n in CALM]; print('  line too shallow by %.2f to %.2f, at %.0f to %.0f km/s from the star, %.0f to %.0f km/s wide; mark %.1f (twice %.2f)' % (min(h['core'] for h in H), max(h['core'] for h in H), min(h['cen'] for h in H), max(h['cen'] for h in H), min(h['fwhm'] for h in H), max(h['fwhm'] for h in H), 2 * TEST['glow floor'], TEST['glow floor']))
print('6. BLUE LIGHT'); X = [o['blue'][n] for o in (ONE, TWO) for n in CALM]; print('  extra shallowness at 3,300 to 3,900 angstroms %.3f to %.3f, %.1f to %.1f errors (asked: 5); at 5,000 to 5,440 already %.0f to %.0f percent' % (min(x[0] for x in X), max(x[0] for x in X), min(x[0] / x[1] for x in X), max(x[0] / x[1] for x in X), 100 * min(min(x[3][:4]) for x in X), 100 * max(max(x[3][:4]) for x in X)))
print('  against the metal-rich star:', ', '.join('%.2f +- %.2f' % tuple(o['blue']['hd21'][:2]) for o in (ONE, TWO))); print('  depth of the green and red lines against the calm stars:', {NAME[n]: round(v, 2) for n, v in ONE['fit'].items()})
print('7. REHEARSAL'); print('  known speeds came back within %.1f km/s;' % max(abs(a - b) for key, (a, b) in ((q, TEST[q]) for q in TEST if q.startswith('speed'))), 'smearing by', '; '.join('%s: %.0f' % (u, TEST['width ' + u]['tau2']) for u in ('40', '75', '110')))
