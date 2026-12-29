"""How heavy is the gas cloud of an ordinary nova? Fits one bell curve to all novae together again, seen or not. Plain Python 3, no packages, no network, about ten seconds.
python3 recount.py

Each nova gets a mass from a bell curve in powers of ten (middle, width), a top speed from a spread around 700 km/s, and its own distance or, without one, the distances of the others. The cloud: a round shell of hot hydrogen that grows evenly, gas between 0.55 and 1 times the top speed, density falling as 1/r^2, 15,000 degrees. Compared are the measured values with their errors, also where nothing was seen."""
import bisect, csv, datetime, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
SUN, ATOM, BOLTZ, PLANCK, LIGHT, PARSEC, YEAR = 1.989e33, 1.6735e-24, 1.380649e-16, 6.62607e-27, 2.99792458e10, 3.0857e18, 3.15576e7
EARTHS = 333000.      # Earths in one Sun

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def glow(mass, years, ghz, top, kelvin, n=70):
    """millijansky of a cloud at one kiloparsec: mass in Suns, top speed in km/s"""
    nu = ghz * 1e9; r1, r2 = .55 * top * 1e5 * years * YEAR, top * 1e5 * years * YEAR
    per_r2 = mass * SUN / (4 * math.pi * (r2 - r1)) / ATOM
    gaunt = math.sqrt(3) / math.pi * (17.7 + math.log(kelvin ** 1.5 / nu))
    a = 3.7e8 * kelvin ** -.5 * nu ** -3 * (1 - math.exp(-PLANCK * nu / BOLTZ / kelvin)) * gaunt * per_r2 ** 2
    total = 0.
    for i in range(n):
        b = (i + .5) / n * r2; path = 0.
        for r, sign in ((r2, 1), (r1, -1)):
            if r > b: z = math.sqrt(r * r - b * b); path += sign * .5 * (z / (b * b * r * r) + math.atan(z / b) / b ** 3)
        total += (1 - math.exp(-2 * a * path)) * b
    return 2 * BOLTZ * kelvin * nu * nu / LIGHT ** 2 * 2 * math.pi * total * (r2 / n) / (1e3 * PARSEC) ** 2 / 1e-26

below = lambda z: .5 * math.erfc(-z / math.sqrt(2)); bell = lambda z: math.exp(-.5 * z * z) / math.sqrt(2 * math.pi)
LOGM = [-8 + .1 * i for i in range(61)]; TOPS = [350., 500., 700., 1000., 1400., 2000.]; AGES = [.02 * (8.1 / .02) ** (i / 69) for i in range(70)]
MIDDLES = [-6 + .05 * i for i in range(71)]; PLAN = [.2, .3, .4, .5, .6]; WIDE = PLAN + [.7, .85, 1.]

def grid(kelvin):
    lo = min(r["age"] for r in rows); first = max(bisect.bisect(AGES, lo) - 1, 0)      # younger ages aren't needed
    return [[[glow(10 ** m, t, 3., v, kelvin) if i >= first else 0. for i, t in enumerate(AGES)] for v in TOPS] for m in LOGM]

def speeds(middle):
    p = [math.exp(-.5 * (math.log(v / middle) / .45) ** 2) for v in TOPS]; return [x / sum(p) for x in p]

rows = read("values.csv"); novae = {}; day = datetime.date.fromisoformat
for r in rows:
    r["age"] = (day(r["date"]) - day(r["eruption_day"])).days / 365.25; assert abs(r["age"] - float(r["years_since_eruption"])) < .001, r      # from the two days
    x = novae.setdefault(r["nova"], dict(name=r["nova"], known=r["in_table_of_chomiuk_2021"] == "yes", d=[float(r[k]) for k in ("distance_kpc", "distance_low_kpc", "distance_high_kpc")] if r["distance_kpc"] else None, L=[]))
    x["L"].append((r["age"], float(r["mjy"]), float(r["error_mjy"])))
novae = list(novae.values()); kd = sorted(x["d"][0] for x in novae if x["d"])
def quantile(q, p): i = p * (len(q) - 1); k = int(i); return q[k] + (i - k) * (q[min(k + 1, len(q) - 1)] - q[k])
OTHERS = [quantile(kd, (i + .5) / 12) for i in range(12)]

# what an empty place gives (highest value within 2 arcseconds, in errors): real pictures from before the eruption
empty = [float(r["mjy"]) / float(r["error_mjy"]) for r in read("before-the-eruption.csv")]; EZ = [-4 + .025 * i for i in range(641)]
EP = [sum(bell((z - e) / .35) for e in empty) for z in EZ]; s = sum(EP) * .025; EP = [x / s for x in EP]; EC = []; c = 0.
for x in EP: c += x * .025; EC.append(c)
def table(T, z): i = min(max((z + 4) / .025, 0), 640); k = min(int(i), 639); return T[k] + (i - k) * (T[k + 1] - T[k])

def chances(x, Q, PV, far=1.):
    """chance of the measured values of one nova for every mass; speeds and distances summed out"""
    if x["d"]:
        m, l, h = x["d"]; Z = (-1.4, -.7, 0, .7, 1.4); D = [m * math.exp(z * math.log(m / l) if z < 0 else z * math.log(h / m)) for z in Z]; P = [math.exp(-z * z / 2) for z in Z]; P = [p / sum(P) for p in P]
    else: D = [d * far for d in OTHERS]; P = [1 / 12] * 12
    out = [0.] * len(LOGM); W = []
    for t, f, e in x["L"]:
        j = min(max(math.log(t / AGES[0]) / math.log(AGES[1] / AGES[0]), 0), len(AGES) - 1); k = min(int(j), len(AGES) - 2); z = f / e; W.append((z, e, k, j - k, table(EP, z), table(EC, z) if z < 12 else 1.))
    for i in range(len(LOGM)):
        for v, pv in enumerate(PV):
            now = [(z, e, Q[i][v][k] * (1 - w) + Q[i][v][k + 1] * w, a, b) for z, e, k, w, a, b in W]
            for d, p in zip(D, P):
                c = 1.
                for z, e, g, a, b in now:
                    q = g / d ** 2 / e; s = math.sqrt(1 + (.25 * q) ** 2); y = (z - q) / s; c *= a * below(y) + b * bell(y) / s + 1e-6
                out[i] += p * pv * c
    return out

def curve(m, w): b = [math.exp(-.5 * ((x - m) / w) ** 2) for x in LOGM]; t = sum(b); return [x / t for x in b]
CURVES = {(m, w): curve(m, w) for m in MIDDLES for w in WIDE}
def fit(C, widths):
    """how well every middle and width describes all novae together"""
    P = {(m, w): sum(math.log(sum(a * b for a, b in zip(c, CURVES[m, w])) + 1e-300) for c in C) for m in MIDDLES for w in widths}; top = max(P.values())
    P = {k: math.exp(p - top) for k, p in P.items()}; t = sum(P.values()); return {k: p / t for k, p in P.items()}

def cut(f, p, a, b):
    """where a rising function reaches p"""
    for _ in range(50): m = (a + b) / 2; a, b = (a, m) if f(m) > p else (m, b)
    return (a + b) / 2
W17 = sorted(math.log10(float(r["mass_solar"])) for r in read("weights-17.csv")); n = len(W17)
atleast = lambda k: sum(math.comb(n, i) * (k / n) ** i * (1 - k / n) ** (n - i) for i in range(n // 2 + 1, n + 1)); BOOT = [atleast(k + 1) - atleast(k) for k in range(n)]      # middle of 17 drawn again from the 17
STEPS = [-3 + .1 * i for i in range(61)]; PS = [bell(z) for z in STEPS]; PS = [p / sum(PS) for p in PS]

def tell(name, C, widths, seen):
    P = fit(C, widths); pm = {m: sum(P[m, w] for w in widths) for m in MIDDLES}; c = 0.; best = None
    for m in MIDDLES:
        c += pm[m]
        if best is None and c >= .5: best = m
    use = [(m, p) for m, p in pm.items() if p > 1e-9]; scale = lambda y: sum(p * below((y - m) / .2) for m, p in use)      # the scale is good to 0.2 in powers of ten (one sigma)
    lo, hi = cut(scale, .05, -9, 0), cut(scale, .95, -9, 0)
    ratio = lambda y: sum(b * (1 - scale(x - y)) for x, b in zip(W17, BOOT)); r = [cut(ratio, p, -4, 4) for p in (.05, .5, .95)]
    q = sorted((1 - below((math.log10(3e-4) - .2 * z - m) / w), p * ps) for (m, w), p in P.items() if p > 1e-7 for z, ps in zip(STEPS, PS)); c = 0.; share = []
    for x, p in q:
        c += p
        while len(share) < 3 and c >= (.05, .5, .95)[len(share)] * .9999: share.append(100 * x)
    print(f"  {name:47s} {len(C):3d} novae, {seen} with a source | middle {10 ** best * EARTHS:4.1f} Earths ({10 ** lo * EARTHS:.1f} to {10 ** hi * EARTHS:.0f}) | above 100 Earths: {share[1]:.1f} in 100 ({share[0]:.1f} to {share[2]:.0f}) | the 17 are {10 ** r[1]:.1f} times heavier ({10 ** r[0]:.2f} to {10 ** r[2]:.0f}): {'heavier' if r[0] > 0 else 'no difference shown'}", flush=True)
    return P

hits = lambda X: sum(any(f >= 5 * e for _, f, e in x["L"]) for x in X); main = [x for x in novae if not x["known"]]
print(f"{len(main)} ordinary novae outside the table of Chomiuk and others, {sum(len(x['L']) for x in main)} values, {hits(main)} novae with a source")
print(f"the 17 novae weighed one by one: middle {10 ** W17[n // 2] * EARTHS:.0f} Earths, from {10 ** W17[0] * EARTHS:.0f} to {10 ** W17[-1] * EARTHS:.0f}")
Q = grid(1.5e4); PV = speeds(700.); ALL = {x["name"]: chances(x, Q, PV) for x in novae}; of = lambda X: [ALL[x["name"]] for x in X]
tell("MAIN: spread by at most a factor 4", of(main), PLAN, hits(main)); P = tell("spread by up to a factor 10", of(main), WIDE, hits(main))
late = [dict(x, L=[v for v in x["L"] if v[0] >= 1.5]) for x in main]; late = [x for x in late if x["L"]]; tell("only from 1.5 years on", [chances(x, Q, PV) for x in late], PLAN, hits(late))
for name, X in (("without V612 Scuti", [x for x in main if x["name"] != "V612 Sct"]), ("only novae with a distance of their own", [x for x in main if x["d"]]), ("the ordinary novae inside the table", [x for x in novae if x["known"]]), ("all ordinary novae", novae)): tell(name, of(X), PLAN, hits(X))
for v in (1000., 500.): tell(f"gas around {v:.0f} km/s", [chances(x, Q, speeds(v)) for x in main], PLAN, hits(main))
tell("novae without a distance 1.5 times farther", [chances(x, Q, PV, 1.5) for x in main], PLAN, hits(main))
for T in (1e4, 2e4): H = grid(T); tell(f"gas of {T:.0f} degrees", [chances(x, H, PV) for x in main], PLAN, hits(main))
pw = {w: sum(P[m, w] for m in MIDDLES) for w in WIDE}; print("how well each spread fits, against a factor 4: " + ", ".join(f"factor {10 ** w:.1f}: {pw[w] / pw[.6]:.2g}" for w in WIDE))
print("The study drew 6,000 random numbers for the last column instead. Where the lower end is 1.00 to 1.03, chance decided its word: 'no difference shown' in both cases.")
print("a cloud of five Earths, 700 km/s, two years old: " + ", ".join(f"{glow(5 / EARTHS, 2., 3., 700., 1.5e4) / (d / 3.2616) ** 2:.2f} mJy at {d:.0f},000 light-years" for d in (10., 20.)))
