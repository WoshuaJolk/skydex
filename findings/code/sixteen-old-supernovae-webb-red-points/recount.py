"""Counts the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, no network."""
import csv, math, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))
num = lambda text: float(text) if text else float("nan")
ALL = read("places.csv")
P = [r for r in ALL if r["in_the_count"] == "yes"]
red = [r["name"] for r in P if r["word"] == "red"]

def tail(k, n, q):
    """Chance of k or fewer among n when each has the chance q"""
    return sum(math.comb(n, i) * q**i * (1 - q) ** (n - i) for i in range(k + 1))

def solve(true_below):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if true_below(m) else (a, m)
    return a

upper = lambda k, n, t=0.025: solve(lambda q: tail(k, n, q) > t)
lower = lambda k, n: 0.0 if k == 0 else solve(lambda q: 1 - tail(k - 1, n, q) < 0.025)

print("1. The count")
years = [num(r["years_after"]) for r in P]
print("   %d places, %.1f to %.1f years after the explosion" % (len(P), min(years), max(years)))
print("   words:", dict(Counter(r["word"] for r in P)), "; red:", ", ".join(red))
print("   %d of %d is %.0f to %.0f in 100 (95%% range)" % (len(red), len(P), 100 * lower(len(red), len(P)), 100 * upper(len(red), len(P))))
seen = [r for r in P if num(r["found_if_like_sn_2009hd"]) >= 80]
print("   a light like SN 2009hd's would be found in 8 of 10 cases at %d places; none is that bright: 0 to %.0f in 100" % (len(seen), 100 * upper(0, len(seen))))
print("   a light as faint as SN 2013ej's:", {r["name"]: int(r["found_if_like_sn_2013ej"]) for r in P if num(r["found_if_like_sn_2013ej"]) > 0})
hydrogen = [r for r in P if "hydrogen" in r["kind"]]
young = [r for r in P if num(r["years_after"]) <= 10.5]
is_red = lambda rows: sum(r["word"] == "red" for r in rows)
print("   with hydrogen %d of %d; the others %d of %d" % (is_red(hydrogen), len(hydrogen), len(red) - is_red(hydrogen), len(P) - len(hydrogen)))
print("   up to 10 years %d of %d; older %d of %d" % (is_red(young), len(young), len(red) - is_red(young), len(P) - len(young)))
ej = next(r for r in P if r["name"] == "SN 2013ej")
print("   SN 2009hd (5.4 microjansky at 3.6 microns, 11.3 megaparsecs) over SN 2013ej: %.0f times" % (5.4 * 11.3**2 / (num(ej["F360M_ujy"]) * num(ej["distance_mpc"]) ** 2)))

print("2. Luck and clusters")
q = [num(r["luck_in_100"]) / 100 for r in P]
none = math.prod(1 - x for x in q)
one = sum(x / (1 - x) for x in q) * none
print("   red points by luck: one or more %.1f in 100, two or more %.0f in 100,000" % (100 * (1 - none), 1e5 * (1 - none - one)))
k = sum(int(r["bright_points_red"]) for r in P); n = sum(int(r["bright_points_looked_at"]) for r in P); p = upper(k, n, 0.05)
print("   bright points of Hubble's pictures with a red point: %d of %d, up to %.1f in 100; then two or more among 16 in %.0f of 100 cases (limit 1)" % (k, n, 100 * p, 100 * (1 - tail(1, len(P), p))))

print("3. The light of SN 2013ej")
ROWS = read("sn-2013ej.csv")
L = {(r["filter"], r["date"]): (num(r["light_ujy"]), num(r["error_ujy"])) for r in ROWS}
SHIFT = {(r["filter"], r["date"]): num(r["ordinary_points_against_july"] or "1") for r in ROWS}  # ordinary points, January over July
SCALE = {"July 2022": 0.523 / 0.577, "January 2023": 0.537 / 0.594}  # our scale for this ratio against Webb's own star lists
for day in SCALE:
    a, ea = L["F115W", day]; b, eb = L["F150W", day]
    ratio = a / b / SHIFT["F115W", day] * SHIFT["F150W", day]
    rel = math.hypot(ea / a, eb / b); rel_all = math.hypot(rel, 0.10, 0.04)  # steady points scatter by 10 and 4 in 100 between the visits
    print("   1.15 over 1.5 microns, %s: %.2f, put right %.1f; error %.0f in 100 from the pictures alone, %.0f in 100 (%.1f) with the scatter between visits" % (day, ratio, ratio * SCALE[day], 100 * rel, 100 * rel_all, ratio * SCALE[day] * rel_all))
    print("      above the hottest star (1.69) by %.1f times this error, put right %.1f" % (math.log(ratio / 1.692) / rel_all, math.log(ratio * SCALE[day] / 1.692) / rel_all))
    n, en = L["F187N", day]; w, ew = L["F200W", day]
    extra = a / 1.1 - 1.69 * b; most = n - w + 1.64 * math.hypot(en, ew)
    width = lambda v: min(1, 0.024 / (1.874 * v / 2.998e5))
    lines = [extra * 0.2055 / 1.154**2 / (most * 0.024 / 1.874**2) * width(v) for v in (5000, 18000)]
    print("      narrow 1.87 over wide 2.0 microns: %.2f; so the line is at least %.0f (gas at 5,000 km/s) or %.0f (18,000 km/s) times as strong as hydrogen's there" % (n / w, *lines))
long_ones = ("F277W", "F335M", "F444W")
change = [math.log(L[f, "January 2023"][0] / L[f, "July 2022"][0] / SHIFT[f, "January 2023"]) for f in long_ones]
print("   longer light, January over July, against ordinary points:", " ".join("%+.0f" % (100 * (math.exp(c) - 1)) for c in change), "in 100 (limit 8 for the three together)")
b = L["F150W", "January 2023"][0]
print("   a bare Wolf-Rayet star with this light at 1.5 microns: at least %.1f microjansky at 0.53 microns, behind 0.2 magnitudes of dust; Hubble saw %.2f before the explosion" % (b * (1.501 / 0.531) ** 0.6 * 10**-0.08, L["F555W", "before the explosion"][0]))
lines = 280 / 2 + 930 + 194 + 110 / 2
print("   the strongest Wolf-Rayet star in the table of Crowther and others 2006: %.1f to %.1f" % tuple((1 + lines / 2690) / (1 + 113 / 3370) * z for z in (1.30, 1.692)))

print("4. The measurements without names")
N = read("nameless-places.csv")
for what in ("planted red point", "planted star", "empty place near it", "place of the supernova"):
    m = [r for r in N if r["what_it_was"] == what]
    print("   %-23s %d, called red: %d" % (what, len(m), sum(r["word"] == "red" for r in m)))
m = [r for r in N if r["our_word"]]
print("   same word as ours at %d of %d places" % (sum(r["word"] == r["our_word"] for r in m), len(m)))

def line_light(a, ea, b, eb):
    b = max(b, 2 * eb)
    return math.log(a / b / 1.692) > 2 * math.hypot(ea / a, eb / b, 0.10, 0.04)

G = read("nameless-line.csv")
for s in ("1", "1, own widths", "2"):
    back = planted = 0; called = {}; ours = []
    for r in (r for r in G if r["set"] == s):
        a, ea, b, eb = (num(r[c]) for c in ("f115w_ujy", "f115w_error", "f150w_ujy", "f150w_error"))
        ratio, error = a / b, a / b * math.hypot(ea / a, eb / b)
        called.setdefault(r["what_it_was"], []).append(line_light(a, ea, b, eb))
        if r["planted_ratio"]:
            planted += 1; back += abs(ratio - num(r["planted_ratio"])) <= max(0.2 * num(r["planted_ratio"]), 2 * error)
        if r["what_it_was"] == "SN 2013ej":
            ours.append("%s %.2f +- %.2f" % (r["visit"], ratio, error))
    print("   set %s: planted ratios back %d of %d; called line light:" % (s, back, planted), ", ".join("%s %d of %d" % (k, sum(v), len(v)) for k, v in called.items()))
    print("      SN 2013ej:", "; ".join(sorted(ours, reverse=True)))
