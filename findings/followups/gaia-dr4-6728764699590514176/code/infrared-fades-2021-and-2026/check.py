"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no network, a second or two.

python3 check.py          compares every number with the text; ends with an error if one differs
python3 check.py --write  also writes colors.csv and chart.csv again
"""
import csv, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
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


def median(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def line(x, y):
    """straight line: slope, its error, scatter, mean of y"""
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sx = sum((a - mx) ** 2 for a in x)
    k = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sx
    sd = math.sqrt(sum((b - my - k * (a - mx)) ** 2 for a, b in zip(x, y)) / (n - 2))
    return k, sd / math.sqrt(sx), sd, my


mag = lambda share: -2.5 * math.log10(share)
left = lambda m: 10 ** (-0.4 * m)

# ---------------------------------------------------------------- SPHEREx
ALL = table("spherex-pictures.csv")
SPRING, NOW, LAST = "spring 2026", "September 2026", "September 2025"
# Least error of "light left" in each detector: the scatter of 26 practice pairs, which aren't in this folder.
LEAST = {1: .03, 2: .032, 3: .04, 4: .065, 5: .10, 6: .20}


def pictures(det, look):
    return [p for p in ALL if int(p["detector"]) == det and p["look"] == look]


def light(rows, who="star"):
    """light over the light that Gaia's brightness and color foretell: weighted mean, error, pictures used"""
    y = [float(p[who + "_mjy"]) / float(p[who + "_gaia_mjy"]) for p in rows]
    s = [float(p[who + "_error"]) / float(p[who + "_gaia_mjy"]) for p in rows]
    m = median(y); mad = 1.4826 * median([abs(a - m) for a in y])
    keep = [i for i in range(len(y)) if abs(y[i] - m) < 4 * max(s[i], mad)]
    y = [y[i] for i in keep]; w = [1 / s[i] ** 2 for i in keep]
    mean = sum(a * b for a, b in zip(w, y)) / sum(w); plain = sum(y) / len(y)
    sd = math.sqrt(sum((a - plain) ** 2 for a in y) / len(y))
    return mean, max(1 / math.sqrt(sum(w)), sd / math.sqrt(len(y))), len(y)


def share(det, look, who="star"):
    a, b = light(pictures(det, look), who), light(pictures(det, NOW), who)
    r = a[0] / b[0]
    return r, max(LEAST[det], math.hypot(a[1], r * b[1]) / b[0])


STAR = {d: share(d, SPRING) for d in range(1, 7)}
C1 = {d: share(d, SPRING, "c1") for d in range(1, 7)}
SHALLOW = {d: share(d, LAST) for d in range(1, 7)}
MICRO = {d: [float(p["micrometers"]) for p in pictures(d, SPRING)] for d in range(1, 7)}

print("1. The table of six colors")
TEXT = {1: ("0.74", "1.11", "-0.02", "0.03", "0.75", "0.03", "1.01", "0.03"),
        2: ("1.11", "1.64", "0.00", "0.03", "0.89", "0.03", "0.99", "0.04"),
        3: ("1.65", "2.39", "0.16", "0.04", "0.95", "0.04", "1.00", "0.04"),
        4: ("2.46", "3.81", "0.45", "0.07", "1.01", "0.07", "0.98", "0.07"),
        5: ("3.80", "4.42", "0.50", "0.10", "1.08", "0.13", "1.03", "0.10"),
        6: ("4.43", "4.99", "0.62", "0.20", "0.71", "0.20", "0.91", "0.20")}
for d, t in TEXT.items():
    v = (min(MICRO[d]), max(MICRO[d]), *STAR[d], *SHALLOW[d], *C1[d])
    for name, a, b in zip(("from", "to", "spring 2026", "error", "September 2025", "error", "C1", "error"), v, t):
        say(f"detector {d}, {name}", a, b)
say("SPHEREx pictures used", sum(p["look"] != "not used" for p in ALL), "319")
say("pictures not used", sum(p["look"] == "not used" for p in ALL), "22")
for month, n in (("2025-10", "8"), ("2026-05", "8"), ("2026-10", "6")):
    say(f"  of these from {month}", sum(p["look"] == "not used" and p["date"].startswith(month) for p in ALL), n)
for look, a, b in ((LAST, "2025-09-04", "2025-09-14"), (SPRING, "2026-03-25", "2026-04-05"), (NOW, "2026-08-31", "2026-09-14")):
    days = sorted(p["date"] for p in ALL if p["look"] == look)
    yes(f"{look} runs from {a} to {b}", (days[0], days[-1]) == (a, b))
for d, m in ((1, "0.91"), (2, "1.35"), (4, "3.10")):
    say(f"detector {d}, mean of the wavelengths in spring", sum(MICRO[d]) / len(MICRO[d]), m)

print("2. How deep was the fade of spring 2026?")
for d, s, m in ((1, "0.060", 3.0), (2, "0.064", 2.9)):
    top = max(STAR[d][0], 0) + 2 * STAR[d][1]
    say(f"detector {d}, two errors above nothing", top, s)
    yes(f"  more than {m} magnitudes ({mag(top):.3f})", m < mag(top) < m + .1)

print("3. One curve for six colors: fade in magnitudes = A * (micrometers / 0.93) ^ -steepness")


def fit(values, top=8.0, step=.05):
    best, curve = (1e9, 0, 0), []
    for j in range(121):
        s = -1 + .05 * j
        k = {d: [(l / .93) ** -s for l in MICRO[d]] for d in values}
        low = 1e9
        for i in range(int(round(top / step)) + 1):
            c = sum(((sum(left(i * step * q) for q in k[d]) / len(k[d]) - v) / e) ** 2 for d, (v, e) in values.items())
            if c < low: low = c
            if c < best[0]: best = (c, s, i * step)
        curve.append((s, low))
    ok = [s for s, c in curve if c - best[0] <= 4 * max(1, best[0] / max(len(values) - 2, 1))]
    return best[1], min(ok), max(ok), best[2], best[0]


full = fit(STAR); two = fit({d: STAR[d] for d in (1, 4)}, step=.1); three = fit({d: STAR[d] for d in (1, 2, 3)}, step=.1)
def shallowest(values, best):
    """the least A that the curve can have: chi square up by 4"""
    for i in range(161):
        for j in range(121):
            q = {d: [(l / .93) ** -(-1 + .05 * j) for l in MICRO[d]] for d in values}
            if sum(((sum(left(.05 * i * a) for a in q[d]) / len(q[d]) - v) / e) ** 2 for d, (v, e) in values.items()) <= best + 4: return .05 * i


say("all six, A at least", shallowest(STAR, full[4]), "5.0")
for name, v, t in zip(("steepness", "from", "to", "A", "chi square"), full, ("1.75", "1.3", "1.95", "7.95", "2.5")): say("all six, " + name, v, t)
for name, v, t in zip(("steepness", "from", "to"), two, ("1.9", "1.05", "2.2")): say("detectors 1 and 4 alone, " + name, v, t)
for name, v, t in zip(("steepness", "from", "to"), three, ("1.75", "0.65", "2.15")): say("detectors 1 to 3 alone, " + name, v, t)
yes('SPHEREx gets the word "weaker": above 0.9 (all six) and above 0.85 (1 and 4)', full[1] > .9 and two[1] > .85 and STAR[1][0] + 3 * STAR[1][1] < .63 and full[4] <= 14)
yes('the addition "or glowing dust fills in" applies: 1 to 3 alone not above 0.9', three[1] <= .9)

print("4. A hidden star and glowing dust instead")
glow = lambda l, t: l ** -3 / (math.exp(14387.8 / l / t) - 1)


def hot(t):
    m = {d: sum(glow(l, t) / glow(l, 5500) for l in MICRO[d]) / len(MICRO[d]) for d in STAR}
    f = sum(m[d] * v / e ** 2 for d, (v, e) in STAR.items()) / sum(m[d] ** 2 / e ** 2 for d, (v, e) in STAR.items())
    return sum(((v - f * m[d]) / e) ** 2 for d, (v, e) in STAR.items()), f, 100 * f * (t / 5500) ** 4


for t, c, s in ((1200, "8.3", "2.8"), (1300, "6.0", "3.0"), (1550, "3.8", "3.5"), (1800, "5.9", "4.0"), (2000, "9.9", "4.4")):
    say(f"{t} K, chi square", hot(t)[0], c); say(f"{t} K, in 100 of the star's light", hot(t)[2], s)

print("5. Day by day")
dust = lambda l: left(full[3] * (l / .93) ** -full[0])
chart = []
for d in range(1, 7):
    ref, refc = light(pictures(d, NOW)), light(pictures(d, NOW), "c1"); rows = pictures(d, SPRING); days = sorted({p["date"] for p in rows})
    val = lambda p, who, r: float(p[who + "_mjy"]) / float(p[who + "_gaia_mjy"]) / r[0]
    err = lambda p, who, r: float(p[who + "_error"]) / float(p[who + "_gaia_mjy"]) / r[0]
    group = {q: [p for p in rows if p["date"] == q] for q in days}; out = {}
    for who, r in (("star", ref), ("c1", refc)):
        gap = [val(p, who, r) - sum(val(o, who, r) for o in g) / len(g) for g in group.values() for p in g]
        sd = math.sqrt(sum(a * a for a in gap) / (len(rows) - len(days)))
        for q, g in group.items():
            w = [err(p, who, r) ** -2 for p in g]
            out[q, who] = (sum(a * val(p, who, r) for a, p in zip(w, g)) / sum(w), max(1 / math.sqrt(sum(w)), sd / math.sqrt(len(g))))
    for q in days:
        m = [float(p["micrometers"]) for p in group[q]]
        chart.append([q, d, len(m), f"{sum(m) / len(m):.3f}", f"{min(m):.2f}", f"{max(m):.2f}", *(f"{v:.3f}" for v in (*out[q, "star"], *out[q, "c1"])), "", ""])
four = {r[0]: r for r in chart if r[1] == 4}; one = {r[0]: r for r in chart if r[1] == 1}
for q, l, v in (("2026-03-26", "2.5", "0.27"), ("2026-03-25", "2.7", "0.34"), ("2026-03-27", "3.0", "0.45"), ("2026-03-28", "3.4", "0.61"), ("2026-03-29", "3.7", "0.64")):
    say(f"detector 4, {q}, micrometers", float(four[q][3]), l); say(f"detector 4, {q}, light left", float(four[q][6]), v)
yes("detector 1 shows nothing left on any of these five days (within two errors)", set(one) == set(four) and all(abs(float(r[6])) < 2 * float(r[7]) for r in one.values()))
gap = max(min(abs(float(a["mjd"]) - float(b["mjd"])) for b in pictures(1, SPRING)) for a in pictures(4, SPRING))
yes("every picture of detector 4 has one of detector 1 from the same second", gap * 86400 < 1)

print("6. The rule for a star that changes during the look")
rows = pictures(4, SPRING); ref = light(pictures(4, NOW))[0]
x = [float(p["mjd"]) for p in rows]; y = [float(p["star_mjy"]) / float(p["star_gaia_mjy"]) / ref for p in rows]; u = [dust(float(p["micrometers"])) for p in rows]
# 26 steady practice pairs seem to change by -0.019 of their light a day in detector 4, with a scatter of 0.027 (not in this folder)
STEADY, SPREAD = -0.0191, 0.0272
errors = lambda k: (k[0] / k[3] - STEADY) / math.hypot(k[1] / k[3], SPREAD)
k = line(x, y); say("detector 4 against the steady pairs, in errors (3 were allowed)", errors(k), "3.8")
b = line(x, [a - c for a, c in zip(y, u)]); say("change a day beside the dust curve", b[0], "0.03"); say("error", b[1], "0.02")
lot = random.Random(1); tries = 4000
seen = [errors(line(x, [c + lot.gauss(0, k[2]) for c in u])) for _ in range(tries)]; strikes = sum(abs(v) > 3 for v in seen)
say("an unchanging star sets the rule off, tens of 100 tries", 10 * strikes / tries, "3")
say("  as strongly as here, tens of 100 tries", 10 * sum(v >= errors(k) for v in seen) / tries, "1")
print("6b. September 2026: is the star too red? Star over C1, each after its Gaia color, against detector 1")
quiet = {d: light(pictures(d, NOW))[0] / light(pictures(d, NOW), "c1")[0] for d in range(1, 5)}
for d, t in ((2, "0.94"), (3, "0.86"), (4, "0.79")): say(f"detector {d}, times (1.25 was the mark)", quiet[d] / quiet[1], t)
print("6c. The unused pictures of May 2026, counted after the look")
may = {}
for d, who, t, u in ((3, "star", "0.44", "0.04"), (3, "c1", "1.03", "0.04"), (6, "star", "0.29", "0.32")):
    rows = [p for p in ALL if int(p["detector"]) == d and p["date"].startswith("2026-05")]; a, b = light(rows, who), light(pictures(d, NOW), who); r = a[0] / b[0]; may[d, who] = r
    say(f"detector {d}, pictures", len(rows), "4"); say(f"  {who}, left", r, t); say("  error", max(LEAST[d], math.hypot(a[1], r * b[1]) / b[0]), u)
april = next(r for r in chart if r[0] == "2026-04-02" and r[1] == 3); say("2 April, detector 3, left", float(april[6]), "0.12"); say("  error", float(april[7]), "0.04")
yes("both at the same wavelengths, 1.78 to 1.90", april[4:6] == ["1.78", "1.90"])
for s, t in ((1.75, "0.02"), (1.3, "0.9")): say(f"green light left in May by fine dust of steepness {s}, in 100", 100 * left(mag(may[3, "star"]) * (1.84 / .48) ** s), t)

print("7. WISE at 3.4 micrometers")
WISE = {r["visit"]: r for r in table("wise.csv")}
steady = [float(r["light_3_4"]) for r in WISE.values() if r["used_as"] == "steady"]
say("visits", len(WISE), "21"); say("steady visits", len(steady), "8"); say("their mean", sum(steady) / 8, "1.00"); say("exposures used", sum(int(r["pictures"]) for r in WISE.values()), "263")
error = math.hypot(.06, .042 / math.sqrt(8)); loss = {v: 1 - float(WISE[v]["light_3_4"]) for v in ("2015-03", "2021-03", "2021-09")}
say("error of one visit, in 100", 100 * error, "6")
for v, t in (("2015-03", "16"), ("2021-03", "31"), ("2021-09", "17")): say(f"{v}, lost in 100", 100 * loss[v], t)
yes('September 2021 gets the word "weaker": loss and two errors below 0.45', loss["2021-09"] + 2 * error < .45)
yes("March 2021 would get it, too", loss["2021-03"] + 2 * error < .45)

print("8. Against Andrew Montague's values in visible light")
# magnitudes fainter, days as MJD: green (g, 0.48 micrometers), red (i, 0.78), z (0.91)
G16, G23, I04, I14, IMAY, ISEP, Z18, Z21 = (59289.3941, 2.2535), (59296.3736, 2.5228), (59277.3765, .726), (59287.3981, 1.195), (59338.3552, 2.56), (59476.0844, 2.104), (59475.122, 1.8826), (59478.0278, 1.6598)
file = os.path.join(HERE, *[".."] * 4, "code", "gaia-dr4-6728764699590514176", "results.json")
if os.path.exists(file):
    page = json.load(open(file)); have = {round(e["mjd"], 4): e["delta_mag"] for e in page["decam"]["archive_i_epochs"] + page["decam"]["ls11_epochs"]}
    yes("the eight values stand like this in the page's results.json", all(abs(have[t] - m) < .002 for t, m in (G16, G23, I04, I14, IMAY, ISEP, Z18, Z21)))
    mixed = page["viewer_series"]["asassn_g_30d"]; month = lambda t: min(mixed, key=lambda p: abs(p[0] - t))[1]
    dark, aug, sep = month(2026.206) / 100, month(2026.616) / 100, month(2026.687) / 100
    say("mixed light of star and C1, March 2026, in 100", 100 * dark, "20"); say("August", 100 * aug, "81"); say("September", 100 * sep, "93")
    part = lambda c: (c, 100 * (aug - c) / (1 - c), 100 * (sep - c) / (1 - c))
    low, high = part((dark - .06) / .94), part(dark)
    say("C1's part of it, at least", 100 * low[0], "15"); say("at most", 100 * high[0], "20")
    spot = month(2026.3595) / 100; say("mixed light in May 2026", 100 * spot, "25")
    for (c, *_), t in ((low, "11"), (high, "5")): say("  the star alone, in 100", 100 * (spot - c) / (1 - c), t)
    say("the star alone in September 2026, at least", min(low[1], high[1]), "76"); say("at most", max(low[2], high[2]), "92")
else:
    print("  (the page's own results.json isn't here, so three comparisons are left out)")
say("red light lost on 19 September 2021, in 100", 100 * (1 - left(ISEP[1])), "86"); say("green light lost on 23 March 2021, in 100", 100 * (1 - left(G23[1])), "90"); say("Montague's deepest value, magnitudes", max(G23[1], IMAY[1]), "2.6")
curve = lambda l: l ** -1.75
lost = lambda f, m, a: 100 * (1 - left(m * f(3.4) / f(a)))
say("the curve at 3.4 micrometers from the red light of September 2021", lost(curve, ISEP[1], .78), "14")
for name, m, a, t in (("green, 23 March", G23[1], .48, "7"), ("red, 14 March", I14[1], .78, "8"), ("red, 4 May", IMAY[1], .78, "16")): say(f"the same for March 2021 from {name}", lost(curve, m, a), t)
for m, a, t in ((IMAY[1], .78, "2.4"), (G23[1], .48, "3.9")): say("March 2021 lies above that, in errors", (100 * loss["2021-03"] - lost(curve, m, a)) / 100 / error, t)
gaia = float(WISE["2015-03"]["visible_light_in_100"]); say("Gaia in March 2015, lost in 100", 100 - gaia, "65"); say("the curve at 3.4 micrometers from that", lost(curve, mag(gaia / 100), .62), "5")
say("the curve, green over red", curve(.48) / curve(.78), "2.3")
zmid = Z18[1] + (Z21[1] - Z18[1]) * (ISEP[0] - Z18[0]) / (Z21[0] - Z18[0]); say("September 2021, red over 0.91 micrometers, at the same moment", ISEP[1] / zmid, "1.16")
say("the curve wants", curve(.78) / curve(.91), "1.31")
imid = I14[1] + (I14[1] - I04[1]) / (I14[0] - I04[0]) * (G16[0] - I14[0]); say("March 2021, green over red, red carried on by two days", G16[1] / imid, "1.75")

print("9. Kinds of dust, worked out after the look (stone balls, Mie's formulas)")


def block(x, m):
    """how strongly a ball blocks light; x: its girth over the wavelength, m: refractive index"""
    n = int(x + 4 * x ** (1 / 3) + 2.5); mx = m * x; top = int(max(n, abs(mx)) + 16); D = [0j] * (top + 1)
    for k in range(top, 0, -1): D[k - 1] = k / mx - 1 / (D[k] + k / mx)
    p0, p1, c0, c1, q = math.cos(x), math.sin(x), -math.sin(x), math.cos(x), 0
    for k in range(1, n + 1):
        p = (2 * k - 1) / x * p1 - p0; c = (2 * k - 1) / x * c1 - c0; z, z1 = complex(p, -c), complex(p1, -c1)
        a = ((D[k] / m + k / x) * p - p1) / ((D[k] / m + k / x) * z - z1); b = ((D[k] * m + k / x) * p - p1) / ((D[k] * m + k / x) * z - z1)
        q += (2 * k + 1) * (a + b).real; p0, p1, c0, c1 = p1, p, c1, c
    return 2 * q / x ** 2


say("test of the formula, x = 10, m = 1.5 + 0.1i (known: 2.4598)", block(10, 1.5 + .1j), "2.4598")
SIZE = [.01 * 200 ** (i / 119) for i in range(120)]
Q = {l: [block(2 * math.pi * a / l, 1.7 + .03j if l < 2 else 1.66 + .03j) for a in SIZE] for l in (.48, .78, .91, 3.4)}
mix = lambda top: lambda l: sum(a ** -.5 * q for a, q in zip(SIZE, Q[l]) if a <= top)
for top, iz, sept, gi, mar in ((.25, "1.5", "5", "2.6", ("3", "3", "6")), (.5, "1.2", "6", "1.5", ("5", "3", "7")), (.7, "1.1", "11", "1.5", ("9", "6", "13")), (1.0, "1.1", "21", "1.4", ("18", "13", "25")), (2.0, "1.1", "44", "1.3", ("40", "28", "50"))):
    f = mix(top); print(f"  all sizes up to {top:g} micrometers")
    say("  red over 0.91 (found 1.16)", f(.78) / f(.91), iz); say("  lost at 3.4 in September 2021 (found 17)", lost(f, ISEP[1], .78), sept)
    say("  green over red (March 2021: 1.75)", f(.48) / f(.78), gi)
    for (m, a), t in zip(((G23[1], .48), (I14[1], .78), (IMAY[1], .78)), mar): say("  lost at 3.4 in March 2021 (found 31)", lost(f, m, a), t)


def cloud(thick, at, seen):
    """a cloud of fine dust, `thick` magnitudes at wavelength `at`, with gaps so that the star fades by `seen` there"""
    t = lambda l: left(thick * (l / at) ** -1.7); cover = (1 - left(seen)) / (1 - t(at))
    return cover, lambda l: 1 - cover + cover * t(l)


for thick, free, iz, sept in ((3, "9", "1.19", "18"), (4, "12", "1.11", "23")):
    c, h = cloud(thick, .78, ISEP[1]); print(f"  cloud {thick} magnitudes thick in red light")
    say("  star uncovered, in 100", 100 * (1 - c), free); say("  red over 0.91", ISEP[1] / mag(h(.91)), iz); say("  lost at 3.4 in September 2021", 100 * (1 - h(3.4)), sept)
c, h = cloud(4, .48, G23[1]); say("cloud with the green over red of March 2021", G23[1] / mag(h(.78)), "1.72"); say("  it loses at 3.4", 100 * (1 - h(3.4)), "11")

print("10. The nameless second measurement")
N = table("nameless.csv"); known = [abs(float(r["light_left_found"]) - float(r["light_left_laid_in"])) for r in N if r["what"] == "practice star"]
say("known values", len(known), "39"); say("within 0.12", sum(d <= .12 for d in known), "39"); say("largest miss", max(known), "0.10")
for r, t, u in zip([r for r in N if r["what"] == "this star"], ("0.02", "0.50", "0.85"), ((STAR[1][0], "-0.02"), (STAR[4][0], "0.45"), (float(WISE["2021-09"]["light_3_4"]), "0.83"))):
    say(f"this star at {r['micrometers']}, nameless", float(r["light_left_found"]), t); say("  ours", *u)

# ---------------------------------------------------------------- the tables made here
f = hot(1550)[1]
for i in range(87):
    l = .7 + .05 * i; chart.append(["", "", "", f"{l:.3f}", "", "", "", "", "", "", f"{dust(l):.3f}", f"{f * glow(l, 1550) / glow(l, 5500):.3f}"])
made = {"chart.csv": [["date", "detector", "pictures", "micrometers", "shortest", "longest", "star", "star_error", "c1", "c1_error", "fine_dust", "glowing_dust_1550_k"]] + chart,
        "colors.csv": [["detector", "shortest_micrometers", "longest_micrometers", "star_spring_2026", "error", "star_september_2025", "error", "c1_spring_2026", "error", "lost_magnitudes_spring_2026"]]
        + [[d, min(MICRO[d]), max(MICRO[d]), *(f"{v:.3f}" for v in (*STAR[d], *SHALLOW[d], *C1[d])), f"more than {math.floor(10 * mag(max(STAR[d][0], 0) + 2 * STAR[d][1])) / 10}" if d < 3 else f"{mag(STAR[d][0]):.2f}"] for d in range(1, 7)]}
print("11. The tables made here")
for name, rows in made.items():
    body = "\n".join(",".join(str(v) for v in r) for r in rows) + "\n"; to = os.path.join(HERE, name)
    if "--write" in sys.argv:
        with open(to, "w", newline="") as f_: f_.write(body)
    yes(f"{name} is what this program makes", os.path.exists(to) and open(to, newline="").read() == body)

print(f"\n{wrong} numbers differ from the text." if wrong else "\nEvery number is as in the text.")
sys.exit(bool(wrong))
