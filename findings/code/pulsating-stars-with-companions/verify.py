"""Recomputes the quoted numbers from the tables in this folder. Standard library only, under a minute. Usage: python3 verify.py"""
import csv, os, random
from datetime import date
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin, sqrt
from operator import mul

HERE = os.path.dirname(os.path.abspath(__file__)); T0 = 2457936.875; LIGHT = 499.005; bad = 0; rng = random.Random(1)
def num(v):
    try: return float(v)
    except ValueError: return v
def table(n): return [{k: v if k == 'gaia_dr4' else num(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(HERE, n)))]
def check(what, got, want, tol):
    global bad; ok = abs(got - want) <= tol; bad += not ok; print(('ok   ' if ok else 'FAIL ') + f'{what}: {got:.5g}' + ('' if ok else f'   expected {want} +- {tol}'), flush=True)


# --- least squares ---------------------------------------------------------------------------------------------
def inverse(M):
    n = len(M); A = [list(r) + [float(i == j) for j in range(n)] for i, r in enumerate(M)]
    for a in range(n):
        p = max(range(a, n), key=lambda k: abs(A[k][a])); A[a], A[p] = A[p], A[a]; d = A[a][a]; A[a] = [v / d for v in A[a]]
        for b in range(n):
            if b != a and A[b][a]: w = A[b][a]; A[b] = [u - w * v for u, v in zip(A[b], A[a])]
    return [r[n:] for r in A]
def dot(a, b): return sum(map(mul, a, b))
def linear(cols, y):
    """columns and data already divided by the errors; returns coefficients, covariance, residuals"""
    size = [sqrt(dot(c, c)) or 1. for c in cols]; q = [[v / s for v in c] for c, s in zip(cols, size)]; n = len(q); M = [[0.] * n for _ in q]
    for a in range(n):
        for b in range(a, n): M[a][b] = M[b][a] = dot(q[a], q[b])
    V = inverse(M); r = [dot(c, y) for c in q]; k = [dot(row, r) for row in V]; res = list(y)
    for c, v in zip(q, k): res = [a - v * b for a, b in zip(res, c)]
    return [a / s for a, s in zip(k, size)], [[V[i][j] / size[i] / size[j] for j in range(n)] for i in range(n)], res
def fit(f, start, step):
    """least squares for a function that returns residuals; returns values, covariance, chi2"""
    p = list(start); r = f(p); c = dot(r, r); lam = 1e-3
    for _ in range(60):
        J = [[(a - b) / (2 * h) for a, b in zip(f([v + h * (i == k) for k, v in enumerate(p)]), f([v - h * (i == k) for k, v in enumerate(p)]))] for i, h in enumerate(step)]
        N = [[dot(a, b) for b in J] for a in J]; g = [dot(a, r) for a in J]; moved = False
        for _ in range(12):
            d = inverse([[v * (1 + lam * (i == j)) for j, v in enumerate(row)] for i, row in enumerate(N)]); q = [v - dot(row, g) for v, row in zip(p, d)]; r1 = f(q); c1 = dot(r1, r1)
            if c1 < c: moved = c - c1; p, r, c, lam = q, r1, c1, lam / 10; break
            lam *= 5
        if not moved or moved < 1e-7: break
    return p, inverse(N), c
def draw(p, V):
    n = len(p); L = [[0.] * n for _ in p]
    for i in range(n):
        for j in range(i + 1): s = V[i][j] - dot(L[i][:j], L[j][:j]); L[i][j] = sqrt(max(s, 0)) if i == j else s / L[j][j]
    z = [rng.gauss(0, 1) for _ in p]; return [v + dot(L[i], z) for i, v in enumerate(p)]
def percent(x, q): x = sorted(x); k = (len(x) - 1) * q / 100; i = int(k); return x[i] + (k - i) * (x[min(i + 1, len(x) - 1)] - x[i])


# --- orbits ----------------------------------------------------------------------------------------------------
def anomaly(t, P, e, Tp):
    out = []
    for v in t:
        M = 2 * pi * (((v - T0 - Tp) / P) % 1); E = M + e * sin(M)
        for _ in range(30):
            d = (E - e * sin(E) - M) / (1 - e * cos(E)); E -= d
            if abs(d) < 1e-11: break
        out.append(E)
    return out
def ellipse(t, P, e, Tp): E = anomaly(t, P, e, Tp); b = sqrt(1 - e * e); return [cos(v) - e for v in E], [b * sin(v) for v in E]
def distance(t, P, e, w, Tp): X, Y = ellipse(t, P, e, Tp); return [x * sin(w) + y * cos(w) for x, y in zip(X, Y)]                # in units of a sin i
def velocity(t, P, e, w, Tp): return [cos(atan2(y, x) + w) + e * cos(w) for x, y in zip(*ellipse(t, P, e, Tp))]                  # in units of K1
def allowed(P, e): return 300 < P < 9000 and 0 <= e < .93

EXTRA = {'ASAS-SN V': 100, 'ASAS-SN g': 70, 'Catalina': 150, 'SuperWASP': 80, 'Gaia G': 40, 'Gaia BP': 60, 'Gaia RP': 60, 'TESS': 50}; ZERO = {'Gaia BP': 300, 'Gaia RP': 300}
class Pulses:
    """delay = constant + drift (+ slow period change) + zero points of the data sets (held to 0 +- 200 or 300 s) + size * distance"""
    def __init__(s, sets, change=True, name='pulse_times_sb796.csv', extra=None, hold=True):
        R = [dict(r, b='TESS' if r['data_set'][:4] == 'TESS' else r['data_set']) for r in table(name)]; R = [r for r in R if r['b'] in sets]; s.t = [r['bjd_tdb'] for r in R]
        s.w = [1 / hypot(r['error_s'], extra or EXTRA[r['b']]) for r in R]; x = [(t - T0) / 1000 for t in s.t]; free = sets[1:]; s.pad = [0.] * (len(free) if hold else 0)
        cols = [[1.] * len(x), x] + ([[v * v for v in x]] if change else []) + [[float(r['b'] == b) for r in R] for b in free]; first = len(cols) - len(free)
        s.cols = [[a * b for a, b in zip(c, s.w)] + [1 / ZERO.get(free[j], 200) if j == i - first else 0. for j in range(len(s.pad))] for i, c in enumerate(cols)]; s.y = [r['delay_s'] * w for r, w in zip(R, s.w)] + s.pad
    def lin(s, p=None): return linear(s.cols + ([[a * b for a, b in zip(distance(s.t, *p), s.w)] + s.pad] if p else []), s.y)
    def steady(s): r = s.lin()[2]; return dot(r, r)
    def res(s, p): return s.lin(p)[2] if allowed(p[0], p[1]) else [1e3] * len(s.y)
    def fit(s, prior=None):
        if prior: return fit(lambda p: s.res(p) + [(a - b) / c for a, b, c in zip(p, *prior)], prior[0], (1, 1e-3, 1e-3, 1))
        return min((fit(s.res, q, (1, 1e-3, 1e-3, 1)) for q in ((2300, .3, 2.8, 800), (2450, .5, 2.6, 800))), key=lambda z: z[2])

class Sky:
    """position along the scan = place + parallax + motion + orbit"""
    def __init__(s, name, extra):
        R = [r for r in table(name) if r['used']]; s.t = [r['bjd'] for r in R]; w = [1 / hypot(r['error_mas'], extra) for r in R]; S = [sin(radians(r['scan_angle_deg'])) for r in R]; C = [cos(radians(r['scan_angle_deg'])) for r in R]
        x = [(t - T0) / 365.25 for t in s.t]; f = lambda *c: [v * k for v, k in zip(map(mul, *c) if len(c) == 2 else c[0], w)]; s.S, s.C = f(S), f(C); s.base = [s.S, s.C, f([r['parallax_factor'] for r in R]), f(S, x), f(C, x)]; s.y = f([r['along_scan_mas'] for r in R])
    def lin(s, p=None):
        if p: X, Y = ellipse(s.t, *p); return linear(s.base + [list(map(mul, a, b)) for a in (X, Y) for b in (s.C, s.S)], s.y)
        return linear(s.base, s.y)
    def fit(s, start): return fit(lambda p: s.lin(p)[2] if allowed(p[0], p[1]) else [1e2] * len(s.y), start, (1, 1e-3, 1))
def shape(k):
    """size and inclination from the last four constants (Thiele-Innes)"""
    A, B, F, G = k[-4:]; u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F; a = sqrt(u + sqrt(max(u * u - v * v, 0))); return a, acos(max(-1, min(1, v / a / a)))

def joint(P, S, start):
    """one orbit for both; P, e, Tp, w, size on the sky, inclination, node; the size in the pulses stays free"""
    keep = []
    for c in S.base:                                                    # orthonormal base of place, parallax, motion
        for q in keep: d = dot(c, q); c = [a - d * b for a, b in zip(c, q)]
        d = sqrt(dot(c, c)); keep.append([a / d for a in c])
    def res(p):
        if not (allowed(p[0], p[1]) and p[4] > 0 and 0 < p[5] < pi): return [50.] * (len(S.t) + len(P.y))
        X, Y = ellipse(S.t, *p[:3]); w, a, i, O = p[3:]; A, B = a * (cos(w) * cos(O) - sin(w) * sin(O) * cos(i)), a * (cos(w) * sin(O) + sin(w) * cos(O) * cos(i)); F, G = a * (-sin(w) * cos(O) - cos(w) * sin(O) * cos(i)), a * (-sin(w) * sin(O) + cos(w) * cos(O) * cos(i))
        r = [m - (x * A + y * F) * c - (x * B + y * G) * s for m, x, y, c, s in zip(S.y, X, Y, S.C, S.S)]
        for q in keep: d = dot(r, q); r = [a - d * b for a, b in zip(r, q)]
        return r + P.lin((p[0], p[1], p[3], p[2]))[2]
    return fit(res, start, (1, 1e-3, 1, 1e-3, 1e-3, 1e-3, 1e-3))

def companion(a_au, P, m1):
    f = a_au ** 3 / (P / 365.25) ** 2; lo, hi = .01, 50.
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if m ** 3 / (m1 + m) ** 2 < f else (lo, m)
    return m
CAT = {r['star']: r for r in table('gaia_dr4_values.csv')}
def parallax(g): return g['parallax_mas'] - g['tentative_parallax_bias_mas']


print('1. SB 796, pulses alone, no measurement by Gaia')
OTHERS = ['ASAS-SN g', 'ASAS-SN V', 'TESS', 'SuperWASP', 'Catalina']; GAIA = ['Gaia G', 'Gaia BP', 'Gaia RP', 'ASAS-SN V', 'ASAS-SN g', 'TESS']; G = CAT['SB 796']
prior = ([G['period_d'], G['eccentricity'], radians(G['arg_periastron_deg']), G['t_periastron_d_after_2017_5']], [G['period_err'], G['eccentricity_err'], radians(G['arg_periastron_err']), G['t_periastron_err']])
P = Pulses(OTHERS); x, V, chi = P.fit(); c, cv, _ = P.lin(x); per_myr = 2 / 86400 / 1e6 * .26585 * 365.25e6
check('pulse timings', len(P.t), 59, 0); check('period (d)', x[0], 2417, 1); check('  error', sqrt(V[0][0]), 15, .6); check('eccentricity', x[1], .45, .005); check('  error', sqrt(V[1][1]), .06, .005)
check('size (light-seconds)', abs(c[-1]), 703, 1); check('  error', sqrt(cv[-1][-1]), 22, .6); check('range early to late (minutes)', 2 * abs(c[-1]) * sqrt(1 - (x[1] * cos(x[2])) ** 2) / 60, 22, .3)
check('chi2 of a steady pulse with slow period change', P.steady(), 1082, 1); check("chi2 with Gaia's orbit, moved within its errors", P.fit(prior)[2], 81, 1)
check('slow period change (days per million years)', c[2] * per_myr, .09, .005); check('  error', sqrt(cv[2][2]) * per_myr, .01, .003)
check('chi2 without a slow period change', Pulses(OTHERS, False).fit()[2], 111, 1); check('  with it', chi, 68, 1)
ecc = [Pulses(s, q).fit()[0][1] for s in (OTHERS, GAIA, GAIA + ['SuperWASP', 'Catalina']) for q in (True, False)]; check('eccentricity from the pulses, lowest of six fits', min(ecc), .45, .005); check('  highest', max(ecc), .57, .005)
A = Pulses(['ASAS-SN g', 'ASAS-SN V']); y, yv, _ = A.fit(); check('ASAS-SN alone: timings', len(A.t), 44, 0); check('  period (d)', y[0], 2366, 1); check('  error', sqrt(yv[0][0]), 32, .6); check('  chi2 of a steady pulse', A.steady(), 645, 1); check("  chi2 with Gaia's orbit, moved within its errors", A.fit(prior)[2], 47, 1)

print("2. SB 796, Gaia's single positions, no pulses")
S = Sky('sky_positions_sb796.csv', .03); r = S.lin()[2]; f, fv, fchi = S.fit((2010.4, .358, 851.5)); a, i = shape(S.lin(f)[0]); plx = parallax(G)
check('positions used', len(S.t), 956, 0); check('chi2 without orbit', dot(r, r), 5027, 1); check('  with orbit', fchi, 934, 1); check('period (d)', f[0], 2259, 3); check('  error', sqrt(fv[0][0]), 282, 4); check('eccentricity', f[1], .28, .005); check('  error', sqrt(fv[1][1]), .07, .005)
at = fit(lambda q: S.lin((2400, *q))[2], f[1:], (1e-3, 1))[2]; check('chi2 lost at 2,400 days', at - fchi, .2, .1); check('size from the sky alone (light-seconds)', a * sin(i) / plx * LIGHT, 586, 2)
sizes = []
while len(sizes) < 300:
    d = draw(f, fv)
    if d[0] > 600 and 0 < d[1] < .9: k, kv, _ = S.lin(d); a, i = shape(draw(k, kv)); sizes.append(a * sin(i) / plx * LIGHT)
check('  error', (percent(sizes, 84) - percent(sizes, 16)) / 2, 60, 8)

print('3. SB 796, one orbit for both')
j, jv, jchi = joint(P, S, (2400, .3, 800, 2.74, .61, .63, 1.)); q = (j[0], j[1], j[3], j[2]); c, cv, _ = P.lin(q); ce = sqrt(cv[-1][-1])
check('period (d)', j[0], 2410, 1); check('  error', sqrt(jv[0][0]), 18, .6); check('eccentricity', j[1], .30, .005); check('  error', sqrt(jv[1][1]), .03, .005); check('chi2 lost by sharing', jchi - fchi - chi, 10, .5)
g = [0, 0, 0, 0, sin(j[5]), j[4] * cos(j[5]), 0]; check('size from the pulses (light-seconds)', c[-1], 682, 1); check('  error', ce, 21, .6); check('size from the sky', j[4] * sin(j[5]) / plx * LIGHT, 660, 1); check('  error', sqrt(dot(g, [dot(row, g) for row in jv])) / plx * LIGHT, 62, 1)
m = []
while len(m) < 4000:
    d = draw(j, jv)
    if 0 < d[1] < .9 and d[5] > .1: m.append(companion((c[-1] + ce * rng.gauss(0, 1)) / LIGHT / sin(d[5]), d[0], .65))
check('companion (solar masses) if the pulsator has 0.65: low', percent(m, 16), .66, .02); check('  middle', percent(m, 50), .75, .02); check('  high', percent(m, 84), .87, .02)
day = lambda *d: date(*d).toordinal() + 1721424.5; K1 = c[-1] / LIGHT * 149597870.7 * 2 * pi / j[0] / 86400 / sqrt(1 - j[1] ** 2); v = lambda *d: K1 * velocity([day(*d)], *q)[0]
check('orbital velocity (km/s, half range)', K1, 6.5, .05); check('swing of the apparent pulse period (millionths of a day)', .26585 * K1 / 299792.458 * 1e6, 5.7, .1); check('velocity in January 2027 against January 2018 (km/s)', v(2027, 1, 10) - v(2018, 1, 10), -10.5, .4); check('  in August 2027', v(2027, 8, 1) - v(2018, 1, 10), -7.3, .4)

print('4. Other RR Lyrae stars, tried with the orbit of SB 796')
T = table('comparison_stars.csv'); own = [r for r in T if r['gaia_dr4'] == G['gaia_dr4']][0]; rest = [r for r in T if r is not own]; before, after = (lambda r: r['chi2_without_orbit'] / r['timings']), (lambda r: r['chi2_with_orbit_of_sb796'] / r['timings']); fails = [r for r in rest if before(r) > 5]
check('other stars', len(rest), 26, 0); check('SB 796, chi2 per timing without orbit', before(own), 14.4, .05); check('  with it', after(own), 1.2, .05); check('others with drifting pulses (above 5 per timing)', len(fails), 13, 0); check('  the best of them with the orbit', min(map(after, fails)), 2.65, .05)

print('5. V1397 Cygni')
G = CAT['V1397 Cyg']; w = radians(G['arg_periastron_deg']) + pi; q = (G['period_d'], G['eccentricity'], w, G['t_periastron_d_after_2017_5']); P = Pulses(['ASAS-SN V', 'ASAS-SN g'], True, 'pulse_times_v1397cyg.csv', 200, False); c, cv, r = P.lin(q); plx = parallax(G)
check('pulse timings', len(P.t), 35, 0); check('size from the pulses (light-seconds)', c[-1], 1001, 1); check('  error', sqrt(cv[-1][-1]), 115, 1); check('range early to late (minutes)', 2 * c[-1] * sqrt(1 - (q[1] * cos(w)) ** 2) / 60, 32, .3); check('chi2 of a steady pulse with slow drift', P.steady(), 105, 1); check('  with the sky orbit', dot(r, r), 29, 1)
S = Sky('sky_positions_v1397cyg.csv', .06); f, fv, _ = S.fit((967.5, .448, -108.9)); a, i = shape(S.lin(f)[0]); own = a * sin(i) / plx; cat = G['semi_major_axis_mas'] * sin(radians(G['inclination_deg'])) / plx; speed = lambda s, P_, e_: 29.785 * s / (P_ / 365.25) / sqrt(1 - e_ * e_)
check("size from the sky, Gaia's orbit (light-seconds)", cat * LIGHT, 936, 2); check('  our fit to the single positions', own * LIGHT, 925, 2); check('  its period (d)', f[0], 971.5, .3); check('    error', sqrt(fv[0][0]), 4.1, .1); check("velocity from the sky, Gaia's orbit (km/s)", speed(cat, *q[:2]), 23.6, .1); check('  our fit', speed(own, f[0], f[1]), 23.1, .1)
R = table('velocities_v1397cyg.csv'); t = [r['bjd'] for r in R]; W = [1 / r['error_km_s'] for r in R]; y = [r['velocity_km_s'] * k for r, k in zip(R, W)]; check('velocities', len(R), 14, 0)
for n, k1, dk, x2, x0 in ((1, 23.8, .65, 11.3, 1366), (2, 25.0, .9, 2.0, 825.5)):
    cols = [[1.] * len(t)] + [[h(2 * pi * k * (v - T0) / 4.6386) for v in t] for k in range(1, n + 1) for h in (cos, sin)]; cols = [list(map(mul, col, W)) for col in cols]; c, cv, r = linear(cols + [list(map(mul, velocity(t, *q), W))], y); r0 = linear(cols, y)[2]
    check(f'velocity of the orbit, {n} pulsation term(s) (km/s)', c[-1], k1, .05); check('  error', sqrt(cv[-1][-1]), dk, .05); check('  chi2', dot(r, r), x2, .1); check('  chi2 without orbit', dot(r0, r0), x0, 1.5)
print('\nALL QUOTED NUMBERS REPRODUCED' if not bad else f'\n{bad} NUMBERS DIFFER'); raise SystemExit(bad > 0)
