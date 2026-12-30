"""Counts the numbers of this follow-up again. Plain Python 3, no network, about half a minute.
Brightness curves: Xinghang Yu's files beside the parent page. Everything else lies in this folder."""
import csv, math, random
from pathlib import Path
HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[3] / 'code' / 'short-cycles-in-three-red-stars'
C = 299792.458
PI2 = 2 * math.pi


def table(path):
    with open(path, encoding='utf8') as f:
        return list(csv.DictReader(f))


def solve(M, b):
    n = len(b)
    A = [list(M[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i:
                q = A[k][i] / A[i][i]
                for j in range(i, n + 1):
                    A[k][j] -= q * A[i][j]
    return [A[i][n] / A[i][i] for i in range(n)]


def fit(cols, y, w):
    """least squares; w = 1/error^2. Gives the values and the sum of squares."""
    n = len(cols)
    M = [[sum(a * b * c for a, b, c in zip(cols[i], cols[j], w)) for j in range(n)] for i in range(n)]
    B = [sum(a * b * c for a, b, c in zip(cols[i], y, w)) for i in range(n)]
    s = solve(M, B)
    return s, sum(a * a * c for a, c in zip(y, w)) - sum(p * q for p, q in zip(s, B)), M


def middle(x):
    x = sorted(x)
    n = len(x)
    return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2


# 1. SPEED
print('1. SPEED from J1021\'s spectrum (DESI, 20 April 2022)')
S = [(float(r['wavelength_vacuum_A']), float(r['flux_1e-17_erg_s_cm2_A']), float(r['inverse_variance'])) for r in table(HERE / 'j1021-desi.csv')]


def lines(name, L, lo, hi):
    p = [(a, b, c) for a, b, c in S if lo < a < hi and c > 0]
    x = [(a - (lo + hi) / 2) / 50 for a, _, _ in p]
    base = [[1.] * len(p), x, [q * q for q in x]]
    y = [q[1] for q in p]
    w = [q[2] for q in p]

    def chi(v, sig):
        return fit(base + [[math.exp(-.5 * ((a - l * (1 + v / C)) / sig) ** 2) for a, _, _ in p] for l in L], y, w)[1]
    widths = (1.2, 1.6, 2., 2.5, 3.2, 4.)
    rough = min((chi(v, s), v, s) for v in range(-900, 901, 30) for s in widths)
    fine = {}
    for v in range(rough[1] - 90, rough[1] + 91, 3):
        fine[v] = min(chi(v, s) for s in widths)
    best = min(fine, key=fine.get)
    scale = max(1, fine[best] / (len(p) - 5 - len(L)))
    ok = [v for v in fine if fine[v] - fine[best] <= scale]
    print('   %-9s %+d km/s, one error %+d to %+d' % (name, best, min(ok), max(ok)))


lines('sodium', (8185.51, 8197.05), 8140, 8250)
lines('potassium', (7667.02, 7701.09), 7640, 7740)
lines('hydrogen', (6564.61,), 6510, 6630)
V = [float(r['desi_speed_km_s']) for r in table(HERE / 'ordinary-red-dwarfs.csv')]
print('   %d ordinary red dwarfs nearby: %+.0f to %+.0f km/s' % (len(V), min(V), max(V)))
E = [float(r['speed_km_s']) for r in table(HERE / 'same-exposure.csv') if r['warning'] == '0' and r['desi_target'] != '39627980124717454']
print('   %d other stars of the same exposure: middle %+.0f km/s' % (len(E), middle(E)))
across = 4.74047 * math.hypot(.261, 34.239) / 3.904557568868688
print('   across the sky: %.0f km/s. Chance that a flight points that well along our line of sight: 1 in %.0f' % (across, 1 / (1 - math.cos(math.atan(across / 385)))))

# 2. CLOCK
print('2. CLOCK: where in the 69-minute cycle did DESI look?')


def sun_delay(jd, ra, de):
    """seconds that light needs from the Earth to the Sun's place, along the star's direction"""
    n = jd - 2451545.
    g = math.radians((357.528 + .9856003 * n) % 360)
    l = math.radians((280.460 + .9856474 * n) % 360) + math.radians(1.915 * math.sin(g) + .020 * math.sin(2 * g))
    r = 1.00014 - .01671 * math.cos(g) - .00014 * math.cos(2 * g)
    e = math.radians(23.439)
    X, Y, Z = -r * math.cos(l), -r * math.sin(l) * math.cos(e), -r * math.sin(l) * math.sin(e)
    a, d = math.radians(ra), math.radians(de)
    return 499.005 * (X * math.cos(d) * math.cos(a) + Y * math.cos(d) * math.sin(a) + Z * math.sin(d))


OPENED = 2400000.5 + 59689.12155083             # DESI's list of exposures: the moment the shutter opened, UTC
LENGTH = 446.1662
mid = OPENED + LENGTH / 2 / 86400
mid += (69.184 + sun_delay(mid, 155.31152, 7.88491)) / 86400
print('   middle of the exposure at the Sun: day %.6f (full calculation for the solar system\'s middle: 2459689.628272)' % mid)


def curve(name, band):
    out = []
    if band == 'G':
        R = [(float(r['gaia_day']) + 2455197.5, float(r['relative_flux']), float(r['error'])) for r in table(PAGE / (name + '_G.csv'))]
        m = middle([r[2] for r in R]) / 2
        out = [(t - 1.550519768e-8 * (t - 2443144.5003725), y, max(e, m)) for t, y, e in R]
    elif band[0] == 'S':
        R = [(float(r['BTJD']) + 2457000, float(r['residual_electrons_per_s'])) for r in table(PAGE / f'{name}_{band}.csv')]
        m = sum(y * y for _, y in R) / len(R)
        out = [(t, y, math.sqrt(m)) for t, y in R]
    else:
        for r in table(PAGE / f'{name}_ztf{band}.csv'):
            y = 10 ** (-.4 * float(r['relative_mag']))
            out.append((float(r['HJD_minus_2457000']) + 2457000 + 69.184 / 86400, y - 1, .921 * float(r['mag_error']) * y))
    return [(t - mid, y, 1 / e ** 2) for t, y, e in out]


def waves(d, f):
    c = [math.cos(PI2 * f * t) for t, _, _ in d]
    s = [math.sin(PI2 * f * t) for t, _, _ in d]
    return fit([[1.] * len(d), c, s], [q[1] for q in d], [q[2] for q in d])


def clock(sets, label, f0, freqs):
    """one clock for all cameras, each with its own swing. Every camera's errors are scaled to its own scatter."""
    scale = [max(waves(d, f0)[1] / (len(d) - 3), 1e-9) for d in sets]
    best = None
    grid = []
    for f in freqs:
        W = [waves(d, f) for d in sets]
        for k in range(-125, 125):
            p = k / 250
            c, s = math.cos(PI2 * p), math.sin(PI2 * p)     # maximum lies p cycles before DESI's look
            x = 0
            for (v, chi, M), q in zip(W, scale):
                # best swing for a fixed phase: take the free fit and add what the fixed phase costs
                m00, m01, m02, m11, m12, m22 = M[0][0], M[0][1], M[0][2], M[1][1], M[1][2], M[2][2]
                a11, a12, a22 = m11 - m01 ** 2 / m00, m12 - m01 * m02 / m00, m22 - m02 ** 2 / m00
                ux, uy = c, -s
                top = ux * (a11 * v[1] + a12 * v[2]) + uy * (a12 * v[1] + a22 * v[2])
                low = a11 * ux * ux + 2 * a12 * ux * uy + a22 * uy * uy
                full = a11 * v[1] ** 2 + 2 * a12 * v[1] * v[2] + a22 * v[2] ** 2
                x += (chi + full - (top * top / low if top > 0 else 0)) / q
            grid.append((x, p, f))
            if best is None or x < best[0]:
                best = grid[-1]
    ok = [q for q in grid if q[0] - best[0] <= 1]
    print('   %-22s maximum %.3f of a cycle before the look (one error: %.3f to %.3f), cycle %.5f minutes' % (label, best[1], min(q[1] for q in ok), max(q[1] for q in ok), 1440 / best[2]))
    return best


F0 = 1440 / 68.8546
G, R, S45, S46, S72 = (curve('J1021', b) for b in ('G', 'r', 'S45', 'S46', 'S72'))
near = [F0 + k * 1.5e-6 for k in range(-20, 21)]
first = clock([G, R], 'Gaia and ZTF red', F0, near)
for d, n in ((S45, 'TESS, late 2021'), (S46, 'TESS, December 2021'), (S72, 'TESS, late 2023'), (S45 + S46 + S72, 'TESS, all three')):
    clock([d], n, first[2], [first[2]])
clock([G, R, S45, S46, S72], 'all together', F0, near[::2])
print('   the exposure lasts %.2f of a cycle' % (LENGTH / 60 / 68.8546))
for d, n in ((G, 'Gaia'), (R, 'ZTF red')):
    v, chi, M = waves(d, first[2])
    print('   half swing %-8s %.1f +- %.1f%%' % (n, 100 * math.hypot(v[1], v[2]), 100 * math.sqrt(2 * chi / (len(d) - 3) / (M[1][1] + M[2][2]))))

# 3. SMEARED LINES
print('3. SMEAR of the lines by the star\'s spin')
WIN = ((7000, 7150), (7640, 7760), (8140, 8260), (8380, 8480))
R12 = table(HERE / 'red-dwarf-spectra.csv')
V12 = [float(r['sodium_speed']) for r in table(HERE / 'red-dwarf-speeds.csv')]
wave = [float(r['wavelength_A']) for r in R12]
STEP = 15.
grid = [6900 * math.exp(k * STEP / C) for k in range(int(C / STEP * math.log(8650 / 6900)))]


def move(col, v):
    """the spectrum of one star at rest, on the common grid"""
    y = [float(r[col]) for r in R12]
    out, j = [], 0
    for g in grid:
        a = g * (1 + v / C)
        while j < len(wave) - 2 and wave[j + 1] < a:
            j += 1
        q = (a - wave[j]) / (wave[j + 1] - wave[j])
        out.append(y[j] + q * (y[j + 1] - y[j]))
    return out


stars = [(move(f'dwarf{i}', V12[i]), move(f'dwarf{i}_weight', V12[i])) for i in range(12)]


def mean(ids):
    out = [1.] * len(grid)
    for lo, hi in WIN:
        k = [i for i, g in enumerate(grid) if lo - 20 < g < hi + 20]
        level = {s: middle([stars[s][0][i] for i in k]) for s in ids}
        for i in k:
            w = [stars[s][1][i] * level[s] ** 2 for s in ids]
            out[i] = sum(a * stars[s][0][i] / level[s] for a, s in zip(w, ids)) / sum(w)
    return out


def smear(t, spin):
    if spin < STEP:
        return t
    n = math.ceil(spin / STEP) + 1
    k = []
    for i in range(-n, n + 1):
        q = 0
        for j in range(20):
            u = 1 - ((i - .475 + j / 20) * STEP / spin) ** 2
            if u > 0:
                q += .8 * math.sqrt(u) + math.pi * .3 * u        # a turning disk, darker at the rim (0.6)
        k.append(q)
    tot = sum(k)
    out = list(t)
    for lo, hi in WIN:
        for i, g in enumerate(grid):
            if lo - 15 < g < hi + 15:
                out[i] = sum(k[j + n] * t[i + j] for j in range(-n, n + 1)) / tot
    return out


def spin(y, w, model, v0):
    best = {}
    parts = []
    for lo, hi in WIN:
        k = [i for i, a in enumerate(wave) if lo < a / (1 + v0 / C) < hi and w[i] > 0]
        parts.append((k, [(wave[i] / (1 + v0 / C) - (lo + hi) / 2) / ((hi - lo) / 2) for i in k]))
    for s in range(0, 301, 10):
        g = smear(model, s)
        for v in range(-45, 46, 15):
            tot = 0
            for k, x in parts:
                m = []
                for i in k:
                    p = math.log(wave[i] / (1 + (v0 + v) / C) / 6900) * C / STEP
                    j = int(p)
                    m.append(g[j] + (p - j) * (g[j + 1] - g[j]))
                tot += fit([m, [a * b for a, b in zip(m, x)], [a * b * b for a, b in zip(m, x)]], [y[i] for i in k], [w[i] for i in k])[1]
            best[s] = min(best.get(s, 9e99), tot)
    n = sum(len(k) for k, _ in parts)
    s = min(best, key=best.get)
    q = max(1, best[s] / n)
    ok = [a for a in best if (best[a] - best[s]) / q <= 4]
    return s, min(ok), max(ok), (best[0] - best[s]) / q, (best[200] - best[s]) / q


s = spin([float(r['j1021']) for r in R12], [float(r['j1021_weight']) for r in R12], mean(range(12)), 385.)
print('   J1021: %d km/s (two errors: %d to %d). No smear is worse by %.0f in chi2, 200 km/s by %.0f' % s)
print('   the 12 ordinary ones, each against the other 11:', [spin([float(r[f'dwarf{i}']) for r in R12], [float(r[f'dwarf{i}_weight']) for r in R12], mean([j for j in range(12) if j != i]), V12[i])[0] for i in range(12)])
for P in (137.709, 68.8546):
    print('   a star of 0.19 solar radii that turns once in %.1f minutes, seen from the side: %.0f km/s' % (P, PI2 * .19 * 695700 / P / 60))

# 4. PARTNER
print('4. PARTNER')
DAYS = 137.709 / 1440


def partner(K, m, tilt=90):
    f = 1.0361e-7 * K ** 3 * DAYS / math.sin(math.radians(tilt)) ** 3
    lo, hi = .001, 90.
    for _ in range(70):
        q = (lo + hi) / 2
        lo, hi = (q, hi) if q ** 3 / (m + q) ** 2 < f else (lo, q)
    return lo


random.seed(4)
near_max = math.cos(PI2 * .025)
for m in (.12, .17, .25):
    x = sorted(partner((random.gauss(385, 9) - random.choice(V)) / near_max, m) for _ in range(4000))
    print('   red dwarf %.2f suns: partner at least %.2f suns (95 of 100: %.2f to %.2f)' % (m, x[2000], x[100], x[3900]))
print('   the pair\'s own drift +50, 0, -50 km/s: %.2f, %.2f, %.2f suns' % tuple(partner((385 - d) / near_max, .17) for d in (50, 0, -50)))
print('   tilt 77, 65, 55 degrees with the drift of the ordinary ones: %.2f, %.2f, %.2f suns' % tuple(partner((385 - middle(V)) / near_max, .17, i) for i in (77, 65, 55)))


def lobe(P, m, M):
    a = ((P / 525960) ** 2 * (m + M)) ** (1 / 3) * 215.032
    q = (m / M) ** (1 / 3)
    return a, a * .49 * q * q / (.6 * q * q + math.log(1 + q))


for P in (68.8546, 137.709):
    print('   orbit %.1f minutes: room for a star of %.2f solar radii (0.17 beside 0.8 suns)' % (P, lobe(P, .17, .8)[1]))
a = lobe(137.709, .17, .8)[0]
print('   swing of its light, seen from the side: %.0f to %.0f%% (radius 0.19, first term only)' % tuple(100 * .15 * (15 + u) * (1 + g) / (3 - u) * .8 / .17 * (.19 / a) ** 3 for u, g in ((.45, .35), (.75, .85))))
print('   two equal red dwarfs of 0.17 suns would reach %.0f km/s each' % (math.pi * lobe(137.709, .17, .17)[0] * 695700 / 137.709 / 60))

# 5. COLORS
print('5. EXTRA BLUE LIGHT, color g-r')
K = table(HERE / 'colors.csv')
for survey in ('Sloan', 'Pan-STARRS'):
    c = {r['star']: float(r['g']) - float(r['r']) for r in K if r['survey'] == survey}
    o = [v for k, v in c.items() if k.startswith('ordinary')]
    print('   %-10s %d ordinary ones %.2f to %.2f;' % (survey, len(o), min(o), max(o)), ', '.join('%s %.2f' % (k, v) for k, v in c.items() if k[0] == 'J'))
g = curve('J1021', 'g')
f = first[2]
v, chi, M = waves(g, f)
res = [((f / 2 * t + first[1] / 2) % 1, y - v[0] - v[1] * math.cos(PI2 * f * t) - v[2] * math.sin(PI2 * f * t)) for t, y, _ in g]
rest = sorted(abs(r) for _, r in res)
for at, n in ((.75, 'red dwarf in front'), (.25, 'red dwarf behind')):
    k = [r for p, r in res if abs(p - at) < .03]
    print('   green light, %-18s %d looks, %+.0f +- %.0f%% (about -35%% if the blue light were hidden)' % (n + ':', len(k), 100 * sum(k) / len(k), 148.26 * rest[len(rest) // 2] / math.sqrt(len(k))))

# 6. HALVES
print('6. Do neighboring maxima differ? (even minus odd)')
for name, P in (('J1021', 68.8546), ('J1518', 71.437827), ('J0655', 90.893446)):
    for b in ('G', 'r', 'i'):
        if b == 'i' and name != 'J1518':
            continue
        d = curve(name, b)
        f = 1440 / P
        A = [2 * PI2 * f * t for t, _, _ in d]
        cols = [[1.] * len(d), [math.cos(a / 2) for a in A], [math.sin(a / 2) for a in A], [math.cos(a) for a in A], [math.sin(a) for a in A]]
        v, _, _ = fit(cols, [q[1] for q in d], [q[2] for q in d])
        p0 = math.atan2(v[2], v[1]) / PI2
        half = {0: [], 1: []}
        for i, (t, y, w) in enumerate(d):
            x = f * t - p0
            if abs(x - round(x)) < .17:
                half[round(x) % 2].append((y - sum(a * c[i] for a, c in zip(v, cols)), w))
        m = []
        for h in half.values():
            c = sum(r * w for r, w in h) / sum(w for _, w in h)
            u = sum(r for r, _ in h) / len(h)
            m.append((c, sum((r - u) ** 2 for r, _ in h) / (len(h) - 1) / len(h)))
        e = math.sqrt(m[0][1] + m[1][1])
        print('   %s %-7s %+.1f +- %.1f%%, %.1f errors, %d and %d looks' % (name, {'G': 'Gaia', 'r': 'ZTF r', 'i': 'ZTF i'}[b], 100 * (m[0][0] - m[1][0]), 100 * e, abs(m[0][0] - m[1][0]) / e, len(half[0]), len(half[1])))
