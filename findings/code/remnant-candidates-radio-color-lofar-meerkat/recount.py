"""Counts the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, no network."""
import csv, math, os, statistics as st
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))
LN = math.log(1.284e9 / 144e6)          # slope = -ln(ratio) / LN, ratio = light at 144 MHz over light at 1,284 MHz
LIMIT = 1.55                            # this ratio is a slope of -0.2
KINDS = ("steep", "can't tell", "flat")
A = read("candidates.csv")
middle = lambda r: (float(r["slope_first_fit"]) + float(r["slope_second_fit"])) / 2
low = lambda r: float(r["ratio_lowest"])
high = lambda r: float(r["ratio_highest"] or 1e9)

print("1. The verdicts, from the limits in the table")
for r in A:
    if r["verdict"] == "no data":
        continue
    stands = bool(r["height_needed"]) and float(r["height_over_ground"]) >= float(r["height_needed"])
    word = "steep" if low(r) > LIMIT else "flat" if high(r) < LIMIT else "can't tell"
    assert stands == (r["stands_out"] == "yes") and (word if stands else "can't tell") == r["verdict"], r["name"]
count = lambda rows: " / ".join(str(sum(r["verdict"] == k for r in rows)) for k in KINDS)
listed = [r for r in A if not r["group"].startswith("apart")]
M = [r for r in listed if r["stands_out"] == "yes"]
print("   %d candidates, %d stand out: steep / can't tell / flat = %s" % (len(listed), len(M), count(M)))
for g in ("new", "older, in Anderson 2025", "older, other lists"):
    m = [r for r in M if r["group"] == g]
    print("   %-24s %d listed, %d stand out: %s" % (g, sum(r["group"] == g for r in listed), len(m), count(m)))
m = [r for r in A if r["group"] == "apart: found with LOFAR"]
print("   found with LOFAR, apart: %d listed, %d stand out: %s" % (len(m), sum(r["stands_out"] == "yes" for r in m), count([r for r in m if r["stands_out"] == "yes"])))
print("   middle slope of the %d: %.2f" % (len(M), st.median(map(middle, M))))
n = sum(bool(r["gas_cloud_beside"]) for r in M); f = [r for r in M if r["verdict"] == "flat"]
print("   a listed gas cloud beside it: %d of %d, among the flat ones %d of %d" % (n, len(M), sum(bool(r["gas_cloud_beside"]) for r in f), len(f)))

print("2. What the same rule would say if all of them were one kind of thing (from rates.csv)")
rates = Counter()
for r in read("rates.csv"):
    for k, col in zip(KINDS, ("steep", "cant_tell", "flat")):
        rates[r["what"], r["longitude"], r["diameter_arcmin"], r["height_over_ground"], k] += int(r[col])
        rates[r["what"], "both", r["diameter_arcmin"], r["height_over_ground"], k] += int(r[col])

def share(what, r):
    """Rates of the three verdicts for things of this size and brightness in the same part of the sky. Both parts together lend them six cases."""
    area = "40 to 61" if float(r["l_deg"]) > 39.95 else "30 to 40"
    b = float(r["height_over_ground"])
    cell = ("wider" if float(r["diameter_arcmin"]) > 10 else "up to 10", "below 3" if b < 3 else "3 to 6" if b < 6 else "above 6")
    here = [rates[(what, area) + cell + (k,)] for k in KINDS]
    both = [rates[(what, "both") + cell + (k,)] + 0.5 for k in KINDS]
    return [(h + 6 * a / sum(both)) / (sum(here) + 6) for h, a in zip(here, both)]

EXPECT = {}
for what in ("dimmed remnants", "dimmed gas clouds", "the same clouds with the color of thin gas", "empty circles"):
    e = [sum(x) for x in zip(*(share(what, r) for r in M))]
    EXPECT[what] = e
    print("   all %-44s steep %.1f, can't tell %.1f, flat %.1f" % (what, *e))
for g in ("new", "older, in Anderson 2025", "older, other lists"):
    print("   steep ones expected among the %s if all were remnants: %.1f" % (g, sum(share("dimmed remnants", r)[0] for r in M if r["group"] == g)))

print("3. The tests before the look")
T = read("tests.csv")
rem = [r for r in T if r["what"] == "remnant"]; gas = [r for r in T if r["what"] == "gas cloud" and r["verdict"] != "not measured"]
print("   %d known remnants: steep / can't tell / flat = %s" % (len(rem), count(rem)))
d = [middle(r) - float(r["slope_in_greens_catalog"]) for r in rem if r["slope_in_greens_catalog"]]
print("   mean difference to Green's catalog: %.2f, from %d" % (st.mean(d), len(d)))
print("   %d gas clouds measured of %d: %s" % (len(gas), sum(r["what"] == "gas cloud" for r in T), count(gas)))
D = read("dimmed-test.csv")
for size in ("up to 10", "wider"):
    q = [r for r in D if r["what"] == "dimmed remnants" and r["diameter_arcmin"] == size]
    print("   dimmed remnants, %s: steep %s of %s, flat %s" % ("wider than 10 arcminutes" if size == "wider" else "up to 10 arcminutes", q[0]["steep"], q[0]["all"], q[0]["flat"]))
q = [r for r in D if r["what"] != "dimmed remnants"]
print("   dimmed gas clouds: steep %d of %d" % (sum(int(r["steep"]) for r in q), sum(int(r["all"]) for r in q)))

print("4. The second measurement, without names")
N = read("nameless.csv"); p = {}
for what in ("candidate", "dimmed remnant", "dimmed gas cloud", "empty circle"):
    m = [r for r in N if r["what_it_was"] == what]; c = Counter(r["verdict"] for r in m); p[what] = c["steep"] / len(m)
    print("   %-17s %d: steep %d, flat %d, open or nothing %d" % (what, len(m), c["steep"], c["flat"], c["can't tell"] + c["nothing there"]))
print("   steep share, candidates over remnants: %.2f (agrees if at most 0.25)" % (p["candidate"] / p["dimmed remnant"]))
two = [r for r in M if r["nameless_verdict"] == "steep"]; seven = sorted(middle(r) for r in two if r["verdict"] != "steep")
print("   steep there:", ", ".join(r["name"] for r in two))
print("   steep there, can't tell here: %d, our middle slopes %.2f to %.2f" % (len(seven), seven[-1], seven[0]))
print("   steep in one and flat in the other: %d" % sum({r["verdict"], r["nameless_verdict"]} == {"steep", "flat"} for r in M))

print("5. Beside slopes that others published")
P = [r for r in A if r["published_slope"] and r["slope_first_fit"]]; diff = lambda r: middle(r) - float(r["published_slope"])
a = [diff(r) for r in P if float(r["published_slope"]) <= -0.2]; b = [diff(r) for r in P if float(r["published_slope"]) > -0.2]; c = [diff(r) for r in P if middle(r) <= -0.2]
print("   ours minus theirs, all %d: mean %+.2f" % (len(P), st.mean(map(diff, P))))
print("   published at -0.2 or steeper, %d: middle value %+.2f; the other %d: %+.2f; ours at -0.2 or steeper, %d: %+.2f" % (len(a), st.median(a), len(b), st.median(b), len(c), st.median(c)))
K = [r for r in P if float(r["published_slope"]) + float(r["published_error"]) <= -0.2]; k = [r for r in K if r["stands_out"] == "yes"]
print("   published clearly steep (at -0.2 or below even with their error): %d, steep / can't tell / flat with us = %s; %d stand out" % (len(K), count(K), len(k)))
by_size = {r["diameter_arcmin"]: int(r["steep"]) / int(r["all"]) for r in D if r["what"] == "dimmed remnants"}
e = [by_size["wider" if float(r["diameter_arcmin"]) > 10 else "up to 10"] for r in k]; none = math.prod(1 - x for x in e)
print("      steep ones expected among the %d, by the test with dimmed remnants of their size: %.1f; one or none in %.0f of 100 cases" % (len(k), sum(e), 100 * none * (1 + sum(x / (1 - x) for x in e))))
r = next(r for r in A if r["name"] == "G42.09-0.21")
print("   G42.1-0.2: Dokara and others 2026 -0.36 +- 0.08, ours %s to %s, with all errors %.2f to %.2f" % (r["slope_first_fit"], r["slope_second_fit"], -math.log(low(r)) / LN, -math.log(high(r)) / LN))

print("6. If all our slopes were too flat")
for s in (0.1, 0.2, 0.3):
    k = math.exp(s * LN)
    print("   by %.1f: steep %d, flat %d of %d" % (s, sum(low(r) * k > LIMIT for r in M), sum(high(r) * k < LIMIT for r in M), len(M)))
r = next(r for r in A if r["name"] == "G39.20+0.81")
print("7. G39.20+0.81: slope %s to %s, with all errors %.2f to %.2f" % (r["slope_first_fit"], r["slope_second_fit"], -math.log(low(r)) / LN, -math.log(high(r)) / LN))
r = next(r for r in A if r["name"] == "G039.038+00.748")
print("   G39.04+0.75, the whole nebula: slope %s to %s, height %s where %s is needed" % (r["slope_first_fit"], r["slope_second_fit"], r["height_over_ground"], r["height_needed"]))
