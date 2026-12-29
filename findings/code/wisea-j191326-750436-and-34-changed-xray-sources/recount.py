"""recount.py : counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages.
Use: python3 recount.py"""
import csv, math, os, random
from collections import Counter, defaultdict
from statistics import mean, median

HERE = os.path.dirname(os.path.abspath(__file__))
f = float


def table(name):
    with open(os.path.join(HERE, name), newline="") as h:
        return list(csv.DictReader(h))


def gamma_p(a, x):
    """regularized lower incomplete gamma function"""
    if x <= 0:
        return 0.0
    front = math.exp(a * math.log(x) - x - math.lgamma(a))
    if x < a + 1:
        term = total = 1 / a
        k = a
        while abs(term) > 1e-13 * abs(total):
            k += 1
            term *= x / k
            total += term
        return total * front
    b = x + 1 - a
    c, d = 1e300, 1 / b
    h = d
    for i in range(1, 2000):
        an = -i * (i - a)
        b += 2
        d = 1 / ((an * d + b) or 1e-300)
        c = (b + an / c) or 1e-300
        h *= d * c
        if abs(d * c - 1) < 1e-13:
            break
    return 1 - front * h


KEPT = {}


def gamma_inverse(a, p):
    """x with gamma_p(a, x) = p"""
    if (a, p) not in KEPT:
        lo, hi = 0.0, a + 10 * math.sqrt(a) + 20
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if gamma_p(a, mid) < p else (lo, mid)
        KEPT[a, p] = (lo + hi) / 2
    return KEPT[a, p]


def low(n, p=0.023):
    return gamma_inverse(n, p) if n > 0 else 0.0


def high(n, p=0.023):
    return gamma_inverse(n + 1, 1 - p)


def share(n, total, per):
    return "%d of %s = %.2f (%.2f to %.2f) in %s" % (n, total, n / total * per, low(n, 0.025) / total * per, high(n, 0.025) / total * per, format(per, ","))


def sure(r, z=1.0):
    """smallest rise, smallest fall, and the smallest fall if the source had gone out altogether"""
    n, b, t, k = f(r["photons"]), f(r["sky"]), f(r["seconds"]), f(r["scale"]) * z
    then, when = f(r["erosita_photons"]), f(r["erosita_seconds"])
    top, bottom = high(then) / when, low(then) / when
    return round(max(low(n) - b, 0) / t / k / top, 2), round(bottom / (max(high(n) - b, 3) / t / k), 2), round(bottom / (3.5 / t / k), 2)


print("== All comparisons")
P = table("pictures.csv")
A = table("comparisons-1.csv") + table("comparisons-2.csv")
print(len(P), "pictures from", min(r["start"] for r in P)[:10], "to", max(r["start"] for r in P)[:10], "| after December 2025:", sum(r["start"] > "2026" for r in P))
names = Counter(r["erosita_name"] for r in A)
print(len(A), "comparisons of", len(names), "different sources |", sum(v == 2 for v in names.values()), "of them lie in two pictures")
for r in A:
    r["up"], r["down"], r["could"] = sure(r)
up = [r for r in A if r["up"] >= 3]
down = [r for r in A if f(r["likelihood"]) >= 10 and r["down"] >= 3]
able = [r for r in A if f(r["likelihood"]) >= 10 and r["could"] >= 3]
in_able = [r for r in down if r in able]
print("surely three times brighter:", share(len(up), len(A), 1000))
print("bright enough to show a fading:", len(able))
print("  brighter among them:", share(sum(r in able for r in up), len(able), 1000))
print("surely three times fainter:", len(down), "| among the bright enough:", share(len(in_able), len(able), 1000))
print("  not among them:", [r["erosita_name"] for r in down if r not in able])
print("bright now, not in the first list:", share(7, 270, 100), "square degrees (the area is not counted here)")

print("\n== If the zero point is wrong")
S = table("sources.csv")
seven = [r for r in S if r["change"].startswith("not")]
galaxy = [r for r in A if r["erosita_name"] == "J191326.9-750438"][0]
for z, words in ((0.81, "19 in 100 lower"), (1, "as we used it"), (1.10, "10 in 100 higher"), (1.23, "23 in 100 higher")):
    up2, down2 = [r for r in A if sure(r, z)[0] >= 3], [r for r in A if f(r["likelihood"]) >= 10 and sure(r, z)[1] >= 3]
    print("scale %s: %d brighter, %d fainter, %d of the seven stay | the galaxy: clearly at least %.1f times" % (words, len(up2), len(down2), sum(f(r["sure_factor"]) / z >= 3 for r in seven), sure(galaxy, z)[0]))

print("\n== The 35")
print(Counter(r["change"] for r in S))
for c in ("brighter", "not in the first list", "fainter"):
    print("  ", c, dict(Counter(r["kind"] for r in S if r["change"] == c)))
stars = [r for r in S if r["kind"] in ("star", "red dwarf", "young star")]
print(len(stars), "stars,", sum(r["kind"] == "active galaxy" for r in S), "active galaxies,", sum(r["kind"] == "galaxy" for r in S), "other galaxies,", sum(r["kind"] == "unclear" for r in S), "unclear")
found = {r["erosita_name"] for r in up + down}
print("the same sources as counted above:", found == {r["erosita_name"].replace("1eRASS ", "") for r in S if r["erosita_name"]})
part = [f(r["flux_second_list"]) / f(r["flux_2020"]) for r in S if r["change"] == "fainter"]
print("fainter ones, average of 2020/21 over the first pass: %.2f to %.2f" % (min(part), max(part)))
print("not in the first list, but in the second:", sum(bool(r["second_list_photons"]) for r in S if r["change"].startswith("not")))
print("fainter ones that fall out with the scale 19 in 100 lower:", sum(f(r["sure_factor"]) * 0.81 < 3 for r in S if r["change"] == "fainter"))

print("\n== The galaxy WISEA J191326.74-750436.2")
g = [r for r in S if "J191326" in r["name"]][0]
now = (f(g["photons"]) - f(g["sky"])) / f(g["seconds"]) / f(g["scale"])
then = f(g["erosita_photons"]) / f(g["erosita_seconds"])
F0 = 1e14 / 1.074e12
print("%d photons, %.1f from the sky | now over 2020: %.1f (%s to %s)" % (f(g["photons"]), f(g["sky"]), now / then, g["times_low"], g["times_high"]))
print("X-ray light, 1e-14 erg/s/cm2, 0.2 to 2.3 keV: now %.0f (%s to %s), 2020 %.1f, 2020/21 %s, 2011/13 1.08" % (now * F0, g["flux_now_low"], g["flux_now_high"], then * F0, g["flux_second_list"]))
print("over 2013 alone (1.22): %.0f times" % (now * F0 / 1.22))
print("over 2011/13: 2020 %.1f times, 2020/21 %.1f, 2024 %.0f" % (then * F0 / 1.08, f(g["flux_second_list"]) / 1.08, now * F0 / 1.08))
print("error of the last: %.0f in 100 from the photons alone" % (100 * math.hypot(0.2, math.sqrt(60) / 57.16)))

print("\n== Older measurements")
O = defaultdict(list)
for r in table("older-x-rays.csv"):
    O[r["name"], r["change"]].append(r)
bright = [k for k in O if k[1] != "fainter"]
print(len(O), "of the 35 stand in an older list,", len(bright), "of them bright now")
# as bright before: an older value reaches ours within its error, or a lower end of an older value lies above ours
as_bright = [k[0] for k in bright if any(f(r["flux"]) + 1.5 * f(r["error"] or 0) >= f(r["ours_in_that_band"]) or f(r["highest_lower_end"] or 0) >= f(r["ours_in_that_band"]) for r in O[k])]
print(len(as_bright), "were about as bright before, or brighter:", ", ".join(as_bright))

print("\n== Other pictures of the same places")
V = defaultdict(list)
for r in table("other-pictures.csv"):
    V[r["name"]].append(r)
print(len(V), "places with more than one picture")
for n in ("2MASS J03270237-3818179", "WISEA J112809.58-243733.6", "Y Leo", "IRAS 05472-2426"):
    print("  ", n, ", ".join("%s: %s" % (r["start"], r["times_main_picture"]) for r in sorted(V[n], key=lambda r: r["start"])))

print("\n== Second measurement without names")
M = table("second-measurement.csv")
print(Counter(r["sort"] for r in M))
stay = 0
for r in [r for r in M if r["sort"] == "marked"]:
    faint = r["mark"] == "fainter"
    ours, theirs = (f(r["sure_fainter"]), f(r["their_sure_fainter"])) if faint else (f(r["sure_brighter"]), f(r["their_sure_brighter"]))
    a, b = f(r["photons"]) - f(r["sky"]), f(r["their_photons"]) - f(r["their_sky"])
    if r["mark"].startswith("not"):   # no earlier entry: against 12 photons
        q = b / (12 * f(r["scale"]) * f(r["their_seconds"]) / f(r["earlier_seconds"]))
    else:
        q = f(r["their_times"])
    p = f(r["times"])
    near = (faint and a < 3 and b < 3) or (p > 0 and q > 0 and max(p / q, q / p) <= 1.5)
    ok = theirs >= (2.5 if ours >= 3 else 1.7) and near
    stay += ok
    if ok != (r["stays"] == "yes"):
        print("differs from the table:", r["place"])
print(stay, "of the marked ones stay")
print("called changed among the others:", sum(max(f(r["their_sure_brighter"]), f(r["their_sure_fainter"])) >= 2 for r in M if r["sort"] == "ordinary") + sum(f(r["their_sure_brighter"]) >= 2 for r in M if r["sort"] == "empty"))

print("\n== What chance alone would mark (from chance.csv, not simulated again)")
for r in table("chance.csv"):
    if r["share_that_jump"] == "0.00" and r["ordinary_factor"] in ("1.82", "1.91", "2.00"):
        print("  true scale %s, ordinary factor %s, judged with %s: brighter %s expected, at most %s | fainter %s, at most %s" % (r["true_scale_over_ours"], r["ordinary_factor"], r["judged_with"], r["brighter_expected"], r["brighter_at_most"], r["fainter_expected"], r["fainter_at_most"]))
B = table("weaker-changes.csv")
print("\nweaker or at a target:", len(B), "| weaker:", sum(r["at_target"] == "no" for r in B), "| at a target:", sum(r["at_target"] == "yes" for r in B))

print("\n== The galaxy's visible light")
L = table("visible-light.csv")


def nights(light, start, column):
    """all values of one color and one year or month. The reference picture itself counts as 0"""
    return [f(r[column] or 0) for r in L if r["light"].startswith(light) and r["day"].startswith(start)]


for light, start, words in (("blue", "2017", "20 June 2017"), ("blue", "2022", "10 May 2022"), ("blue", "2025", "20 July 2025"), ("red", "2017", "20 June 2017")):
    ours = mean(nights(light, start, "brighter_by"))
    theirs = mean(nights(light, start, "their_brighter_by")) - mean(nights(light, "2016", "their_brighter_by"))
    print("  %s, %s: %.2f times 2016 (%.2f magnitudes brighter) | without names %.2f times (%.2f)" % (words, light, 10 ** (0.4 * ours), ours, 10 ** (0.4 * theirs), theirs))
i = [r for r in L if r["light"].startswith("near infrared (i)")]
print("   near infrared, against September 2019:", ", ".join("%s: %.2f times" % (r["day"], 10 ** (0.4 * f(r["brighter_by"]))) for r in i if r["brighter_by"]))
in_100 = lambda m: "%.3f magnitudes, or %.0f in 100" % (f(m), 100 * (10 ** (0.4 * f(m)) - 1))
late = [r for r in L if r["light"][:3] in ("blu", "red") and r["day"] > "2017"]
print("   28 against 29 June 2016, blue:", in_100(L[0]["brighter_by"]))
apart = (abs(f(L[0]["brighter_by"])) + abs(f(L[1]["brighter_by"]))) / 2  # how far the two June nights lie apart
half = apart / 2  # so far each of them lies from their mean
flicker = apart / math.sqrt(2)  # scatter of one night, if the galaxy flickers like that every night
print("   each June night lies %.3f from their mean, one night scatters by %.3f" % (half, flicker))
for words, extra in (("June nights counted in", half), ("later night may flicker, too", math.hypot(half, flicker))):
    print("   change over error, %s:" % words, ", ".join("%s: %.1f" % (r["day"], f(r["brighter_by"]) / math.hypot(extra, f(r["error"]))) for r in late if r["light"][:4] == "blue"))
print("   without names, against 28 June 2016 alone:", ", ".join("%s: %.0f" % (r["day"], f(r["their_brighter_by"]) / f(r["their_error"])) for r in L if r["light"][:4] == "blue" and r["day"] > "2017"))
print("   errors of these nights: from", in_100(min(r["error"] for r in late)), "(ours) to", in_100(max(r["their_error"] for r in late)), "(without names)")
T = table("visible-light-test.csv")
for w in ("neighbor with added light", "quiet neighbor", "neighbor that our rule had called changed", "the galaxy"):
    print("  ", w + ":", dict(Counter(r["called_changed"] for r in T if r["what_it_is"] == w)))

print("\n== The warm dust of 20 galaxies")
D = table("dust.csv")


def rank_test(a, b):
    """chance that luck puts group a so far above group b (one-sided rank test, normal approximation)"""
    both = sorted(a + b)
    place = {x: both.index(x) + (both.count(x) + 1) / 2 for x in set(both)}
    m, n = len(a), len(b)
    u = sum(place[x] for x in a) - m * (m + 1) / 2
    return math.erfc((u - m * n / 2 - 0.5) / math.sqrt(m * n * (m + n + 1) / 12) / math.sqrt(2)) / 2


def compare(words, value, draws=0):
    a, b = [[value(r) for r in D if r["group"] == g and value(r) is not None] for g in ("X-rays jumped", "steady X-rays")]
    more = lambda x: "%d" % round(100 * (10 ** (0.4 * x) - 1))
    d = median(a) - median(b)
    print("%s: %d against %d galaxies, %.3f against %.3f magnitudes (%s and %s in 100)" % (words, len(a), len(b), median(a), median(b), more(median(a)), more(median(b))))
    print("   difference %.3f magnitudes, or %s in 100 | luck: 1 in %.0f" % (d, more(d), 1 / rank_test(a, b)))
    if draws:
        draw = random.Random(1)
        m = sorted(median(draw.choices(a, k=len(a))) - median(draw.choices(b, k=len(b))) for _ in range(draws))
        low_end, high_end = m[draws // 40], m[-draws // 40]
        print("   range for 95 in 100: %.3f to %.3f, or %s to %s in 100" % (low_end, high_end, more(low_end), more(high_end)))


compare("2020 to 2026", lambda r: f(r["change"]) if r["change"] else None, 20000)
compare("counted from 2014 to 2019", lambda r: f(r["change"]) - f(r["magnitude_2020_minus_2014_to_2019"]) if r["change"] and r["magnitude_2020_minus_2014_to_2019"] else None, 4000)
compare("without names, 2020 to 2026", lambda r: f(r["second_change"]) if r["second_change"] else None)
compare("without AT 2024qor", lambda r: f(r["change"]) if r["change"] and r["name_in_transient_list"] != "AT 2024qor" else None, 4000)
compare("without all in the Transient Name Server's list", lambda r: f(r["change"]) if r["change"] and not r["name_in_transient_list"] else None, 4000)
compare("error at most 0.12", lambda r: f(r["change"]) if r["change"] and f(r["error"]) <= 0.12 else None)
print("(the ranges come from random draws, so their last digit can differ from the README's)")
J = [r for r in D if r["group"] == "X-rays jumped"]
print("above the middle of their own partners:", sum(f(r["change"]) > median(f(q["change"]) for q in D if q["partner_of"] == r["number"] and q["change"]) for r in J), "of", len(J))
both = [f(r["second_change"]) - f(r["change"]) for r in D if r["change"] and r["second_change"]]
print("the two measurements agree within 0.15 magnitudes, once their middle difference is taken out:", sum(abs(x - median(both)) <= 0.15 for x in both), "of", len(both))
print("where the 20 stand here:", dict(Counter(r["table"] for r in J)), "| all found in sources.csv:", {r["name"] for r in J if r["table"] == "sources.csv"} <= {r["name"] for r in S})
