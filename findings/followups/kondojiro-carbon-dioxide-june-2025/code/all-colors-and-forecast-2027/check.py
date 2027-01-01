"""Counts the numbers of the follow-up again from the four tables beside this file.  Plain Python 3, no packages, no network, about two seconds.
It is a second program, written by the reader and not by the author: own rock model, own shapes of the bands, own cloud. So it lands near the numbers of the text, not on them.
"ok" means: within half an error for a measured value, within 15 in 100 for most of the rest (a fifth for what hangs on an error alone).  Not counted again here: the light of each picture, the planted clouds, the test on ice."""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
AU, H, C, KB = 1.495978707e11, 6.62607015e-34, 2.99792458e8, 1.380649e-23
GLOW = {'dioxide': (2.6e-3, 4.26, 5.0e5), 'monoxide': (2.5e-4, 4.67, 1.3e6), 'water': (2.8e-4, 2.665, 8.3e4)}  # photons a second for each molecule at 1 au (J. Crovisier's table), micrometers, life in seconds
WIDTH = {'dioxide': .0387, 'monoxide': .0359, 'water': .0762}                                                 # width of one color of the telescope, micrometers
good = bad = 0


def tell(what, text, here, near):
    global good, bad
    ok = abs(text - here) <= near; good += ok; bad += not ok
    print('  %-66s text %8.2f   here %8.2f   %s' % (what, text, here, 'ok' if ok else 'DIFFERS'))


def table(name): return list(csv.DictReader(open(os.path.join(HERE, name))))


def rock(l, r, D, km=33.):
    "warm light of a dark round rock (mJy), warmest under the Sun, cold at night"
    top = (1361 / r ** 2 * .98 / (.9 * .95 * 5.670374e-8)) ** .25; nu = C / (l * 1e-6); s = 0.
    for i in range(40):
        a = (i + .5) / 40 * math.pi / 2; s += math.cos(a) * math.sin(a) / math.expm1(min(700., H * nu / (KB * top * math.cos(a) ** .25)))
    return .95 * 2 * math.pi * 2 * H * nu ** 3 / C ** 2 * s * math.pi / 80 * (km * 500 / (D * AU)) ** 2 * 1e29


def lines(gas, T):
    """colors of the band's lines and the photons each sends, as the gas glows: sunlight lifts a molecule from level J to J+1 or J-1,
    and from that upper level u it falls back to u+1 (long side of the band, share (u+1)/(2u+1)) or to u-1 (short side, u/(2u+1))"""
    if gas == 'water': return [(float(q['micrometer']), float(q['share_%d_kelvin' % T])) for q in table('water-band.csv')]      # calculated beforehand, see README.md
    n0, B0, B1, step = (2349.143, .39022, .38714, 2) if gas == 'dioxide' else (2143.271, 1.92253, 1.90502, 1); up, o = {}, []
    for J in range(0, 80, step):
        w = math.exp(-1.438777 * B0 * J * (J + 1) / T); up[J + 1] = up.get(J + 1, 0.) + w * (J + 1)
        if J: up[J - 1] = up.get(J - 1, 0.) + w * J
    for u, w in up.items():
        o.append((1e4 / (n0 + B1 * u * (u + 1) - B0 * (u + 1) * (u + 2)), w * (u + 1) / (2 * u + 1)))
        if u: o.append((1e4 / (n0 + B1 * u * (u + 1) - B0 * (u - 1) * u), w * u / (2 * u + 1)))
    return o


warmth, known = {'dioxide': 100., 'monoxide': 100., 'water': 100.}, {}      # kelvin, unless said otherwise


def shape(gas, l, T=None):
    "share of the band's light for each micrometer, in a picture of color l"
    T = T or warmth[gas]
    if (gas, T) not in known: known[gas, T] = lines(gas, T)
    s = WIDTH[gas] / 2.35482; o = known[gas, T]; return sum(w * math.exp(-.5 * ((l - x) / s) ** 2) for x, w in o) / sum(w for x, w in o) / (s * math.sqrt(2 * math.pi))


def highest(gas): return max(shape(gas, GLOW[gas][1] - .06 + .002 * i) for i in range(61))


def light(gas, Q, l, r, D, T=None, part=None):
    "mJy within 12.3 arcseconds at color l for Q molecules a second; the gas leaves at 0.8 km/s over the root of the distance from the Sun"
    g, l0, life = GLOW[gas]; v = 800 / math.sqrt(r); rho = 12.3 / 206264.806 * D * AU; far = v * life * r * r; N = 0.
    s0 = 0.
    for i in range(1, 1201):                                                                                       # shells from the body outward
        s1 = rho * (i / 400 if i <= 400 else 10 ** ((i - 400) / 800 * 3)); s = (s0 + s1) / 2; N += (s1 - s0) * math.exp(-s / far) * (1. if s <= rho else 1 - math.sqrt(1 - (rho / s) ** 2)); s0 = s1
    F = Q / v * N * g / r ** 2 * H * C / (l0 * 1e-6) / (4 * math.pi * (D * AU) ** 2); return F * (shape(gas, l, T) if part is None else part) * l * l * 1e-6 / C * 1e29


def fit(X, y, e):
    "weighted least squares, any number of unknowns -> values, errors"
    n = len(X[0]); A = [[sum(x[i] * x[j] / s / s for x, s in zip(X, e)) for j in range(n)] + [float(i == j) for j in range(n)] for i in range(n)]; b = [sum(x[i] * v / s / s for x, v, s in zip(X, y, e)) for i in range(n)]
    for i in range(n):
        k = max(range(i, n), key=lambda j: abs(A[j][i])); A[i], A[k] = A[k], A[i]; p = A[i][i]; A[i] = [a / p for a in A[i]]
        for j in range(n):
            if j != i: q = A[j][i]; A[j] = [a - q * c for a, c in zip(A[j], A[i])]
    K = [r[n:] for r in A]; return [sum(K[i][j] * b[j] for j in range(n)) for i in range(n)], K


def pick(rows, det, *w): return [(float(q['micrometer']), float(q['mJy']), float(q['error_mJy']), float(q['sun_au']), float(q['earth_au'])) for q in rows if q['detector'] == str(det) and not q['left_out'] and any(a <= float(q['micrometer']) <= b for a, b in w)]


def middle(v): v = sorted(v); n = len(v); return (v[n // 2] + v[(n - 1) // 2]) / 2


def band(rows, gas):
    "light of the gas at its highest color above what lies beside the band -> light, error, rock there, step across the band and its error, pictures in and beside"
    if gas == 'water': on = (2.60, 2.74); R = pick(rows, 4, (2.43, 2.58), on, (2.76, 2.86)); need = 3
    else: on = (4.63, 4.715); R = pick(rows, 6, (4.43, 4.61), on, (4.74, 5.01)); need = 4
    inside = [q for q in R if on[0] <= q[0] <= on[1]]
    if not inside or len(R) - len(inside) < need: return None
    r, D = middle(q[3] for q in R), middle(q[4] for q in R); at = GLOW[gas][1]; top = highest(gas); X, y, e = [], [], []
    for l, v, s, a, b in R:
        k = (at / l) ** 2 if gas == 'water' else rock(l, r, D) / rock(at, r, D); f = 1. if gas == 'water' else rock(l, r, D) / rock(l, a, b); X.append([k, k * (l - at) / .1, shape(gas, l) / top]); y.append(v * f); e.append(s * f)
    m = [abs(v) for v in y]
    for _ in range(5): p, K = fit(X, y, [math.hypot(s, .1 * abs(a)) for s, a in zip(e, m)]); m = [x[0] * p[0] + x[1] * p[1] for x in X]      # 10 in 100 for the turning of the body
    o = dict(G=p[2], e=K[2][2] ** .5, rock=p[0], on=len(inside), off=len(R) - len(inside), r=r, D=D, step=None)
    if gas == 'water':
        z = []
        for a, b in ((2.43, 2.58), (2.76, 2.86)):
            s = [(v * (l / at) ** 2, math.hypot(e, .1 * v) * (l / at) ** 2) for l, v, e, _, _ in R if a <= l <= b]; w = sum(1 / q[1] ** 2 for q in s); z.append((sum(q[0] / q[1] ** 2 for q in s) / w, w ** -.5) if s else None)
        if not all(z): return None
        o['step'] = z[1][0] / z[0][0] - 1; o['estep'] = z[1][0] / z[0][0] * math.hypot(z[0][1] / z[0][0], z[1][1] / z[1][0])
    return o


def spread(X, y, e):
    "fit with a scatter of the bodies' own"
    s = 0.
    for _ in range(80): t = [math.hypot(a, s) for a in e]; p, K = fit(X, y, t); r = [v - sum(a * b for a, b in zip(x, p)) for x, v in zip(X, y)]; s = max(0., s * s + sum((q * q - a * a) / a ** 4 for q, a in zip(r, t)) / sum(a ** -4 for a in t)) ** .5
    return p, K, s, max(abs(a) / b for a, b in zip(r, t))


if __name__ == '__main__':
    K, Z, A3 = table('kondojiro-light.csv'), table('quiet-asteroids-light.csv'), table('atlas3i-light.csv'); V = {n: [q for q in K if q['visit'] == n] for n in ('June 2025', 'April 2026', 'September 2026')}
    print('Pictures'); tell('measured', 401, len(K), 0); tell('clean enough', 252, sum(not q['left_out'] for q in K), 0)

    print('Twenty quiet asteroids: what they show in the bands, as a share of their own light'); quiet = {}

    def calm(gas):
        q = [b for b in (band([x for x in Z if x['asteroid'] == n], gas) for n in sorted({x['asteroid'] for x in Z})) if b]; Y, E = [b['G'] / b['rock'] for b in q], [b['e'] / b['rock'] for b in q]; o = {gas: spread([[1.]] * len(q), Y, E), gas + ', bodies': len(q)}
        if gas == 'water': o['water, step'] = spread([[1., b['step']] for b in q], Y, E)
        return o

    for gas in ('monoxide', 'water'): quiet.update(calm(gas)); print('  %-9s %d can be judged, the farthest from the others %.1f errors (5 would be a sighting)' % (gas, quiet[gas + ', bodies'], quiet[gas][3]))

    print('Kondojiro, light above that (mJy), and molecules for each of carbon dioxide'); per = {}
    dioxide = {'June 2025': ((4.2515, 2.97, .14), (4.288, 1.94, .16)), 'April 2026': ((4.2752, 3.69, .34),)}; where = {'June 2025': (3.058, 2.484), 'April 2026': (3.542, 3.290)}; Q = {}      # light in the band above the rock, from the page this belongs to
    for n, P in dioxide.items():
        one = lambda l, T: light('dioxide', 1., l, *where[n], T=T); Q[n] = sum(sum(v * one(l, T) / e ** 2 for l, v, e in P) / sum((one(l, T) / e) ** 2 for l, v, e in P) for T in (60., 80., 100., 120., 140.)) / 5
        print('  carbon dioxide, %s: %.2f x 10^26 molecules a second (middle of 60 to 140 kelvin; about a quarter more with the light that blurring and the sky ring take away)' % (n, Q[n] / 1e26))
    warm = range(60, 151, 15); each = {(n, T): sum(v * light('dioxide', 1., l, *where[n], T=float(T)) / e ** 2 for l, v, e in P) / sum((light('dioxide', 1., l, *where[n], T=float(T)) / e) ** 2 for l, v, e in P) for n, P in dioxide.items() for T in warm}
    more = [each['April 2026', a] / each['June 2025', b] for a in warm for b in warm]; tell('April over June, least (gas of 60 to 150 kelvin in both)', 1.9, min(more), .1); tell('   most', 2.7, max(more), .15)
    one = [v / light('dioxide', 1e26, l, *where['June 2025']) for l, v, _ in dioxide['June 2025']]; tell("June's two pictures at 100 kelvin, second over first", 1.05, one[1] / one[0], .05)
    R = pick(V['June 2025'], 5, (4.0, 4.19), (4.33, 4.43)); k = [rock(l, *where['June 2025']) for l, *_ in R]; high = sum(v * a / e ** 2 for (l, v, e, _, _), a in zip(R, k)) / sum((a / e) ** 2 for (_, _, e, _, _), a in zip(R, k))
    for T in (80., 100.):
        a = sum(v * light('dioxide', 1., l, *where['June 2025'], T=T) / e ** 2 for l, v, e in dioxide['June 2025']) / sum((light('dioxide', 1., l, *where['June 2025'], T=T) / e) ** 2 for l, v, e in dioxide['June 2025']); l, v, e, _, _ = pick(V['June 2025'], 5, (4.305, 4.316))[0]
        there = high * rock(l, *where['June 2025']) + light('dioxide', a, l, *where['June 2025'], T=T); print('  June 2025 at %.3f micrometers: %.2f +- %.2f mJy, rock and gas of %.0f kelvin would give %.2f: %.1f errors' % (l, v, e, T, there, (v - there) / e))
    tell('   errors too faint at 100 kelvin (1 to 3 in the three measurements we have)', 2, (there - v) / e, 1)

    def above(n, gas, step=False):
        "light above what the quiet asteroids show; step: corrected for water bound in the rock, which darkens the far side of the band"
        b = band(V[n], gas)
        if not b: return None
        p, C2, s, _ = quiet[gas + ', step' * step]; x = [1., b['step']] if step else [1.]; k = range(len(x)); per[n, gas] = light(gas, Q[n], GLOW[gas][1], b['r'], b['D'], part=highest(gas))
        return b['G'] - b['rock'] * sum(a * c for a, c in zip(x, p)), math.sqrt(b['e'] ** 2 + b['rock'] ** 2 * (s * s + sum(x[i] * C2[i][j] * x[j] for i in k for j in k) + (p[1] * b['estep'] if step else 0) ** 2)), b['on'], b['off']

    def ratios(gas, L, *t):
        L = [(v / per[n, gas], e / per[n, gas]) for n, (v, e, _, _) in L]; w = sum(e ** -2 for _, e in L); m = sum(v / e / e for v, e in L) / w; e = w ** -.5; return m, e, max(m, 0) + 3 * e

    L = []
    for n, t, e in (('June 2025', .05, .68), ('April 2026', .06, .18)): b = above(n, 'monoxide'); L.append((n, b)); tell('monoxide, %s (%d in the band, %d beside)' % (n, b[2], b[3]), t, b[0], e / 2); tell('   its error', e, b[1], .15 * e)
    m, e, u = ratios('monoxide', L); tell('monoxide for each of carbon dioxide', .2, m, .4); tell('   its error', .8, e, .12); tell('   below (value plus three errors)', 2.6, u, .39)
    print('  water, June 2025: ' + ("can't tell, no clean picture on the far side of the band" if not above('June 2025', 'water') else 'can be judged'))
    for T, t in ((30., 3.1), (60., 3.5), (150., 4.5), (100., 4.)):      # 100 kelvin last: the lines after this one use it
        U = []; warmth['water'] = T; known.clear(); quiet.update(calm('water'))
        for step in (False, True): b = above('April 2026', 'water', step); m, e, u = ratios('water', [('April 2026', b)]); U.append(u); print('  water of %.0f kelvin, April 2026, %s correction for bound water: %.2f +- %.2f mJy, %.1f +- %.1f for each of carbon dioxide, below %.1f' % (T, 'with' if step else 'without', b[0], b[1], m, e, u))
        tell('   the light, middle of both', .09, (above('April 2026', 'water')[0] + b[0]) / 2, .06); tell('   below, middle of both (they show how soft this limit is)', t, sum(U) / 2, .15 * t) if T < 150 else print('     below, middle of both: %.1f. Our other count has %.1f here; the text stops at 100 kelvin' % (sum(U) / 2, t))
    for n, gas, t in (('June 2025', 'monoxide', 20), ('April 2026', 'monoxide', 4), ('April 2026', 'water', 5)): tell('%s, %s: 5 errors, a sighting, would be molecules' % (gas, n), t, 5 * above(n, gas)[1] / per[n, gas], .2 * t)

    warmth['water'] = 60.; known.clear(); print('Known answer: comet 3I/ATLAS, December 2025 (molecules for each of water, water of 60 kelvin)'); a, b = band(A3, 'monoxide'), band([q for q in A3], 'water'); r, D = a['r'], a['D']; side = pick(A3, 5, (4.08, 4.20), (4.33, 4.41)); base = sum(q[1] for q in side) / len(side); on = pick(A3, 5, (4.23, 4.29))
    m, w = a['G'] / light('monoxide', 1., 4.67, r, D, part=highest('monoxide')), b['G'] / light('water', 1., 2.665, r, D, part=highest('water')); d = sum((v - base) / light('dioxide', 1., l, x, y) for l, v, _, x, y in on) / len(on); tell('carbon monoxide', .56, m / w, .08); tell('carbon dioxide', .22, d / w, .03)

    print('Forecast for 12 June 2027 (Sun 4.78 au, Earth 4.43), mJy at 4.275 micrometers'); r, D = 4.782, 4.428; far = lambda n: (where[n][0] / r) ** 1.5 * where[n][1] / D      # light of a steady leak: 1/r^2 for the sunlight, 1/D^2 for the way, times D because the circle holds more of the cloud, times root r because the gas is slower
    for what, t, h in (('leak as in April 2026', 1.77, 3.69 * far('April 2026')), ('falling with the square of the distance from then on', .97, 3.69 * far('April 2026') * (3.542 / r) ** 2), ('leak as in June 2025, full model', .78, light('dioxide', Q['June 2025'], 4.275, r, D)), ('falling from June 2025 on, full model', .32, light('dioxide', Q['June 2025'], 4.275, r, D) * (3.058 / r) ** 2), ('leak as in April 2026, full model', 1.77, light('dioxide', Q['April 2026'], 4.275, r, D))): tell(what, t, h, .04)
    print('  the same gas in another color, light over that at 4.275 (60, 100, 140 kelvin):'); print('   ', '   '.join('%.3f: %s' % (l, ' '.join('%.2f' % (shape('dioxide', l, T) * l * l / shape('dioxide', 4.275, T) / 4.275 ** 2) for T in (60., 100., 140.))) for l in (4.235, 4.255, 4.265, 4.285, 4.29)))
    tell('4.255 micrometers, 100 kelvin', 1.1, shape('dioxide', 4.255) * 4.255 ** 2 / shape('dioxide', 4.275) / 4.275 ** 2, .03); tell('4.290 micrometers, 100 kelvin', .64, shape('dioxide', 4.29) * 4.29 ** 2 / shape('dioxide', 4.275) / 4.275 ** 2, .03)

    print('\n%d of %d agree' % (good, good + bad))
