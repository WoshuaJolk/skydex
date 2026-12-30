"""Counts the numbers of this follow-up again from the tables beside it and from the entry's own photon times. Plain Python, no network, a second or two.

python3 check.py   compares every number with the text; ends with an error if one differs
"""
import cmath, csv, math, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "..", "..", "..", "code", "xray-pulsar-ngc-3109-june-2025-hendrik")
wrong = 0


def say(what, value, text):
    """text: the number as the page or the README gives it, as a string; compared with as many digits as it has"""
    global wrong
    digits = len(text.split(".")[1]) if "." in text else 0
    got = f"{value:.{digits}f}"
    good = float(got) == float(text)
    wrong += not good
    print(f"  {what}: {got}", "as in the text" if good else f"TEXT SAYS {text}")


def yes(what, good):
    global wrong
    wrong += not good
    print(f"  {what}:", "yes, as in the text" if good else "NO, BUT THE TEXT SAYS SO")


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def words(name):
    with open(os.path.join(HERE, name)) as f:
        return f.read()


def most(n):
    """95 in 100: the largest true number of photons that still gives n or fewer in 5 of 100 cases"""
    lo, hi = 0.0, 100.0
    for _ in range(60):
        m = (lo + hi) / 2
        if math.exp(-m) * sum(m**k / math.factorial(k) for k in range(n + 1)) > 0.05:
            lo = m
        else:
            hi = m
    return lo


def curve(x, y, e, degree):
    """best curve of this degree through points with errors: its numbers, constant first, and chi square"""
    n = degree + 1
    A = [[sum(a ** (i + j) / s**2 for a, s in zip(x, e)) for j in range(n)] + [sum(b * a**i / s**2 for a, b, s in zip(x, y, e))] for i in range(n)]
    for i in range(n):
        A[i] = [v / A[i][i] for v in A[i]]
        for j in range(n):
            if j != i:
                A[j] = [v - A[j][i] * w for v, w in zip(A[j], A[i])]
    p = [r[n] for r in A]
    return p, sum(((b - sum(c * a**i for i, c in enumerate(p))) / s) ** 2 for a, b, s in zip(x, y, e))


print("Dark before")
S = table("swift.csv")
R = table("rosat.csv")
E = table("erosita.csv")
F = table("swift-first-count.csv")
log = words("before.txt")
for name, rows, n, want, least in (("ROSAT, May and June 1992", [r for r in R if r["recording"] == "600174"], "3", "169", "5"), ("ROSAT, November 1992", [r for r in R if r["recording"] == "600385"], "2", "122", "5"),
                                   ("Swift", S, "2", "420", "1.5")):
    seen, hope = sum(int(r["photons"]) for r in rows), sum(float(r["expected_at_june_2025_light"]) for r in rows)
    say(f"{name}, photons", seen, n)
    say(f"{name}, expected", hope, want)
    say(f"{name}, at most (in 100 of June 2025's light)", 100 * most(seen) / hope, least)
say("ROSAT, all photons", sum(int(r["photons"]) for r in R), "5")
say("ROSAT, all expected", sum(float(r["expected_at_june_2025_light"]) for r in R), "291")
yes("days of ROSAT", [r["day"] for r in R] == ["1992-05-26", "1992-05-27", "1992-05-28", "1992-06-10", "1992-11-18"])
yes("every day of ROSAT below 27 in 100", all(float(r["at_most_of_june_2025"]) < 0.27 for r in R))
say("Swift, visits", len({r["date"] for r in S}), "25")
yes("from July 2014 to October 2022", S[0]["date"][:7] == "2014-07" and S[-1]["date"][:7] == "2022-10")
both = [r["date"] for r in F if r["verdict_by_the_plan"] == "dark"]
second = [r["date"] for r in S if most(int(r["photons"])) / float(r["expected_at_june_2025_light"]) < 1 / 3]
say("dates below a third, first count", len(both), "15")
say("dates below a third, second count", len(second), "17")
yes("the 15 are among the 17", set(both) <= set(second))
say("expected in the first count", sum(float(r["expected_at_june_2025_light"]) for r in F), "282")
say("sky near the place, ROSAT (first of two recordings)", float(re.search(r"600174n0: photons \d+, 36 circles beside it (\S+)", log)[1]), "4")
say("sky near the place, Swift", float(re.search(r"20 to 47 arcseconds: (\S+) photons", log)[1]), "3.5")
less = float(re.search(r"with 1e\+22 .*: (\S+) of that", log)[1])
say("ROSAT with much more gas in front (in 100)", 100 * most(2) / (122 * less), "25")
june = float(re.search(r"eROSITA's band: (\S+)", log)[1])
say("eROSITA, nearest source (arcminutes)", min(float(r["arcmin_from_the_pulsar"]) for r in E), "1.7")
say("eROSITA, June 2025 against its faintest source within 8 arcminutes", june / min(float(r["flux_0.2_to_2.3_keV"]) for r in E), "7")

print("The period, from the entry's own photon times")
delay = [(float(r["seconds"]), float(r["delay_of_earth_s"]) + float(r["delay_of_xmm_s"])) for r in table("sun-center.csv")]
t, count = [], {}
for camera in ("mos1", "mos2", "pn"):
    with open(os.path.join(PAGE, f"arrival_times_{camera}.txt")) as f:
        v = [float(l) for l in f if l.strip()]
    count[camera] = len(v)
    for a in v:
        i = min(int(a // 500), len(delay) - 2)
        (p, q), (_, s) = delay[i], delay[i + 1]
        t.append(a + q + (s - q) * (a - p) / 500)
say("photons", len(t), "18299")
middle, half = (min(t) + max(t)) / 2, (max(t) - min(t)) / 2
F0, N = 1 / 46.6653, 500
part = 2 * (half + 1) / N
sums = {k: [0j] * N for k in (1, 2, 4)}
for a in t:
    a -= middle
    for k in sums:
        sums[k][int((a + half + 1) // part)] += cmath.exp(2j * math.pi * k * F0 * a)
mids = [-half - 1 + (i + 0.5) * part for i in range(N)]


def power(p):
    """strength of the pulse; p: step of the frequency in 1e-7 per s, change of the frequency in 1e-11 per s and s"""
    return 2 / len(t) * sum(abs(sum(z * cmath.exp(2j * math.pi * k * (p[0] * 1e-7 * m + p[1] * 0.5e-11 * m * m)) for z, m in zip(sums[k], mids))) ** 2 for k in sums)


def climb(p, free):
    step, top = 1.0, power(p)
    while step > 0.004:
        for d in [(step, 0), (-step, 0)] + ([(0, step), (0, -step)] if free else []):
            q = (p[0] + d[0], p[1] + d[1])
            v = power(q)
            if v > top:
                p, top = q, v
                break
        else:
            step /= 2
    return p, top


steady, a = climb((0.0, 0.0), False)
(f1, f2), b = climb((0.0, 3.0), True)
P = 1 / (F0 + f1 * 1e-7)
change = -f2 * 1e-11 * P * P
say("period in the middle (s)", P, "46.6653")
say("change (1e-8 s per s)", change * 1e8, "-8.5")
say("gain in power against a steady period", b - a, "24")
say("the period shrinks during the recording by (s)", abs(change) * 2 * half, "0.008")
log = words("period.txt")
n, scatter_p, scatter, big = re.search(r"(\d+) copies, steady: scatter of the period (\S+), change on average \S+, its scatter (\S+), as large as the real one (\d+)", log).groups()
say("copies with a steady period", int(n), "5000")
say("as large as the real change", int(big), "0")
say("error of the period (s)", float(scatter_p), "0.0002")
say("error of the change (1e-8)", float(scatter) * 1e8, "1.7")
say("change in units of its error", abs(change) / float(scatter), "5")
for kind in ("light doubles", "one maximum grows, the other shrinks"):
    m = re.search(rf"1000 copies, {kind}: .* change on average (\S+), its scatter \S+, as large as the real one (\d+)", log)
    yes(f"{kind}: no change made up, none of 1,000 as large", abs(float(m[1])) < 0.1e-8 and m[2] == "0")
values = {k: float(re.search(rf"  {re.escape(k)}: \S+ s +(\S+) ", log)[1]) * 1e8 for k in ("pn, waves 1, 2 and 4", "MOS1 and MOS2, waves 1, 2 and 4", "all, waves (2,)", "all, waves (4,)", "all, waves (1, 2)", "all, waves (1, 2, 3, 4)", "all, waves (1, 2, 3, 4, 5, 6)")}
for (k, v), text in zip(values.items(), ("-7.8", "-10.3", "-9.5", "-6.4", "-9.5", "-9.2", "-9.0")):
    say(f"change, {k}", v, text)
Q = [[float(v) for v in r.values()] for r in table("pieces.csv")]
x, _, y, e = zip(*Q)
_, c1 = curve([v / 1e4 for v in x], y, e, 1)
p2, c2 = curve([v / 1e4 for v in x], y, e, 2)
_, c3 = curve([v / 1e4 for v in x], y, e, 3)
for name, v, text in (("steady", c1, "22.8"), ("steady change", c2, "1.9"), ("one term more", c3, "1.5")):
    say(f"ten pieces, {name}, chi square", v, text)
say("ten pieces, change (1e-8)", 2 * p2[2] / 1e8 * 46.6653 * 1e8, "-9.8")
bend = 0.5 * abs(change) / P * half**2
say("first and last pulses early by (s)", bend, "2")
say("the same in 100 of a turn", 100 * bend / P, "4")
L = float(re.search(r"together (\S+)", words("before.txt"))[1]) * 4 * math.pi * (1.3e6 * 3.0857e18) ** 2
say("light at 1.3 million parsecs (1e38 erg per s)", L / 1e38, "2.4")
spin = lambda gauss: 5e-5 * 1.39 * (gauss / 2e12) ** (2 / 7) * 1.4 ** (-3 / 7) * (P * (L / 1e37) ** (3 / 7)) ** 2 / 3.156e7
say("falling gas, field of 1e12 gauss (1e-8 s per s)", spin(1e12) * 1e8, "5")
say("falling gas, field of 1e13 gauss", spin(1e13) * 1e8, "10")
SUN, G, LIGHT = 1.989e30, 6.674e-11, 2.998e8


def pull(partner, days):
    a = (G * (partner + 1.4) * SUN * (days * 86400) ** 2 / (4 * math.pi**2)) ** (1 / 3)
    return G * partner * SUN / a**2 / LIGHT * P


for partner, text in ((8, "19"), (20, "25")):
    say(f"round orbit that can do the same, partner of {partner} Suns, longest (days)", next(d / 10 for d in range(1000, 1, -1) if pull(partner, d / 10) >= abs(change)), text)

print("The star")
C = math.cos(math.radians(-26.143))
raw = (150.76114698, -26.14298587)                            # ESA's list of 0904550101, not corrected
pairs = [[float(v) for v in r.values()] for r in table("gaia-pairs.csv")]
w = [1 / (0.09 + r[2] ** 2) for r in pairs]
east, north = (sum(r[k] * v for r, v in zip(pairs, w)) / sum(w) for k in (0, 1))
say("Gaia stars", len(pairs), "11")
say("shift (arcseconds)", math.hypot(east, north), "1.1")
place = raw[0] + east / 3600 / C, raw[1] + north / 3600
say("RA", place[0], "150.76147")
say("Dec", place[1], "-26.14304")
shift_error = sum(w) ** -0.5
say("error in each direction, shift and photons only", math.hypot(shift_error, 0.068), "0.17")
say("error in each direction, with ESA's 0.3", math.sqrt(shift_error**2 + 0.068**2 + 0.09), "0.35")
say("circle of 95 in 100, small", 0.24 * math.sqrt(-2 * math.log(0.05)), "0.6")
say("circle of 95 in 100, large", 0.35 * math.sqrt(-2 * math.log(0.05)), "0.9")
away = lambda a, b: 3600 * math.hypot((a[0] - b[0]) * C, a[1] - b[1])
star, esa = (150.761512, -26.143082), (150.761623, -26.142959)
say("hot star from our place", away(star, place), "0.2")
say("ESA's corrected place from ours", away(esa, place), "0.6")
say("ESA's corrected place from the hot star", away(esa, star), "0.6")
T = [r for r in table("stars.csv") if float(r["arcsec_from_our_place"]) < 0.95]
say("stars of Hubble's list in the large circle", sum(float(r["arcsec_from_our_place"]) < 0.86 for r in T), "2")
say("with the one just outside", len(T), "3")
say("color of the hot star, F275W minus F814W", float(T[0]["f275w"]) - float(T[0]["f814w"]), "-0.51")
yes("only the first is hot and bright", [r["hot_and_bright"] for r in T] == ["yes", "no", "no"])
for r, far, mags in zip(T, ("0.2", "0.4", "0.9"), (("21.90", "21.91", "21.86", "22.00", "22.42"), ("25.41", "25.24", "25.05", "24.73", "24.66"), ("", "", "26.08", "24.20", "22.87"))):
    say("distance", float(r["arcsec_from_our_place"]), far)
    for band, m in zip(("f225w", "f275w", "f336w", "f475w", "f814w"), mags):
        if m:
            say(f"  {band.upper()}", float(r[band]), m)
H = [(float(r["east_arcsec"]), float(r["north_arcsec"])) for r in table("hot-stars.csv")]
say("hot bright stars within 15 arcseconds", sum(math.hypot(*h) < 15 for h in H), "23")
rng, gap = random.Random(4), []
for _ in range(40000):
    r, a = math.sqrt(rng.uniform(9, 225)), rng.uniform(0, 2 * math.pi)
    gap.append(min(math.hypot(r * math.cos(a) - h[0], r * math.sin(a) - h[1]) for h in H))
for circle, text in ((1.0, "9"), (0.59, "3"), (0.86, "7")):
    say(f"one within {circle} arcseconds of a random place (in 100)", 100 * sum(g < circle for g in gap) / len(gap), text)
Y = table("steady.csv")
yes("red light, two dates of 2024: 0.02 brighter than in 2020", [r["date"] for r in Y if r["filter"] == "f814w"] == ["2024-11-09", "2024-12-23"] and all(f"{float(r['fainter_than_on_the_first_date']):.2f}" == "-0.02" for r in Y if r["filter"] == "f814w"))
say("its error from the photons", max(float(r["error_from_the_photons"]) for r in Y), "0.03")
say("scatter of stars as bright", max(float(r["scatter_of_stars_as_bright"]) for r in Y), "0.07")

print("\nEvery number is as in the text." if not wrong else f"\n{wrong} numbers differ from the text.")
sys.exit(bool(wrong))
