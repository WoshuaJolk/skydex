"""check.py: works out the numbers of the entry again from the tables beside it.
Plain Python 3, no packages, no network. Takes about 15 seconds, most of it for the search in Gaia's light."""
import csv
import math
import os
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
TAU = 2 * math.pi
good = bad = 0


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def check(what, mine, entry, slack=0.0):
    global good, bad
    ok = mine == entry if not slack else abs(mine - entry) <= slack
    good, bad = good + ok, bad + (not ok)
    shown = round(mine, 4) if isinstance(mine, float) else mine
    print("%-6s %-84s %s%s" % ("ok" if ok else "WRONG", what, shown, "" if ok else "   entry: %s" % (entry,)))


# ---------------------------------------------------------------- small tools

def sun_toward(ra, dec):
    """how fast the Sun itself moves toward a place among the stars, km/s (Schoenrich and others 2010)"""
    ra, dec, a0, d0, l0 = (math.radians(x) for x in (ra, dec, 192.85948, 27.12825, 122.93192))
    b = math.asin(math.sin(dec) * math.sin(d0) + math.cos(dec) * math.cos(d0) * math.cos(ra - a0))
    l = l0 - math.atan2(math.cos(dec) * math.sin(ra - a0),
                        math.sin(dec) * math.cos(d0) - math.cos(dec) * math.sin(d0) * math.cos(ra - a0))
    return 11.1 * math.cos(b) * math.cos(l) + 12.24 * math.cos(b) * math.sin(l) + 7.25 * math.sin(b)


def least_partner(swing, days, star):
    """lightest partner (Suns) that can swing a star of this weight by this many km/s to each side: orbit seen edge-on"""
    f = 1.0361e-7 * swing ** 3 * days
    lo, hi = 1e-3, 1e3
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m ** 3 / (m + star) ** 2 < f else (lo, m)
    return lo


def day_at_sun(utc, exposure, ra, dec):
    """middle of the exposure, as seen from the Solar System's center of mass (good to a few seconds)"""
    t = datetime.strptime(utc, "%Y-%m-%dT%H:%M:%S")
    jd = (t - datetime(2000, 1, 1, 12)).total_seconds() / 86400 + 2451545.0 + exposure / 2 / 86400 + 69.184 / 86400
    n = jd - 2451545.0
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(280.460 + 0.9856474 * n + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    r, eps = 1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2 * g), math.radians(23.439)
    earth = (-r * math.cos(lam), -r * math.cos(eps) * math.sin(lam), -r * math.sin(eps) * math.sin(lam))
    jup, sat = math.radians(34.40 + 0.0830853 * n), math.radians(49.94 + 0.0334443 * n)   # the Sun's own small circle
    sun = (-0.00496 * math.cos(jup) - 0.00272 * math.cos(sat), -0.00496 * math.sin(jup) - 0.00272 * math.sin(sat), 0.0)
    a, d = math.radians(ra), math.radians(dec)
    star = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    return jd + sum((e + s) * x for e, s, x in zip(earth, sun, star)) * 499.005 / 86400


def solve(A, b):
    n = len(b)
    M = [row[:] + [x] for row, x in zip(A, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                q = M[k][i] / M[i][i]
                M[k] = [x - q * y for x, y in zip(M[k], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def fit(points, waves, day0):
    """fits a level and one wave for each frequency in `waves` (per day); returns numbers, their errors, misfit"""
    k = 1 + 2 * len(waves)
    N, v, yy = [[0.0] * k for _ in range(k)], [0.0] * k, 0.0
    for t, y, e in points:
        row = [1.0]
        for f in waves:
            row += [math.cos(TAU * f * (t - day0)), math.sin(TAU * f * (t - day0))]
        w = 1 / e / e
        yy += w * y * y
        for i in range(k):
            v[i] += w * row[i] * y
            for j in range(k):
                N[i][j] += w * row[i] * row[j]
    c = solve(N, v)
    misfit = yy - sum(a * b for a, b in zip(c, v))
    grow = math.sqrt(max(1, misfit / (len(points) - k)))
    err = [grow * math.sqrt(solve(N, [1.0 if i == j else 0.0 for i in range(k)])[j]) for j in range(k)]
    return c, err, misfit


def strongest(points, shortest=35, longest=150):
    """tries every cycle between these minutes; returns the cycle that takes out most of the scatter"""
    middle = sorted(p[2] for p in points)[len(points) // 2]
    pts = [(t, y, 1 / (e * e + (0.3 * middle) ** 2)) for t, y, e in points]
    W = sum(w for _, _, w in pts)
    mean = sum(w * y for _, y, w in pts) / W
    span = max(p[0] for p in pts) - min(p[0] for p in pts)
    lo, step = 1440 / longest, 1 / (4 * span)
    z = [complex(math.cos(TAU * lo * t), math.sin(TAU * lo * t)) for t, _, _ in pts]
    turn = [complex(math.cos(TAU * step * t), math.sin(TAU * step * t)) for t, _, _ in pts]
    a = [w * (y - mean) for _, y, w in pts]
    best = (0.0, 0.0)
    for i in range(int((1440 / shortest - lo) / step)):
        p = abs(sum([q * u for q, u in zip(a, z)]))
        if p > best[0]:
            best = (p, lo + i * step)
        z = [u * r for u, r in zip(z, turn)]
    return 1440 / best[1]


def chance_range(n):
    """95 in 100 range of the true number behind n counted"""
    def upto(k, m):
        return sum(math.exp(-m) * m ** i / math.factorial(i) for i in range(k + 1))

    def cut(f):
        lo, hi = 0.0, 60.0
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) else (lo, m)
        return lo
    return cut(lambda m: 1 - upto(n - 1, m) < 0.025), cut(lambda m: upto(n, m) > 0.025)


def share_range(k, n):
    """95 in 100 range of a share of which k of n were seen"""
    def upto(j, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(j + 1))

    def cut(f):
        lo, hi = 0.0, 1.0
        for _ in range(60):
            p = (lo + hi) / 2
            lo, hi = (p, hi) if f(p) else (lo, p)
        return lo
    return cut(lambda p: 1 - upto(k - 1, p) < 0.025), cut(lambda p: upto(k, p) > 0.025)


# ---------------------------------------------------------------- the exams
print("The three exams")
E = table("exams.csv")
for exam, n, steps in (("invented pair", 60, [55, 55, 55, 48]), ("races sideways", 1241, [1240, 4, 0, 0]), ("ordinary", 3000, [2999, 17, 1, 0])):
    q = [r for r in E if r["exam"] == exam]
    check(exam + ": how many", len(q), n)
    check(exam + ": pass speed, spin, cycle, one orbit",
          [sum(r[c] == "1" for r in q) for c in ("passes_speed", "passes_spin", "passes_cycle", "passes_one_orbit")], steps)

print("How many there are")
lo, hi = share_range(48, 60)
check("share of invented pairs found, percent", 100 * 48 / 60, 80, 0.1)
check("   from", 100 * lo, 68, 0.5)
check("   to", 100 * hi, 89, 0.5)
for n, page in ((7, (9, 3, 21)), (3, (4, 1, 13))):
    a, b = chance_range(n)
    check("%d found stand for" % n, n / 0.8, page[0], 0.5)
    check("   from", a / hi, page[1], 0.5)
    check("   to", b / lo, page[2], 0.5)
check("one red dwarf in ... (thousands)", 213312 / (7 / 0.8) / 1000, 24, 0.5)
check("all seven moving the same way: once in ... tries", 2 ** 7 // 2, 64)
check("false finds to expect among 15 stars, at most", 15 * 3 / 1241, 0.036, 0.001)

# ---------------------------------------------------------------- the seven
print("The seven stars")
S = {r["star"]: r for r in table("seven.csv")}
check("stars", len(S), 7)
num = lambda r, k: float(r[k])
candidate = []
for name, r in S.items():
    days = 2 * num(r, "cycle_min") / 1440
    M, R = num(r, "red_star_suns"), num(r, "red_star_radius_suns")
    v = num(r, "speed_measured_kms") + sun_toward(num(r, "ra_deg"), num(r, "dec_deg"))
    check(name + ": speed without the Sun's own motion", v, num(r, "speed_without_sun_kms"), 0.3)
    check(name + ": smear expected from size and orbit", TAU * R * 695700 / (days * 86400), num(r, "smear_expected_kms"), 3)
    check(name + ": partner at least, fastest moment", least_partner(v, days, M), num(r, "partner_least_suns"), 0.02)
    fastest = v / math.cos(math.pi * num(r, "place_in_cycle_gaia_and_ztf"))
    check(name + ": partner at least, with the moment", least_partner(fastest, days, M), num(r, "partner_least_with_moment_suns"), 0.02)
    slow = v - 1.645 * math.hypot(45, num(r, "speed_error_kms"))
    careful = least_partner(slow, days, 1.1 * M)
    check(name + ": partner at least, careful", careful, num(r, "partner_least_careful_suns"), 0.02)
    check(name + ": ZTF's cycle against Gaia's, parts in a million",
          1e6 * abs(num(r, "cycle_ztf_min") / num(r, "cycle_min") - 1), 0, 10)
    if careful > 1.1 * M:
        candidate.append(name)
check("'candidate for a hidden partner' by the words fixed beforehand", candidate, ["J1021+0753"])
check("the same in the table", [n for n, r in S.items() if r["word_fixed_beforehand"].startswith("candidate")], candidate)

check("of the seven, a score of 0.5 or more for 'pulled out of shape' in Gaia DR4", sum(num(r, "gaia_dr4_score_pulled_out_of_shape") >= 0.5 for r in S.values()), 5)

print("Could the partner be a second red dwarf?")
T = table("second-red-dwarf-test.csv")
check("smallest test value with a second red dwarf put in", min(int(r["test_value_with_it"]) for r in T), 131)
check("largest", max(int(r["test_value_with_it"]) for r in T), 721)
check("largest value of a real spectrum (25 counts as a find)", max(int(r["test_value_real_spectrum"]) for r in T), 6)

# ---------------------------------------------------------------- the light of the two
L = table("light-two-stars.csv")
for name, cycle, hours, moment, uneven, (weight, size) in (("J1150+5218", 146.498, 4.883, 0.10, 3.7, (0.44, 0.44)), ("J1734+1347", 101.363, 3.379, 0.23, 1.6, (0.28, 0.30))):
    print("The light of", name)
    r = S[name]
    P = [(float(q["day"]), float(q["light_percent"]), float(q["error_percent"]), q["camera"]) for q in L if q["star"] == name]
    gaia = [p[:3] for p in P if p[3] == "Gaia"]
    check("strongest cycle between 35 and 150 minutes in Gaia's light alone", strongest(gaia), cycle, 0.02)
    day0 = day_at_sun(r["desi_start_utc"], num(r, "exposure_s"), num(r, "ra_deg"), num(r, "dec_deg")) - 2457000
    cams = sorted({p[3] for p in P})
    split = {c: [p[:3] for p in P if p[3] == c] for c in cams}
    f0, best = 1440 / cycle, None
    for i in range(-60, 61):
        f = f0 * (1 + i * 1e-6)
        x = sum(fit(split[c], [f], day0)[2] for c in cams)
        if best is None or x < best[0]:
            best = (x, f)
    f = best[1]
    check("cycle in all light together, minutes", 1440 / f, cycle, 0.002)
    check("orbit, hours", 2 * 24 / f, hours, 0.001)
    c, e, _ = fit(gaia, [f / 2, f], day0)
    check("every other swing is higher: half height of the slow wave, percent", math.hypot(c[1], c[2]), uneven, 0.1)
    print("       (error %.1f)" % e[1])
    z = 0
    for cam in cams:
        c, e, _ = fit(split[cam], [f / 2, f], day0)
        z += complex(c[3], c[4]) / abs(complex(c[3], c[4])) * (abs(complex(c[3], c[4])) / e[3]) ** 2
    check("DESI looked this far from the brightest moment, in cycles", abs(math.atan2(z.imag, z.real)) / TAU, moment, 0.015)
    whole = [p[:3] for p in P if p[3] in ("Gaia", "ZTF r")]
    spread = []
    ref = math.atan2(z.imag, z.real)
    whole.sort()
    print("       half swing and place of the brightest moment, by years (Gaia and ZTF's red light):")
    edges = [-120, 700, 1400, 2100, 2800, 4100]
    for a, b in zip(edges, edges[1:]):
        q = [p for p in whole if a <= p[0] < b]
        c, e, _ = fit(q, [f], day0)
        h = math.hypot(c[1], c[2])
        turn = ((math.atan2(c[2], c[1]) - ref) / TAU + 0.5) % 1 - 0.5
        spread.append(abs(turn))
        print("       %.1f to %.1f   %4d points   %.1f +- %.1f percent   %+.2f +- %.2f cycles" % (
            2014.94 + a / 365.25, 2014.94 + b / 365.25, len(q), h, e[1], turn, e[2] / h / TAU))
    check("the brightest moment stays where it is, within 0.06 of a cycle", max(spread) <= 0.06, True)
    shortest = 8.86 * math.sqrt(size ** 3 / weight)   # hours; below this the star would spill over
    check("the star fits into an orbit of two swings, not of one", (shortest < hours, shortest < hours / 2), (True, False))

print("\n%d right, %d wrong" % (good, bad))
