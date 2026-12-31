"""check.py: counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages, no network."""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
HUMANITY = 2e13          # watts, humanity's use of energy
SUN = 3.828e26           # watts, light of the Sun
PARSEC = 3.0857e16       # meters
good = bad = 0


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def check(what, mine, page, slack=0.0):
    global good, bad
    ok = mine == page if isinstance(page, (str, list, dict)) or not slack and isinstance(page, int) else abs(mine - page) <= slack
    good, bad = good + ok, bad + (not ok)
    print("%-6s %-88s %s%s" % ("ok" if ok else "WRONG", what, round(mine, 4) if isinstance(mine, float) else mine, "" if ok else "   entry: %s" % page))


def middle(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def most(k, n):
    """largest share of systems that still gives k or fewer among n in 5 of 100 tries (exact binomial, one side)"""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        p = (lo + hi) / 2
        if sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)) > 0.05:
            lo = p
        else:
            hi = p
    return lo


def one_in(k, n):
    """'at most 1 in N'; 0.95 because each single limit misses the heat in 5 of 100 cases"""
    return 0.95 / most(k, n)


def verdict(r, size):
    """what a system says about heat of this size (in millions of times humanity's use)"""
    if not r["limit_million"]:
        return "no light"
    if float(r["expected_limit_million"]) >= size / 2:
        return "too coarse"
    if float(r["limit_million"]) >= size:
        return "not excluded"
    return "forecast too high" if r["foretold_too_high"] else "excluded"


def count(rows, size):
    o = {}
    for r in rows:
        v = verdict(r, size)
        o[v] = o.get(v, 0) + 1
    return o


S = table("systems.csv")
at = lambda t: [r for r in S if r["kelvin"] == str(t)]
T3 = at(300)

print("The size of it")
earth = 1361 * math.pi * 6.371e6 ** 2
check("sunlight that falls on Earth, 10^17 watts", earth / 1e17, 1.74, 0.01)
check("1,000 million times humanity's use, in sunlight on Earth (thousands)", 1e9 * HUMANITY / earth / 1e3, 115, 0.6)
check("the same as 1 part in N of the Sun's light", SUN / (1e9 * HUMANITY), 19000, 200)
check("years until we use that much, if use grows by 2 in 100 a year", math.log(1e9) / math.log(1.02), 1046, 1)

print("Systems")
check("systems", len(T3), 270)
check("rows (270 systems at 6 temperatures)", len(S), 1620)
check("systems whose measured distance is a little above 10 parsecs", sum(float(r["parsecs"]) > 10.005 for r in T3), 2)
c = count(T3, 1000)
check("1,000 million at 27 C: excluded", c["excluded"], 213)
check("   not excluded, more warm light than allowed", c["not excluded"], 5)
check("   forecast too high", c["forecast too high"], 17)
check("   lists too coarse or no light", c["too coarse"] + c["no light"], 35)
check("   can't be judged, all together", 270 - c["excluded"] - c["not excluded"], 52)
check("   excluded by the plan's own rule", c["excluded"] + c["forecast too high"], 230)
check("   excluded among those within 10.005 parsecs", count([r for r in T3 if float(r["parsecs"]) <= 10.005], 1000)["excluded"], 212)
check("systems taken out because the forecast was too high", sum(bool(r["foretold_too_high"]) for r in T3), 27)
why = {k: sum(r["foretold_too_high"].startswith(k) for r in T3) for k in ("close pair", "too bright", "less light")}
check("   close pairs, too bright for Gaia, less light than foretold", [why["close pair"], why["too bright"], why["less light"]], [11, 8, 8])
check("   (one of the pairs has a star too bright for Gaia as well)", sum("; too bright" in r["foretold_too_high"] for r in T3), 1)
check("the five", sorted(r["worst_star"] for r in T3 if verdict(r, 1000) == "not excluded"), ["GJ 338 A", "GJ 570 A", "GJ 66 A", "HD 157881", "SCR J1546-5534 A"])
c = count(T3, 100)
check("100 million: excluded, not excluded", [c["excluded"], c["not excluded"]], [81, 5])
c = count(T3, 10000)
check("10,000 million: excluded, not excluded", [c["excluded"], c.get("not excluded", 0)], [236, 0])
check("other temperatures (200, 250, 400, 500, 700 K), excluded", [count(at(t), 1000)["excluded"] for t in (200, 250, 400, 500, 700)], [221, 217, 202, 188, 148])
lim = [float(r["limit_million"]) for r in T3 if r["limit_million"]]
check("limit of the middle system, million", middle(lim), 95, 0.6)
check("   without the 27", middle([float(r["limit_million"]) for r in T3 if r["limit_million"] and not r["foretold_too_high"]]), 88, 0.6)
ex = [float(r["limit_million"]) for r in T3 if verdict(r, 1000) == "excluded"]
check("of the 213: limit below 500 million", sum(x < 500 for x in ex), 206)

print("Kinds of stars at 1,000 million")
for kind, n, e, k, N in (("A to K star", 55, 16, 3, 2.6), ("warmer red dwarf", 93, 80, 1, 16.6), ("cooler red dwarf", 109, 104, 1, 21.4), ("white dwarf only", 13, 13, 0, 4.6)):
    v = [r for r in T3 if r["kind"] == kind]
    c = count(v, 1000)
    check(kind + ": systems, excluded, not excluded", [len(v), c["excluded"], c.get("not excluded", 0)], [n, e, k])
    check("   at most 1 in", one_in(k, e + k), N, 0.06)
check("all: 5 of 218, at most 1 in", one_in(5, 218), 20, 0.1)

print("From the light to the watts, every star at 27 C (lights.csv)")
L = table("lights.csv")
f = lambda r, k: float(r[k])
worst = 0
by = {}
for r in L:
    if r["way"] == "star taken off":
        z = 4 * math.pi * (f(r, "parsecs") * PARSEC) ** 2 / (f(r, "jansky_per_1e-14_watts_m2") * 1e14) / HUMANITY / 1e6
        own, s, seen, e = f(r, "foretold_jy"), f(r, "foretold_error_share"), f(r, "seen_jy"), f(r, "seen_error_share")
        full = seen / f(r, "kept_at_worst")
        exp = 1.645 * own * math.sqrt(s ** 2 + f(r, "usual_error_share") ** 2 + 0.02 ** 2) * z
        limit = (max(full - own, 0) + 1.645 * math.sqrt((s * own) ** 2 + (e * full) ** 2 + (0.02 * own) ** 2)) * z
    elif r["way"] == "all light counts":
        exp = limit = 4 * math.pi * (f(r, "parsecs") * PARSEC) ** 2 / (f(r, "jansky_per_1e-14_watts_m2") * 1e14) * f(r, "seen_jy") / f(r, "kept_at_worst") / HUMANITY / 1e6
    elif r["way"] == "two colors":
        exp, limit = f(r, "expected_limit_million"), f(r, "limit_million")      # not worked out again here
    else:
        by.setdefault(r["system"], []).append(None)
        continue
    worst = max(worst, abs(limit / f(r, "limit_million") - 1), abs(exp / f(r, "expected_limit_million") - 1))
    by.setdefault(r["system"], []).append((exp, limit))
check("lights", len(L), 296)
check("worked out again from the light: largest difference to the table, in 100", 100 * worst, 0, 0.3)
bad_forecast = {r["system"] for r in T3 if r["foretold_too_high"]}
n = sum(None not in v and max(a for a, _ in v) < 500 and max(b for _, b in v) < 1000 and y not in bad_forecast for y, v in by.items())
check("systems excluded, counted from these limits", n, 213)

print("Three stars from the raw catalog values (WISE magnitude at 22 micrometers, zero magnitude 8.363 Jy)")
for star, mag, pc, page in (("Wolf 359", 5.301, 2.4086, 15), ("GJ 887", 3.013, 3.2880, 83), ("GJ 570 A", 2.784, 5.8864, 1125)):
    r = next(r for r in L if r["stars"] == star)
    seen = 8.363 * 10 ** (-0.4 * mag)
    print("       %s: foretold %.4f Jy, seen %.4f Jy, left %.4f Jy" % (star, f(r, "foretold_jy"), seen, seen - f(r, "foretold_jy")))
    check("   seen light and distance as in the table, difference in 100", 100 * max(abs(seen / f(r, "seen_jy") - 1), abs(pc / f(r, "parsecs") - 1)), 0, 0.1)
    check("   limit, million", round(f(r, "limit_million")), page)
h, c0, k, sb = 6.62607e-34, 2.99792458e8, 1.380649e-23, 5.670374e-8
for band, micron in (("W3", 11.56), ("W4", 22.09)):
    nu = c0 / micron / 1e-6
    one = math.pi * 2 * h * nu ** 3 / c0 ** 2 / math.expm1(h * nu / k / 300) / (sb * 300 ** 4) * 1e26 * 1e-14
    have = next(f(r, "jansky_per_1e-14_watts_m2") for r in L if r["band"] == band)
    check("black body of 300 K at one color against the whole band %s, ratio" % band, one / have, 1, 0.17)

print("Counted again with a second program")
R = {r["system"]: r for r in table("recount.csv")}
again = sum(bool(R[r["system"]]["limit_million"]) and float(R[r["system"]]["expected_limit_million"]) < 500 and float(R[r["system"]]["limit_million"]) < 1000 for r in T3 if verdict(r, 1000) == "excluded")
check("of the 213 excluded again", again, 213)
q = [float(R[r["system"]]["limit_million"]) / float(r["limit_million"]) for r in T3 if r["limit_million"] and R[r["system"]]["limit_million"]]
check("second limit over first, middle", middle(q), 0.99, 0.01)

print("Made-up heat on 2,004 systems farther away")
P = table("planted.csv")
share = [(100 * float(r["limit_above_planted"]) / float(r["stars_tested"]), int(r["stars_tested"])) for r in P]
check("cases", len(P), 18)
check("lowest share, in 100", min(share)[0], 92.9, 0.05)
check("   stars in that case", min(share)[1], 14)
check("lowest of the other 17, in 100", min(s for s, m in share if m > 14), 97.1, 0.05)
check("highest, in 100", max(share)[0], 98.8, 0.05)

print("Warm lights")
W = table("warm-lights.csv")
check("lights 5 errors or more above the forecast", len(W), 13)
a = [float(r["akari_18_times_foretold"]) for r in W if r["akari_18_times_foretold"]]
need = [float(r["akari_18_needed_for_300_K"]) for r in W if r["akari_18_needed_for_300_K"]]
check("seen by AKARI too: number, lowest, highest", [len(a), min(a), max(a)], [8, 0.9, 1.08])
check("   needed for heat of 27 C: lowest, highest", [min(need), max(need)], [1.29, 2.55])
for star, page in (("GJ 570 A", 1.24), ("GJ 570 B; GJ 570 C", 1.18)):
    r = next(r for r in L if r["stars"] == star)
    check(star + ": WISE over forecast", f(r, "seen_jy") / f(r, "foretold_jy"), page, 0.005)

print("Earlier limits for the same stars: Huang and others 2025, turned into watts at 27 C (huang-2025.csv)")
U = {}
for r in table("huang-2025.csv"):
    U.setdefault(r["system"], []).append(r)
w3 = next(f(r, "jansky_per_1e-14_watts_m2") for r in L if r["band"] == "W3")


def theirs(r, errors=3, extra=False):
    """their limit in millions of times humanity's use, or None if the star isn't in their table"""
    if not r["star_light_mjy"]:
        return None
    share = f(r, "limit_share_3_errors") * errors / 3 + (max(f(r, "measured_extra_share"), 0) if extra else 0)
    return share * f(r, "star_light_mjy") / 1e3 / w3 * 1e-14 * 4 * math.pi * (f(r, "parsecs") * PARSEC) ** 2 / HUMANITY / 1e6


def below(errors, extra=False):
    o = []
    for y, v in U.items():
        t = [theirs(r, errors, extra) for r in v]
        if None not in t and max(t) < 1000:
            o.append(y)
    return o


ours = {r["system"]: verdict(r, 1000) for r in T3}
check("stars of our 270 systems, stars with a row in their table", [sum(len(v) for v in U.values()), sum(theirs(r) is not None for v in U.values() for r in v)], [374, 291])
check("systems below 1,000 million by their limits (3 errors)", len(below(3)), 151)
check("   of these among our 213", sum(ours[y] == "excluded" for y in below(3)), 150)
check("systems below 1,000 million at our certainty (1.645 errors)", len(below(1.645)), 170)
check("   of these among our 213", sum(ours[y] == "excluded" for y in below(1.645)), 166)
check("with the measured extra light added: 3 and 1.645 errors", [len(below(3, True)), len(below(1.645, True))], [149, 167])
both = [(theirs(U[r["system"]][0]), float(r["limit_million"])) for r in T3 if len(U[r["system"]]) == 1 and r["limit_million"] and theirs(U[r["system"]][0]) is not None]
check("single stars in both", len(both), 185)
check("   middle limit: theirs at 3 errors, million", middle([x for x, _ in both]), 250, 5)
check("   theirs at our certainty", middle([x * 1.645 / 3 for x, _ in both]), 140, 2)
check("   ours", middle([x for _, x in both]), 77, 1)

print("Avenhaus and others 2012: extra light of 7.0 in 100 at 22 against 12 micrometers (3 errors), star as a black body of 3,300 K")
part = []
for band, micron in (("W3", 11.56), ("W4", 22.09)):
    nu = c0 / micron / 1e-6
    star = math.pi * 2 * h * nu ** 3 / c0 ** 2 / math.expm1(h * nu / k / 3300) / (sb * 3300 ** 4) * 1e26 * 1e-14
    part.append(next(f(r, "jansky_per_1e-14_watts_m2") for r in L if r["band"] == band) / star)
check("heat of 27 C, 1 part in N of the star's light", (part[1] - part[0]) / 0.07, 4400, 150)

print("Linked telescopes and Webb")
N = table("linked-telescopes.csv")
check("stars", len(N), 9)
check("lowest and highest limit, million", [min(int(r["limit_million"]) for r in N), max(int(r["limit_million"]) for r in N)], [62, 675])
check("brightness alone does better for", [r["star"] for r in N if int(r["limit_by_brightness_million"]) < int(r["limit_million"])], ["Lalande 21185", "Gliese 105 A"])
check("Alpha Centauri A: 8.3 in 10 million of 1.5059 Suns, million times our use", 8.3e-7 * 1.5059 * SUN / HUMANITY / 1e6, 24, 0.5)

print("As a share of the star's light")
D = table("red-dwarf-shares.csv")
check("single red dwarfs with a measured total light", len(D), 57)
part = [float(r["light_in_suns"]) * SUN / (float(r["limit_million"]) * 1e6 * HUMANITY) for r in D]
check("limit is 1 part in N of the light: middle", middle(part), 2472, 5)
check("   weakest", min(part), 346, 2)

print("\n%d of %d numbers agree with the entry" % (good, good + bad))
raise SystemExit(bad > 0)
