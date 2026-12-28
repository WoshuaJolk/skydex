"""How close did HD 168769 come to the Sun, once its companion is counted? And what became of the other listed passes?
Plain Python 3, no other packages, about 3 seconds:   python3 check_pass.py
Reads the three tables beside it. README.md says what isn't calculated again here."""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding='utf-8')))
K = 4.740470463        # km/s of 1 milliarcsecond a year at 1,000 parsecs
PC = 1.0227121650537   # parsecs in a million years at 1 km/s
MASS_STAR, MASS_COMPANION = 0.89, 0.54      # Suns, from brightness and distance


def straight(plx, pmra, pmdec, speed):
    "closest distance (parsecs) and time (million years, minus = past) on a straight line"
    far, side = 1000 / plx, K * math.hypot(pmra, pmdec) / plx
    total = math.hypot(side, speed)
    return far * side / total, -far * speed / total ** 2 / PC


# The Milky Way: bulge, disk and halo after Bovy 2015, scaled to 233 km/s at the Sun's distance of 8,200 parsecs.
R0, Z0, V0 = 8200., 20.8, 233.
SUN_SPEED = (11.1, V0 + 12.24, 7.25)
TURN = ((-0.0548755604162154, -0.8734370902348850, -0.4838350155487132),
        (0.4941094278755837, -0.4448296299600112, 0.7469822444972189),
        (-0.8676661490190047, -0.1980763734312015, 0.4559837761750669))
A, B, H = 3000., 280., 16000.
halo = lambda r: math.log(1 + r / H) - r / (H + r)
DISK = .60 * V0 ** 2 / (R0 ** 2 / (R0 ** 2 + (A + B) ** 2) ** 1.5)
HALO, BULGE = .35 * V0 ** 2 * R0 / halo(R0), .05 * V0 ** 2 * R0      # near the Sun the bulge pulls like one point


def pull(x, y, z):
    r = math.sqrt(x * x + y * y + z * z)
    s = math.sqrt(z * z + B * B)
    d = (x * x + y * y + (A + s) ** 2) ** 1.5
    c, k = (HALO * halo(r) + BULGE) / r ** 3, DISK / d
    return -x * (k + c) * PC, -y * (k + c) * PC, -z * (k * (A + s) / s + c) * PC


def milky_way(ra, dec, plx, pmra, pmdec, speed, step=.01):
    "the same with the pull of the Milky Way on the star and on the Sun, in steps of 10,000 years"
    a, d, far = math.radians(ra), math.radians(dec), 1000 / plx
    e = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    p = (-math.sin(a), math.cos(a), 0.)
    q = (-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d))
    v = [e[i] * speed + K / plx * (p[i] * pmra + q[i] * pmdec) for i in range(3)]
    turn = lambda w: [sum(TURN[i][j] * w[j] for j in range(3)) for i in range(3)]
    sun, here, own = [-R0, 0., Z0], turn(e), turn(v)
    X = [sun, [sun[i] + far * here[i] for i in range(3)]]
    V = [list(SUN_SPEED), [SUN_SPEED[i] + own[i] for i in range(3)]]
    t0 = straight(plx, pmra, pmdec, speed)[1]
    h, t, best, when = math.copysign(step, t0), 0., 1e9, 0.
    F = [pull(*x) for x in X]
    while abs(t) < abs(t0) * 1.25 + .2:
        r = [X[1][i] - X[0][i] for i in range(3)]
        w = [(V[1][i] - V[0][i]) * PC for i in range(3)]
        s = -sum(r[i] * w[i] for i in range(3)) / sum(k * k for k in w)
        s = max(-step / 2, min(step / 2, s))
        near = math.sqrt(sum((r[i] + w[i] * s) ** 2 for i in range(3)))
        if near < best:
            best, when = near, t + s
        for k in (0, 1):
            V[k] = [V[k][i] + F[k][i] * h / 2 for i in range(3)]
            X[k] = [X[k][i] + V[k][i] * PC * h for i in range(3)]
            F[k] = pull(*X[k])
            V[k] = [V[k][i] + F[k][i] * h / 2 for i in range(3)]
        t += h
    return best, when


def pair(star, companion, mass=MASS_STAR):
    "motion of the pair as a whole, each star counted by its mass"
    f = MASS_COMPANION / (mass + MASS_COMPANION)
    return tuple((1 - f) * a + f * b for a, b in zip(star, companion))


num = lambda row, *names: tuple(float(row[n]) for n in names)
M = {r['hip']: r for r in read('motions.csv')}
C = {r['release']: r for r in read('companion.csv')}
L = read('listed_passes.csv')
S = M['90112']
where, plx, speed = num(S, 'ra', 'dec'), float(S['parallax']), float(S['speed'])
short, long_ = num(S, 'pmra_gaia', 'pmdec_gaia'), num(S, 'pmra_26', 'pmdec_26')
old, new = num(C['DR3'], 'pmra', 'pmdec'), num(C['DR4'], 'pmra', 'pmdec')
a, b = C['DR3'], C['DR4']
years = float(b['year']) - float(a['year'])
places = ((float(b['ra']) - float(a['ra'])) * math.cos(math.radians(where[1])) * 3.6e6 / years,
          (float(b['dec']) - float(a['dec'])) * 3.6e6 / years)

print('HD 168769, %.0f light-years away' % (3261.56 / plx))
print('  companion from its two places: %.1f, %.1f mas a year; as Gaia DR4 lists it: %.1f, %.1f; DR3: %.1f, %.1f' % (*places, *new, *old))
print('  %-58s %8s  %8s  %s' % ('motion used', 'mas/year', 'straight', 'with the Milky Way'))
for name, m in (('bright star alone, Gaia\'s few years', short), ('bright star alone, 26 years', long_),
                ('pair, companion as in DR4', pair(long_, new)), ('pair, companion as in DR3', pair(long_, old)),
                ('pair, companion from its two places', pair(long_, places)),
                ('pair, companion as in DR4, bright star of 0.6 Suns', pair(long_, new, .6)),
                ('pair, companion as in DR4, bright star of 2 Suns', pair(long_, new, 2.)),
                ('pair, companion as in DR3, bright star of 0.6 Suns', pair(long_, old, .6)),
                ('pair, companion as in DR3, bright star of 2 Suns', pair(long_, old, 2.))):
    d, t = milky_way(*where, plx, *m, speed)
    print('  %-58s %8.2f  %5.1f pc  %.1f pc, %.1f million years ago' % (name, math.hypot(*m), straight(plx, *m, speed)[0], d, -t))

R = random.Random(20261228)
for name, m in (('DR4', new), ('DR3', old)):
    D = []
    for _ in range(100000):
        w = pair([k + R.gauss(0, 3) for k in long_], [k + R.gauss(0, 3) for k in m], R.uniform(.7, 1.4))
        D.append(straight(plx, *w, speed)[0])
    print('  both motions wrong by about 3 mas a year, companion as in %s: within 1 pc in %.1f of 100 cases' % (name, 100 * sum(d < 1 for d in D) / len(D)))

# If the companion's motion weren't known at all: any orbit that keeps the pair together and shows the distance seen
apart = math.hypot((float(b['ra']) - where[0]) * math.cos(math.radians(where[1])), float(b['dec']) - where[1]) * 3.6e6 / plx
D = []
while len(D) < 40000:
    e = math.sqrt(R.random())
    m = E = R.uniform(0, 2 * math.pi)
    for _ in range(40):
        E -= (E - e * math.sin(E) - m) / (1 - e * math.cos(E))
    x = (math.cos(E) - e, math.sqrt(1 - e * e) * math.sin(E))
    v = (-math.sin(E) / (1 - e * math.cos(E)), math.sqrt(1 - e * e) * math.cos(E) / (1 - e * math.cos(E)))
    P = [R.gauss(0, 1) for _ in range(3)]       # two random directions at right angles
    n = math.sqrt(sum(k * k for k in P)); P = [k / n for k in P]
    Q = [R.gauss(0, 1) for _ in range(3)]
    n = sum(i * k for i, k in zip(P, Q)); Q = [i - n * k for i, k in zip(Q, P)]
    n = math.sqrt(sum(k * k for k in Q)); Q = [k / n for k in Q]
    seen = math.hypot(*(x[0] * P[i] + x[1] * Q[i] for i in (0, 1)))
    size = apart / seen
    if size > 20000:
        continue
    star = R.uniform(.7, 1.4)
    pace = 2 * math.pi * 4.74047 * math.sqrt((star + MASS_COMPANION) / size)     # km/s
    u = [pace * (v[0] * P[i] + v[1] * Q[i]) for i in range(3)]
    f = MASS_COMPANION / (star + MASS_COMPANION)
    m = tuple(long_[i] + f * u[i] * plx / K for i in (0, 1))
    D.append(straight(plx, *m, speed + f * u[2])[0])
D.sort()
since = 10.9                     # years from 2016.0 to the end of 2026
for name, m in (('DR4', new), ('DR3', old)):
    for which, own in (('26-year', long_), ('few-year', short)):
        u = [k - w for k, w in zip(m, own)]
        print('  companion as in %s against the bright star by its %s motion: %.1f to the east, %.1f to the north (mas a year), %.2f arcseconds since 2016'
              % (name, which, *u, math.hypot(*u) * since / 1000))
f = MASS_COMPANION / (MASS_STAR + MASS_COMPANION)
need = [-(1 - f) / f * k - k for k in long_]                                        # a pair that doesn't move across the sky at all
play = speed / math.sqrt((1000 / plx) ** 2 - 1) * plx / K / f                       # how far from that it may be for a pass within 1 pc
print('  for a pass within 1 pc it would have to be %.1f to the east, %.1f to the north, each way by up to %.1f' % (*need, play))
print('  companion\'s motion unknown, any bound orbit (%.0f Earth-Sun distances apart on the sky): middle %.2f pc, within 1 pc in %.0f of 100 cases'
      % (apart, D[len(D) // 2], 100 * sum(d < 1 for d in D) / len(D)))

print('\nThe other listed passes: 26-year motion of the star alone, with the Milky Way (HIP 75159 on a straight line)')
for r in L:
    if r['hip'] not in M or r['hip'] in ('90112', '3829'):
        continue
    q = M[r['hip']]
    m, g = num(q, 'pmra_26', 'pmdec_26'), num(q, 'pmra_gaia', 'pmdec_gaia')
    go = (lambda *k: straight(*k[2:])) if r['hip'] == '75159' else milky_way
    d, t = go(*num(q, 'ra', 'dec', 'parallax'), *m, float(q['speed']))
    d2 = go(*num(q, 'ra', 'dec', 'parallax'), *g, float(q['speed']))[0]
    print('  HIP %-6s %-18s listed %.2f, 26 years %6.2f, Gaia\'s few years %6.2f pc, %+6.2f million years; our word: %s' % (r['hip'], r['name'], float(r['closest_listed']), d, d2, t, r['word']))
q = M['3829']
for v, why in ((263., 'the false speed of 1926'), (-12., 'the speed from Lindegren and Dravins 2021')):
    print("  van Maanen's star with %+.0f km/s (%s): %.2f pc" % (v, why, straight(*num(q, 'parallax', 'pmra_26', 'pmdec_26'), v)[0]))
q = M['23714']
for v in (46.6, 40.2):
    print('  HD 32816 with %.1f km/s: %.2f pc with the Milky Way, %.1f on a straight line' % (v, milky_way(*num(q, 'ra', 'dec', 'parallax', 'pmra_26', 'pmdec_26'), v)[0], straight(*num(q, 'parallax', 'pmra_26', 'pmdec_26'), v)[0]))

print('\nWords:', ', '.join('%d %s' % (sum(r['word'] == w for r in L), w) for w in ('holds', "can't tell", 'falls', 'not counted', 'not judged')))
