"""recount.py : counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages.
Use: python3 recount.py"""
import csv, math, os
from collections import Counter, defaultdict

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
