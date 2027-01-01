"""Counts the numbers of the follow-up again from the tables beside it and from the atlas's own table.   python3 check.py
Plain Python, no network, a few seconds. It says for each number whether it is the one in the text."""
import csv
import math
import os
import random
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
ATLAS = os.path.join(HERE, *[".."] * 4, "code", "spherex-dr1-qr3-comet-volatiles-outbursts", "comet_atlas_catalog.csv")
bad = []


def table(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def say(what, value, text):
    ok = value == text
    if not ok:
        bad.append(what)
    print("  %-74s %-16s %s" % (what, value, "as in the text" if ok else "THE TEXT SAYS %s" % (text,)))


def middle(values):
    v = sorted(values)
    return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


# ---------------------------------------------------------------- light -> molecules
AU = 1.495979e11                        # meters
H, LIGHT = 6.62607e-34, 2.99792458e8
CIRCLE = 12.3                           # arcseconds
WATER = dict(color=2.692, life=83000, photons=3.2e-4)          # life in seconds and photons a second for each molecule, 1 au from the Sun
CARBON = dict(color=4.26, life=500000, photons=2.6e-3)

shape = [(float(r["color_micrometers"]), float(r["share_of_top_100K"])) for r in table(os.path.join(HERE, "bands.csv"))]


def caught(color):
    "share of the band's top that a picture at this color catches"
    for (a, p), (b, q) in zip(shape, shape[1:]):
        if a <= color <= b and b - a < .1:
            return p + (q - p) * (color - a) / (b - a)
    return 0.


def width(a, b):
    s = [q for q in shape if a <= q[0] <= b]
    return sum((s[i + 1][0] - s[i][0]) * (s[i][1] + s[i + 1][1]) / 2 for i in range(len(s) - 1))


WATER["width"], CARBON["width"] = width(2.4, 2.96), width(4.08, 4.42)


def in_circle(life, sun, earth):
    "molecules in the circle for each one that leaves the comet in a second: straight flight at 0.8 km/s over the root of the distance from the Sun"
    speed = 800 / math.sqrt(sun)
    R, L = CIRCLE / 206265 * earth * AU, speed * life * sun ** 2
    total, n = L * (1 - math.exp(-R / L)), 4000                # all shells smaller than the circle
    top = math.log(40 * L / R)
    for i in range(n):                                         # larger shells: only the part in front of and behind the circle
        r = R * math.exp((i + .5) / n * top)
        total += math.exp(-r / L) * (1 - math.sqrt(1 - (R / r) ** 2)) * r * top / n
    return total / speed


def molecules(mJy, gas, sun, earth):
    "light at the top of the band -> molecules a second"
    color = gas["color"] * 1e-6
    watts = mJy * 1e-29 * LIGHT * gas["width"] * 1e-6 / color ** 2
    photons = watts * 4 * math.pi * (earth * AU) ** 2 / (H * LIGHT / color)
    return photons / (gas["photons"] / sun ** 2) / in_circle(gas["life"], sun, earth)


def solve(A, y):
    "least squares by hand: solution and its matrix of errors"
    n = len(y)
    M = [A[i][:] + [y[i]] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i]))
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(n):
            if k != i:
                M[k] = [a - M[k][i] * b for a, b in zip(M[k], M[i])]
    return [M[i][n] for i in range(n)], [[M[i][n + 1 + j] for j in range(n)] for i in range(n)]


def fit(rows, at, start, step):
    """light = dust (sunlight on dust, a straight line in color) + gas (shape of the band).  rows: color, light, error, share caught.
    The dust may differ by 10 in 100 from picture to picture.  -> light at the top of the band, its error"""
    X = [[(at / c) ** 2, (at / c) ** 2 * (c - start) / step, s] for c, _, _, s in rows]
    dust = [abs(v) for _, v, _, _ in rows]
    for _ in range(40):
        w = [1 / (e * e + (.1 * d) ** 2) for (_, _, e, _), d in zip(rows, dust)]
        N = [[sum(u * x[i] * x[j] for u, x in zip(w, X)) for j in range(3)] for i in range(3)]
        p, K = solve(N, [sum(u * x[i] * r[1] for u, x, r in zip(w, X, rows)) for i in range(3)])
        dust = [abs(x[0] * p[0] + x[1] * p[1]) for x in X]
    return p[2], math.sqrt(K[2][2])


pictures = {}
for r in table(os.path.join(HERE, "light.csv")):
    pictures.setdefault(r["comet"], [])
    if r["left_out"] == "" and r["light_mJy"] and r["fixed_light_mJy"]:
        pictures[r["comet"]].append([float(r[k]) for k in
                                     ("color_micrometers", "light_mJy", "error_mJy", "fixed_light_mJy", "sun_au", "earth_au", "day_MJD")])


def gas(rows, which):
    sun, earth = middle([q[4] for q in rows]), middle([q[5] for q in rows])
    R = []
    for c, light, error, fixed, r, d, _ in rows:
        k = (d / earth) ** 2 * ((r / sun) ** 2 if which is WATER else 1)
        R.append((c, (light - .06 * fixed) * k, math.hypot(error, .06 * fixed) * k, caught(c)))     # 6 in 100 of a star stay behind
    top, error = fit(R, 2.665, 2.6, .1) if which is WATER else fit(R, 4.26, 4.25, .15)
    return molecules(top, which, sun, earth), molecules(error, which, sun, earth), top / error, sun


print("Water and carbon dioxide, molecules a second")
water, ratio, error, sun, days = {}, {}, {}, {}, {}
for name, rows in pictures.items():
    w = [q for q in rows if q[0] < 3]
    g = [q for q in rows if q[0] > 4]
    on = [q for q in w if 2.6 <= q[0] <= 2.76]
    share = [caught(q[0]) for q in g]
    if on and len(w) - len(on) >= 3:
        water[name] = gas(w, WATER)
        sun[name] = water[name][3]
    c = None
    if len(g) >= 4 and max(share) >= .2 and sum(s < .08 for s in share) >= 3:
        c = gas(g, CARBON)
    if name in water and c:
        ratio[name] = c[0] / water[name][0]
        error[name] = ratio[name] * math.hypot(water[name][1] / water[name][0], c[1] / c[0])
        days[name] = min(abs(p[6] - q[6]) for p in on for q, s in zip(g, share) if s >= .2)
    print("  %-11s water %-24s carbon dioxide %-9s ratio %s" % (
        name, "%.1e (%.1f errors)" % (water[name][0], water[name][2]) if name in water else "-",
        "%.1e" % c[0] if c else "-", "%.3f +- %.3f" % (ratio[name], error[name]) if name in ratio else "-"))

say("comets looked at", len(pictures), 15)
say("water could be judged", len(water), 12)
say("water at 5 errors or more", sum(w[2] >= 5 for w in water.values()), 10)
say("water at 3 to 5 errors", sorted(n for n, w in water.items() if 3 <= w[2] < 5), ["499P", "C/2024 J3"])

print("\nAgainst the atlas")
atlas = {}
for r in table(ATLAS):
    name = r["full_name"].split(" (")[0].split("/")[0] if r["full_name"][0].isdigit() else r["full_name"].split(" (")[0]
    atlas[name + ("-B" if r["full_name"].endswith("-B") and not name.endswith("-B") else "")] = r
known = {n: float(atlas[n]["CO2_H2O_24"]) for n in atlas if atlas[n]["CO2_H2O_24"]}
quotient = {n: w[0] / float(atlas[n]["H2O_Q_24"]) for n, w in water.items()}
say("water within a factor of 1.5", sum(1 / 1.5 < q < 1.5 for q in quotient.values()), 10)
say("water of C/2026 A2, ours over the atlas's", round(quotient["C/2026 A2"], 1), .5)
say("water of C/2025 L1, ours over the atlas's", round(quotient["C/2025 L1"]), 3)
both = [n for n in ratio if n in known]
say("ratios in both tables, and within a factor of 1.5", (len(both), sum(1 / 1.5 < ratio[n] / known[n] < 1.5 for n in both)), (6, 5))
for name, text in {"220P": "0.007", "499P": "0.032", "P/2018 VN2": "0.042", "486P": "0.24", "C/2025 R1": "0.06", "C/2026 A2": "0.062",
                   "C/2025 R2": "0.46", "C/2024 J3": "0.6", "C/2025 N1": "0.26"}.items():
    say("ratio of " + name, "%.*f" % (len(text) - 2, ratio[name]), text)
say("lowest two ratios of the atlas", sorted(known, key=known.get)[:2], ["C/2026 A1", "235P"])
say("days between water and carbon dioxide, nearest pictures", (round(min(days.values())), round(max(days.values()))), (1, 15))

print("\nThe edge of the band")
print("    what pictures at the edge caught of the light in the middle, same comet, within 15 days (light above the dust)")
shares = {}
for name, rows in pictures.items():
    g = [q for q in rows if q[0] > 4]
    if len(g) < 4:
        continue
    earth = middle([q[5] for q in g])
    light = [(q[1] - .06 * q[3]) * (q[5] / earth) ** 2 for q in g]
    for q, v in zip(g, light):
        near = [(p, u) for p, u in zip(g, light) if abs(p[6] - q[6]) < 15]
        center = [(p, u) for p, u in near if caught(p[0]) > .6]
        beside = [u for p, u in near if caught(p[0]) < .02]
        if not .03 < caught(q[0]) < .6 or not center or len(beside) < 2:
            continue
        dust = middle(beside)
        top = sum((u - dust) / caught(p[0]) for p, u in center) / len(center)
        spread = math.sqrt(sum((u - sum(beside) / len(beside)) ** 2 for u in beside)) / len(beside)
        if top > 4 * middle([p[2] for p, _ in near]) and q[0] > 4.298:
            shares[name, q[0]] = ((v - dust) / top, math.hypot(q[2], spread) / top)
            print("      %-11s %.3f micrometers: %.2f +- %.2f, by theory %.2f" % (name, q[0], *shares[name, q[0]], caught(q[0])))
good = [v for (n, c), (v, e) in shares.items() if c < 4.31 and e < .1]
say("near 4.30, in 100, without the one poor value (499P)", (round(100 * min(good)), round(100 * max(good))), (6, 35))
good = [v for (n, c), (v, e) in shares.items() if c > 4.31 and e < .1]
say("near 4.32, in 100, without the one poor value (499P)", sorted(round(100 * v) for v in good), [4, 23])
edge = {r["comet"]: r for r in table(os.path.join(HERE, "edge.csv"))}


def edge_ratio(name, light, share):
    r = edge[name]
    return molecules(light / share, CARBON, float(r["sun_au"]), float(r["earth_au"])) / water[name][0]


low, high = [float(edge["235P"][k]) for k in ("above_dust_low_mJy", "above_dust_high_mJy")]
say("235P, edge light divided by 0.35 and 0.06", ("%.2f" % edge_ratio("235P", low, .35), "%.1f" % edge_ratio("235P", high, .06)), ("0.03", "0.2"))
say("235P, times the atlas's ratio, at least about", round(edge_ratio("235P", low, .35) / known["235P"]), 4)
say("235P, as if it were the middle", "%.2f" % edge_ratio("235P", low, 1), "0.01")
low, high = [float(edge["C/2026 A1"][k]) for k in ("above_dust_low_mJy", "above_dust_high_mJy")]
say("C/2026 A1, edge light divided by 0.23 and 0.04", ("%.2f" % edge_ratio("C/2026 A1", low, .23), "%.2f" % edge_ratio("C/2026 A1", high, .044)), ("0.02", "0.13"))
say("C/2026 A1, as if it were the middle", "%.3f" % edge_ratio("C/2026 A1", low, 1), "0.005")

print("\nThe two kinds: exact rank test, both sides, ties half")
kind = {n: "J" if atlas[n]["dyn_class"] == "JFC" else "L" for n in atlas if atlas[n]["dyn_class"] in ("JFC", "LPC", "DNC/HYP")}


def rank(values):
    "pairs in which the long-period comet is higher, number of pairs, how often chance gives a difference at least as large"
    J = [v for n, v in values.items() if kind[n] == "J"]
    L = [v for n, v in values.items() if kind[n] == "L"]
    z = J + L
    pairs = len(J) * len(L)

    def count(chosen):
        return sum((z[i] > z[j]) + .5 * (z[i] == z[j]) for i in chosen for j in range(len(z)) if j not in chosen)
    here = count(tuple(range(len(J), len(z))))
    every = [count(c) for c in combinations(range(len(z)), len(L))]
    return (len(J), len(L)), here, pairs, sum(abs(u - pairs / 2) >= abs(here - pairs / 2) - 1e-9 for u in every) / len(every), middle(J), middle(L)


def show(what, values, text):
    size, here, pairs, chance, a, b = rank(values)
    print("    %s: higher in %g of %d pairs, middle values %.3f and %.3f" % (what, here, pairs, a, b))
    say(what + ": sizes, chance", (size, "%.2f" % chance), text)


own = {n: v for n, v in ratio.items() if n in kind}
edges = ("235P", "C/2026 A1")
table_only = {n: v for n, v in known.items() if n in kind}
everything = {**table_only, **own}
without = {n: v for n, v in everything.items() if n not in edges}
far = {**{n: float(atlas[n]["rh_med_au"]) for n in everything}, **{n: sun[n] for n in own}}
show("the atlas as it stands", table_only, ((4, 6), "0.26"))
show("only our own ratios", own, ((4, 4), "0.11"))
show("ours and the atlas's, edge cases as in the atlas", everything, ((6, 7), "0.18"))
show("the same without the edge cases", without, ((5, 6), "0.08"))
show("without the edge cases, inside 2.4 au", {n: v for n, v in without.items() if far[n] < 2.4}, ((5, 4), "0.19"))
show("edge cases as in the atlas, inside 2.4 au", {n: v for n, v in everything.items() if far[n] < 2.4}, ((6, 5), "0.43"))
show("without the edge cases, 1.9 to 2.4 au", {n: v for n, v in without.items() if 1.9 < far[n] < 2.4}, ((3, 4), "0.63"))



print("\nThe same with the atlas's limits counted, too: a pair counts only if the limits leave no doubt which is higher (100,000 shuffles)")


def with_limits(what, values, text):
    limits = {n: (v, v) for n, v in values.items()}
    for n, r in atlas.items():
        if n in kind and n not in limits:
            if r["CO2_H2O_type_24"] == "upper_limit":
                limits[n] = (0, float(r["CO2_H2O_upper_3sig_24"]))
            if r["CO2_H2O_type_24"] == "lower_limit":
                limits[n] = (float(r["CO2_H2O_lower_3sig_24"]), 1e9)
    names = sorted(limits)
    score = [sum((limits[n][0] >= limits[m][1]) - (limits[n][1] <= limits[m][0]) for m in names if m != n) for n in names]
    size = sum(kind[n] == "L" for n in names)
    here = abs(sum(s for s, n in zip(score, names) if kind[n] == "L"))
    random.seed(1)
    chance = sum(abs(sum(random.sample(score, size))) >= here for _ in range(100000)) / 100000
    say(what + ": sizes, chance", ((len(names) - size, size), "%.2f" % chance), text)


with_limits("the atlas as it stands", table_only, ((9, 13), "0.18"))
with_limits("ours and the atlas's, edge cases as in the atlas", everything, ((9, 14), "0.28"))
for n in edges:
    atlas.pop(n)
with_limits("the same without the edge cases", without, ((8, 13), "0.21"))

print("\nRatio against distance from the Sun, the same 11 comets")


def ranks(v):
    return [sorted(v).index(x) + (v.count(x) - 1) / 2 for x in v]


names = list(without)
a, b = ranks([far[n] for n in names]), ranks([without[n] for n in names])
center = (len(names) - 1) / 2


def agree(p, q):
    return sum((x - center) * (y - center) for x, y in zip(p, q)) / math.sqrt(sum((x - center) ** 2 for x in p) * sum((y - center) ** 2 for y in q))


real = agree(a, b)
random.seed(1)
chance, tries = 0, 100000
for _ in range(tries):
    random.shuffle(b)
    chance += abs(agree(a, b)) >= abs(real) - 1e-9
say("rank correlation", "%.2f" % real, "0.64")
say("chance, by shuffling", "%.2f" % (chance / tries), "0.04")

print("\n" + ("everything agrees" if not bad else "DIFFERENT: " + ", ".join(bad)))
