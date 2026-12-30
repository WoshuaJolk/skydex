"""Counts the numbers of the follow-up again.  python3 check.py   (some seconds, no network)
The comparisons of equal colors run in plain Python. The fit needs numpy; without it that part is left out, and the program says so.
light.csv   the star and six quiet stars nearby in SPHEREx's public pictures, fitted with the telescope's own star shape
pairs.csv   the same color on two nights, for quiet stars of 16 fields
edge.csv    what the cameras read more or less from their left to their right edge
spherex_epochs.csv   the page's own table (light in circles), read from the page's folder"""
import sys, os, csv, math
from statistics import median, mean
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
PAGE = os.path.join(H, *['..'] * 4, 'code', 'gaia-dr3-4498863485336982272-luminous-variable-dust', 'spherex_epochs.csv')
wrong = []


def say(what, value, text, by):
    "value counted here, value in the text, allowed difference"
    ok = abs(value - text) <= by
    if not ok: wrong.append(what.strip())
    print('  %-80s %8.2f   text %6g%s' % (what, value, text, '' if ok else '   <-- DIFFERENT'))


percent = lambda x: 100 * (math.exp(x) - 1)
# rows: day, color, light, error, detector, visit, neighbors, column in the camera
D = {}
for r in csv.DictReader(open(os.path.join(H, 'light.csv'))):
    D.setdefault(r['object'], []).append([float(r[k] or -1) for k in ('mjd', 'wavelength_um', 'light_mjy', 'error_mjy', 'detector', 'visit', 'neighbors_mjy', 'camera_column')])
D = {k: sorted(q) for k, q in D.items()}; Q = sorted(k for k in D if k != 'star')
N = {0: 'August 2025', 2: 'March 2026', 3: 'April-May 2026', 4: 'August 2026'}
lim = {u: (min(x[0] for x in D['star'] if x[5] == u) - .02, max(x[0] for x in D['star'] if x[5] == u) + .02) for u in N}
T = {}
for r in csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else PAGE)):
    t, l, f, e = (float(r[k]) for k in ('mjd', 'wavelength_um', 'flux_mjy', 'error_mjy')); u = [k for k, (a, b) in lim.items() if a <= t <= b]
    if f > 0 and u: T.setdefault(r['star'], []).append([t, l, f, e, sum(l >= k for k in (1.12, 1.65, 2.45, 3.82, 4.42)) + 1, u[0], 0])
T = {k: sorted(q) for k, q in T.items()}; QT = [k for k in T if k != 'target']

print('SAME COLOR, TWO NIGHTS (pairs of pictures at most 0.02 micrometers apart, change in %)')


def pairs(E, s, a, b, lo, hi):
    A = [x for x in E[s] if x[5] == 0 and lo < x[1] < hi]
    q = [math.log(y[2] / x[2]) for x in A if a[0] < x[0] < a[1] for y in A if b[0] < y[0] < b[1] and abs(x[1] - y[1]) < .02]
    return (percent(mean(q)), len(q)) if len(q) > 1 else None


d26, d30, d1 = (60913, 60914), (60917, 60918), (60919, 60920)
for what, b, lo, hi, x1, x2 in (('26 to 30 August, 3.1-3.3 micrometers', d30, 3, 3.82, (-4, -3, 1), (-5, -5, 2)), ('26 August to 1 September, 3.4-3.6', d1, 3, 3.82, (-11, -5, -2), (-9, -4, -1)),
                                ('26 August to 1 September, 1.01-1.06', d1, .9, 1.12, (1, -1, -1), (0, -5, 2))):
    for E, O, me, n, x in ((D, Q, 'star', 'our light', x1), (T, QT, 'target', "page's table", x2)):
        z = pairs(E, me, d26, b, lo, hi); q = sorted(r[0] for r in (pairs(E, s, d26, b, lo, hi) for s in O) if r)
        say('%s, %s, %d pairs' % (what, n, z[1]), z[0], x[0], .6); say('    lowest of %d quiet stars' % len(q), q[0], x[1], .6); say('    highest', q[-1], x[2], .6)
for t, l, x in ((60913.66, 3.4229, 10.62), (60913.66, 3.6092, 10.65), (60919.37, 3.4138, 9.75), (60919.37, 3.599, 9.54)):
    say("page's table, day %.2f, %.2f micrometers, mJy" % (t, l), [k[2] for k in T['target'] if abs(k[0] - t) < .01 and abs(k[1] - l) < .001][0], x, .006)

EDGE = {}                                       # what each camera reads more or less from left to right, in ln(light); from quiet stars of 33 fields
for r in csv.DictReader(open(os.path.join(H, 'edge.csv'))): EDGE.setdefault(int(r['camera']), []).append((float(r['middle_column']), float(r['light_percent']) / 100))


def off(d, x):
    "that value at column x, straight lines between the middles of the strips"
    K = EDGE.get(int(d))
    if not K: return 0.
    if x <= K[0][0]: return K[0][1]
    for (a, p), (b, q) in zip(K, K[1:]):
        if x <= b: return p + (q - p) * (x - a) / (b - a)
    return K[-1][1]


DE = {k: [x[:2] + [y / math.exp(off(x[4], x[7])) for y in x[2:4]] + x[4:] for x in q] for k, q in D.items()}
print('  With the edge of the camera corrected (edge.csv):')
K = [x[1] for x in EDGE[4]]; say('camera 4, two left strips against two right strips, in %', 100 * (mean(K[:2]) - mean(K[-2:])), -3.3, .06)
for what, b, x in (('26 to 30 August, 3.1-3.3 micrometers', d30, (-1, 0, 4)), ('26 August to 1 September, 3.4-3.6', d1, (-8, -1, 2))):
    z = pairs(DE, 'star', d26, b, 3, 3.82); q = sorted(r[0] for r in (pairs(DE, s, d26, b, 3, 3.82) for s in Q) if r)
    say(what + ', our light', z[0], x[0], .6); say('    lowest of %d quiet stars' % len(q), q[0], x[1], .6); say('    highest', q[-1], x[2], .6)

print('\nMARCH 2026, THE SAME COLORS IN AUGUST-SEPTEMBER 2026 = 1')


def ratio(s, a, b, lo, hi):
    B = [x for x in D[s] if x[5] == 4]
    q = [math.log(x[2] / median(k)) for x in D[s] if a <= x[0] < b and lo <= x[1] < hi for k in [[y[2] for y in B if abs(y[1] - x[1]) < .04]] if k]
    return (math.exp(median(q)), len(q)) if q else None


for what, a, b, lo, hi, x, y, w in (('14-15 March, 3.0-3.8', 61113, 61115, 3.0, 3.82, 1.03, .99, 1.01), ('17 March, 3.8-4.3', 61116, 61117.5, 3.8, 4.3, 1.11, .98, 1.00), ('19 March, 4.3-4.4', 61118, 61119, 4.28, 4.43, 1.16, .95, 1.03),
                                    ('25 March, 4.4-4.6', 61124, 61125, 4.42, 4.6, 1.46, .95, 1.01), ('28-30 March, 4.4-4.9', 61126, 61131, 4.42, 5.02, 1.45, .96, 1.05)):
    z = ratio('star', a, b, lo, hi); q = sorted(r[0] for r in (ratio(s, a, b, lo, hi) for s in Q) if r)
    say(what + ', %d pictures' % z[1], z[0], x, .012); say('    lowest of %d quiet stars' % len(q), q[0], y, .012); say('    highest', q[-1], w, .012)
say('22 March, 4.99, one picture', ratio('star', 61121, 61122, 4.98, 5.02)[0], 1.28, .012); say('25 March, 4.96, one picture', ratio('star', 61124, 61125, 4.94, 4.98)[0], 1.47, .012)
say('from 19 to 25 March: all light times', ratio('star', 61124, 61125, 4.42, 4.6)[0] / ratio('star', 61118, 61119, 4.28, 4.43)[0], 1.26, .012)
say('the page: dust times 1.30, dust gives 575/675 of the light, so all light times', 1 + .30 * 575 / 675, 1.26, .006)
say('dust at 800 instead of 1000 K alone, 4.34 to 4.52 micrometers: times', math.exp(14388 * (1 / 800 - 1 / 1000) * (1 / 4.34 - 1 / 4.52)), 1.03, .006)

print('\nHOW OFTEN DO QUIET STARS CHANGE LIKE THIS? (pairs.csv)')
R = list(csv.DictReader(open(os.path.join(H, 'pairs.csv')))); q = [r for r in R if r['kind'] == 'quiet']
net = lambda r: (1 + float(r['change_percent']) / 100) / (1 + float(r['other_quiet_stars_change_percent']) / 100) - 1
big = [r for r in q if abs(net(r)) >= .07]
say('comparisons', len(q), 230, 0); say('quiet stars', len({(r['field'], r['quiet_star']) for r in q}), 77, 0); say('fields', len({r['field'] for r in q}), 16, 0); say('changed by 7 % or more against the other quiet stars', len(big), 8, 0)
say('of these in one field', max(sum(r['field'] == f for r in big) for f in {r['field'] for r in big}), 6, 0); say('our star, 26 August to 1 September, against its quiet stars, in %', 100 * [net(r) for r in R if r['kind'] == 'star'][1], -7, .6)

try:
    import numpy as np
except ImportError:
    np = None
if np is None:
    print('\nTHE FIT was left out: numpy is missing here.')
else:
    from fit import near, test, long_light, common, without_common
    print('\nTHE FIT (gain: 16 is needed)')
    D = {k: np.array(q) for k, q in D.items()}; DE = {k: np.array(q) for k, q in DE.items()}; T = {k: np.array(q) for k, q in T.items()}
    g = lambda z: z['gain']; c = lambda z: percent(z['change'])

    def fit(E, s, u, **how):
        A = long_light(E[s]); return test(*A, u, **how) if (A[4] == u).sum() >= 12 and len(np.unique(np.round(A[0][A[4] == u]))) >= 5 and len(near(A[4], u)) > 1 else None

    def edge(E, s, u):                          # own steady level above 4.42 micrometers in this visit
        t, l, y, e, v = long_light(E[s]); return ((v == u) & (l > 4.42)).astype(float)[:, None]

    def free(E, s, u):                          # own steady spectrum of any smooth shape in this visit
        t, l, y, e, v = long_light(E[s]); k = np.arange(3.0, 5.16, .15); return np.array([np.interp(l, k, np.eye(len(k))[j]) for j in range(len(k))]).T * (v == u)[:, None]

    def both(what, z, change, gain):
        say(what + ': change in %', c(z), change, .6)
        if gain: say('    gain', g(z), gain, .6)

    both('March 2026, our light, jump between 19 and 22 March', fit(D, 'star', 2, step=61120.), 25, 54); both('    between 22 and 25 March', fit(D, 'star', 2, step=61122.5), 22, 61)
    both("March 2026, page's table, jump between 19 and 22 March", fit(T, 'target', 2, step=61120.), 24, 37); both('    between 22 and 25 March', fit(T, 'target', 2, step=61122.5), 19, 37)
    both('March 2026, our light, smooth over the whole visit', fit(D, 'star', 2), 37, 44)
    say('March 2026 with a level of its own above 4.42 micrometers: gain, our light', g(fit(D, 'star', 2, extra=edge(D, 'star', 2))), 2, .6); say("    page's table", g(fit(T, 'target', 2, extra=edge(T, 'target', 2))), 2, .6)
    both('August 2025, our light, slow', fit(D, 'star', 0), -15, 28); both('    sudden, between 27 and 30 August', fit(D, 'star', 0, step=60915.), -7.5, 26)
    both('    without what the quiet stars share, slow', without_common(D, 'star', 0, Q), -14, 17); both('    without what the quiet stars share, sudden', without_common(D, 'star', 0, Q, step=60915.), -6, 14)
    both("August 2025, page's table, slow", fit(T, 'target', 0), -14, 20); both('    sudden', fit(T, 'target', 0, step=60915.), -7, 17)
    say('August 2025 with a level of its own above 4.42 micrometers: gain', g(fit(D, 'star', 0, extra=edge(D, 'star', 0))), 30, .6)
    say('August 2025 with a steady spectrum of its own, any smooth shape: gain', g(fit(D, 'star', 0, extra=free(D, 'star', 0))), 18, .6)
    f = common(D, 'star', 0, Q); t, l, y, e, v = long_light(D['star']); i = np.isfinite(f)
    say('    without what the quiet stars share: gain', g(test(t[i], l[i], (y - f)[i], np.hypot(e, .02)[i], v[i], 0, extra=free(D, 'star', 0)[i])), 9, .6)
    print('  With only the edge of the camera corrected:')
    both('August 2025, our light, slow', fit(DE, 'star', 0), -11, 14); both('    sudden, between 27 and 30 August', fit(DE, 'star', 0, step=60915.), -5, 13)
    both('March 2026, our light, smooth over the whole visit', fit(DE, 'star', 2), 39, 57); both('    jump between 19 and 22 March', fit(DE, 'star', 2, step=61120.), 25, 67); both('    jump between 22 and 25 March', fit(DE, 'star', 2, step=61122.5), 22, 75)
    say('    with a level of its own above 4.42 micrometers: gain', g(fit(DE, 'star', 2, extra=edge(DE, 'star', 2))), 3, .6)
    print('  Again without that:')
    both('August 2026, our light', fit(D, 'star', 4), -2, None); both("    page's table", fit(T, 'target', 4), 0, None)
    both('April-May 2026, our light', fit(D, 'star', 3), -26, None); both("    page's table", fit(T, 'target', 3), -19, None)
    for E, O, n in ((D, Q, 'our quiet stars'), (T, QT, "the page's quiet stars")):
        for u, x in ((0, 11.8 if E is D else 5.5), (2, 2.1 if E is D else 17.8)):
            z = [q for q in (fit(E, s, u) for s in O) if q]; say('%s, %d of %s can be judged: highest gain' % (N[u], len(z), n), max(map(g, z)), x, .06)
print('\n' + ('everything agrees' + ('' if np else ' (without the fit)') if not wrong else 'DIFFERENT: ' + '; '.join(wrong)))
