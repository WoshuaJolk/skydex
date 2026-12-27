"""Recalculates the numbers quoted in the entry from stars.csv. Plain Python 3, a few seconds. Run it from anywhere."""
import csv, math, os, random
D = os.path.dirname(os.path.abspath(__file__))
S = [r for r in csv.DictReader(open(os.path.join(D, "stars.csv"))) if r["share_of_planted_fades_found"] and float(r["share_of_planted_fades_found"]) >= .3]
G = lambda g: [r for r in S if r["group"] == g and (g != "red supergiant, not listed" or r["galaxy"] != "MW")]
listed, others, quiet = G("listed"), G("red supergiant, not listed"), G("quiet blue star")
n = lambda L, c: sum(int(r[c]) > 0 for r in L)
def middle(v): v = sorted(v); k = len(v) // 2; return v[k] if len(v) % 2 else (v[k - 1] + v[k]) / 2
def solve(f, a, b):
    for _ in range(80):
        c = (a + b) / 2
        if f(c): a = c
        else: b = c
    return a
def share(k, m): p, z = k / m, 1.96; c = p + z * z / 2 / m; h = z * (p * (1 - p) / m + z * z / 4 / m / m) ** .5; return (c - h) / (1 + z * z / m), (c + h) / (1 + z * z / m)      # Wilson's range
def poisson(k, m): return sum(math.exp(-m + i * math.log(m) - math.lgamma(i + 1)) for i in range(k + 1))
def count(k): return solve(lambda m: 1 - poisson(k - 1, m) < .025, 1e-9, 200), solve(lambda m: poisson(k, m) > .025, 1e-9, 200)
for name, L in (("listed", listed), ("others", others), ("quiet blue", quiet)):
    print("%-10s %3d usable | fade %d | brightening %d | sudden fade %d | sudden brightening %d | swing below the middle %.3f" % (name, len(L), n(L, "dips"), n(L, "brightenings"), n(L, "sudden_fades"), n(L, "sudden_brightenings"), middle([float(r["lower_quarter"]) for r in L])))
print("8 of 22 is %.0f in 100, 95%% range %.0f to %.0f" % ((100 * n(listed, "dips") / len(listed),) + tuple(100 * x for x in share(n(listed, "dips"), len(listed)))))
clean = lambda L: [r for r in L if r["light_of_neighbors_mixed_in"] != "yes"]
print("without neighbors' light: %d of %d against %d of %d" % (n(clean(listed), "dips"), len(clean(listed)), n(clean(others), "dips"), len(clean(others))))
W = [r for r in others if r["faded_in_Gaia_in_Wasserbaechs_files"] == "yes"]
print("of the others %d stand among Wasserbaech's 50 stars that faded in Gaia, %d of them had faded here; counted as listed: %d of %d against %d of %d" % (len(W), n(W, "dips"), n(listed, "dips") + n(W, "dips"), len(listed) + len(W), n(others, "dips") - n(W, "dips"), len(others) - len(W)))
g = random.Random(1); both = listed + others; hit = 0; N = 20000      # deals the word "listed" anew within each galaxy, in thirds of brightness
box = {}
for gal in ("LMC", "SMC"):
    q = sorted((r for r in both if r["galaxy"] == gal), key=lambda r: float(r["V_middle"]))
    for i, r in enumerate(q): box.setdefault((gal, 3 * i // len(q)), []).append(r)
B = [([int(r["dips"]) > 0 for r in q], sum(r["group"] == "listed" for r in q)) for q in box.values()]
for _ in range(N): hit += sum(sum(g.sample(d, k)) for d, k in B) >= n(listed, "dips")
print("8 or more by lot: %d of %d deals (the study's own deal, with classes of infrared brightness: 8 of 20,000)" % (hit, N))
for gal, hk, hy in (("LMC", 30, 2455.9), ("SMC", 7, 706.3), ("MW", 15, 3936.6)):
    L = [r for r in S if r["galaxy"] == gal and r["group"] in ("listed", "red supergiant, not listed") and r["light_of_neighbors_mixed_in"] != "yes"]
    y = sum(float(r["years_watched"]) for r in L); k = sum(int(r["sudden_fades"]) for r in L); a, b = count(k)
    print("%s: %d stars, %d sudden fades in %.0f star-years, as counted %.1f (%.1f to %.1f) per 1,000 | the hunters %d in %.0f, %.1f" % (gal, len(L), k, y, 1000 * k / y, 1000 * a / y, 1000 * b / y, hk, hy, 1000 * hk / hy))
