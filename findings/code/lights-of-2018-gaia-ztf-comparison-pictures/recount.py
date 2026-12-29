"""Counts the numbers of the entry again from the tables here. Plain Python, no packages, a few seconds.
python3 recount.py                    everything
python3 recount.py 194.40 35.61       is there one of the 298 lights within 10 arcseconds of this place (degrees)?"""
import csv, math, os, random, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def tail(k, n, p):
    """chance of at most k hits in n tries"""
    if p <= 0: return 1.0
    if p >= 1: return 0.0 if k < n else 1.0
    return min(1.0, math.fsum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(k + 1)))

def solve(f):
    """the place between 0 and 1 where f falls through zero"""
    a, b = 0.0, 1.0
    for _ in range(50):
        m = (a + b) / 2
        if f(m) > 0: a = m
        else: b = m
    return a

def share(k, n):
    """k of n in parts of 100, with the range that holds in 95 of 100 cases (Clopper and Pearson)"""
    low = 0.0 if k == 0 else solve(lambda p: tail(k - 1, n, p) - 0.975)
    high = 1.0 if k == n else solve(lambda p: tail(k, n, p) - 0.025)
    return f"{k} of {n} = {100 * k / n:.0f} in 100 ({100 * low:.0f} to {100 * high:.0f})"

lights, others, controls, look = (read(n + ".csv") for n in ("lights-298", "other-places", "controls", "nameless-look"))

if len(sys.argv) == 3:
    a, d = float(sys.argv[1]), float(sys.argv[2])
    far = lambda r: 3600 * math.hypot(((float(r["ra_deg"]) - a + 180) % 360 - 180) * math.cos(math.radians(d)), float(r["dec_deg"]) - d)
    hit = [r for r in lights if far(r) <= 10]
    for r in hit: print(f"{far(r):.1f} arcseconds away:", ", ".join(f"{k} {v}" for k, v in r.items() if v))
    if not hit: print("None of the 298 lights. That doesn't mean that nothing shone there.")
    sys.exit()

NONE = "none of the lists asked"
in_l = [r for r in lights if r["lang_grade"]]; in_w = [r for r in lights if "Wasserbaech" in r["listed_in"]]; in_m = [r for r in lights if "Meneguzzo" in r["listed_in"]]
new = [r for r in lights if r["listed_in"] == NONE]
only_lang = lambda r: r["listed_in"] in ("Lang", "Lang + name service")      # in no other list; Lang had them named on 28 December 2026
first = [r for r in lights if r["listed_in"] == NONE or only_lang(r)]      # what we called "none of the lists asked" before we knew Lang's list
older = [r for r in lights if "Meneguzzo" not in r["listed_in"] and "variable" not in r["listed_in"]]      # the plan's own count: Lang's and Wasserbaech's tables, and what they name, weren't known yet
print("THE LIGHTS")
print("places in no list of 22 December 2026 where Gaia lists a source:", len(lights) + sum(r["group"] == "not reported" for r in others))
print("  a light came and went at the time of the comparison picture:", len(lights), "| other answers:", dict(Counter(r["what_gaia_saw"] for r in others if r["group"] == "not reported")))
print("  in Lang's tables:", len(in_l), dict(Counter(r["lang_grade"] for r in in_l)), "| in no other list", sum(map(only_lang, lights)), "| named on 28 December 2026", sum("name service" in r["listed_in"] for r in in_l), "| also in Wasserbaech's", sum(r in in_w for r in in_l), "| also in Meneguzzo's", sum(r in in_m for r in in_l))
print("     Lang's tables use a sighting by Gaia at", sum(r["lang_gaia"] == "yes" for r in in_l), "of them")
print("  in neither Lang's nor Wasserbaech's tables:", sum(r not in in_l and r not in in_w for r in lights))
print("  in Wasserbaech's table:", len(in_w), "(in no other list", str(sum(r["listed_in"] == "Wasserbaech" for r in lights)) + ")", "| in Meneguzzo's list:", len(in_m), "| in both:", sum(r in in_m for r in in_w), "| variable star index:", sum("variable" in r["listed_in"] for r in lights))
print("  in all combinations:", dict(Counter(r["listed_in"] for r in lights).most_common()))
print("  in none of the lists asked:", len(new), "| before we knew Lang's list:", len(first), "| as the plan counted, before we knew Lang's and Wasserbaech's tables:", len(older))
one = lambda R: sum(r["gaia_days_seen"] == "1" for r in R)
print("  of the", len(new), ": seen by Gaia on one day", one(new), "| on two or more", len(new) - one(new), "| long comparison picture", sum(r["long_comparison"] == "yes" for r in new), "(of all 298:", str(sum(r["long_comparison"] == "yes" for r in lights)) + ")")

print("     one look only", sum(r["gaia_looks_seen"] == "1" for r in new), "| two or more days and no caution", sum(r["gaia_days_seen"] != "1" and not r["caution"] for r in new), "| SIMBAD has something within 10 arcseconds:", dict(Counter(r["simbad_nearest"].split("(")[-1].split(",")[0] for r in new if "(" in r["simbad_nearest"])))
print("  year of Gaia's brightest day, all 298:", dict(Counter(r["gaia_brightest_day"][:4] for r in lights)))

print("\nTHE RULE, RUN AGAIN on the days in gaia-days-298.csv and gaia-days-other.csv")
def spells(t):
    """how many separate days: gaps of more than a day"""
    t = sorted(t); return sum(1 for i, x in enumerate(t) if i == 0 or x - t[i - 1] > 1)
def rule(r):
    seen = [(float(a), float(b or 99)) for a, b in (x.split(":") for x in r["seen"].split())]; empty = [float(x) for x in r["empty"].split()]
    if not seen: return "no measurements"
    days = [a for a, _ in seen]; best = min(seen, key=lambda x: x[1])[0]
    if max(days) - min(days) > 400: return "more than 400 days"
    if spells([x for x in empty if x < min(days) - 1]) < 3: return "too few looks before"
    if spells([x for x in empty if x > max(days) + 1]) < 3: return "too few looks after"
    return "then" if float(r["comparison_first_mjd"]) - 120 <= best <= float(r["comparison_last_mjd"]) + 60 else "other time"
listed = {r["gaia_dr4_source_id"]: r.get("what_gaia_saw", "then") for r in lights + others}; again = read("gaia-days-298.csv") + read("gaia-days-other.csv")
print("  the same answer as in the tables:", sum(rule(r) == listed[r["gaia_dr4_source_id"]] for r in again), "of", len(again))
def away(r):
    """days from the photos of the comparison picture to the nearest sighting"""
    a, b = float(r["comparison_first_mjd"]), float(r["comparison_last_mjd"]); return min(max(a - t, t - b, 0) for t in (float(x.split(":")[0]) for x in r["seen"].split()))
for t, R in ((f"the {len(new)}", new), ("the reported ones", [r for r in others if r["group"] == "reported" and r["what_gaia_saw"] == "then"])):
    n = {r["gaia_dr4_source_id"] for r in R}; d = [away(r) for r in again if r["gaia_dr4_source_id"] in n]; print(f"  {t}: no sighting between first and last photo at", sum(x > 0 for x in d), "of", len(d), f"| farthest {int(max(d))} days")

print("\nTHE SEARCHES COMPARED: what Gaia saw at the places of Lang and of Wasserbaech where it lists a source")
for who, column, grades in (("Lang", "lang_grade", ("list", "less certain", "filed as stars")), ("Wasserbaech", "wasserbaech_grade", ("clear", "weaker", "known"))):
    for g in grades:
        k = sum(r[column] == g for r in lights); print(f"  {who}, {g}:", share(k, k + sum(r[column] == g for r in others)), "at the right time")

print("\nHOW MANY STOOD IN NO OLDER LIST, among lights that Gaia saw at the right time")
reported = [r for r in others if r["group"] == "reported" and r["what_gaia_saw"] == "then"]
BINS = (("19 or brighter", 0, 19.0001), ("19 to 20", 19.0001, 20), ("fainter than 20", 20, 99), ("all", 0, 99))
def rows(column, full=True, unlisted=lambda r: r["listed_in"] == NONE):
    for t, a, b in BINS:
        box = lambda R: [r for r in R if a <= float(r[column]) < b]
        L, R = box(lights), box(reported); n = len(L) + len(R); before = len(R) + sum("variable" in r["listed_in"] or "Myers" in r["listed_in"] for r in L); none = sum(map(unlisted, L))
        print(f"  {t}: {n} lights, {len(L)} of the {len(lights)} and {len(R)} of the {len(reported)} reported ones | in a list before December 2026 {before} | first listed in December 2026 {n - before - none} | in none {none}")
        if not full: continue
        print("     in no list before December 2026:", share(n - before, n), "| in none of the lists asked:", share(none, n))
        p = len(box(older)); print("     the way the plan counts:", share(p, p + len(R)))
print(" by the light missing in ZTF's later pictures (missing_mag):"); rows("missing_mag")
print(" the same before we knew Lang's list:"); rows("missing_mag", False, lambda r: r in first)
print(" the wrong table before the first correction of 29 December 2026, by ZTF's star list (comparison_mag):"); rows("comparison_mag", False, lambda r: r in first)
def middle(x): x = sorted(x); n = len(x); return (x[(n - 1) // 2] + x[n // 2]) / 2
print(" how much fainter the missing light is than the listed one, in magnitudes:")
for t, a, b in (("no galaxy within 10 arcseconds", 99, 100), ("a galaxy within 2", 0, 2), ("at 2 to 4", 2, 4), ("at 4 to 10", 4, 99), ("all", 0, 100)):
    x = [float(r["missing_mag"]) - float(r["comparison_mag"]) for r in lights if a <= float(r["galaxy_arcsec"] or 99) < b]; print(f"  {t}: {len(x)} lights, middle {middle(x):.2f}, from {min(x):.2f} to {max(x):.2f}, more than 0.5 at {sum(v > .5 for v in x)}")

print("\nGALAXIES WITHIN 10 ARCSECONDS")
rng = random.Random(5); draw = lambda x: sum(rng.choices(x, k=len(x))) / len(x)
def sides(R): return [int(r[s] == "galaxy") for r in R for s in ("beside_north", "beside_east") if r[s] in ("galaxy", "none")]
K = [r for r in controls if r["used_for"].startswith("galaxies")]; k, km = [int(bool(r["galaxy_arcsec"])) for r in K], sides(K)
print("  known supernovae:", share(sum(k), len(k)), "| places 1 arcminute beside them:", share(sum(km), len(km)))
for t, R in ((f"the {len(older)}", older), (f"the {len(first)} before we knew Lang's list", first), (f"the {len(new)}", new)):
    h, m = [int(bool(r["galaxy_arcsec"])) for r in R], sides(R); ds, qs = [], []
    for _ in range(10000):
        d = draw(h) - draw(m); ds.append(d); qs.append(d / (draw(k) - draw(km)))
    ds.sort(); qs.sort(); d = sum(h) / len(h) - sum(m) / len(m)
    print(f"  {t}:", share(sum(h), len(h)), "| 1 arcminute beside them:", share(sum(m), len(m)))
    print(f"     difference {100 * d:.0f} in 100 ({100 * ds[250]:.0f} to {100 * ds[9749]:.0f}) | share that stands beside galaxies as known supernovae do: {100 * d / (sum(k) / len(k) - sum(km) / len(km)):.0f} in 100 ({100 * qs[250]:.0f} to {100 * qs[9749]:.0f}); the ends come from a lottery and can differ by a point")

print("\nTESTS OF THE RULE")
for t in ("rule on known supernovae", "rule on restless stars"):
    R = [r for r in controls if r["used_for"] == t]; print(f"  {t}:", sum(r["what_gaia_saw"] == "then" for r in R), "of", len(R), "at the right time |", dict(Counter(r["what_gaia_saw"] for r in R)))
print("  could the time fit by accident?")
for t, T, X in (("the 298", lights, [r for r in others if r["group"] == "not reported"]), ("the reported ones", reported, [r for r in others if r["group"] == "reported"])):
    T = [r for r in T if r["long_comparison"] == "no"]; X = [r for r in X if r["what_gaia_saw"] == "other time" and r["long_comparison"] == "no"]
    c = [float(r["share_of_days_in_window"]) for r in T + X]; mean = sum(x / (1 - x) for x in c) / len(c)
    low, high = 0.0, 100.0      # upper end of the range for the count of lights at another time (Poisson)
    for _ in range(60):
        m = (low + high) / 2
        if math.exp(-m) * math.fsum(m ** i / math.factorial(i) for i in range(len(X) + 1)) > 0.025: low = m
        else: high = m
    print(f"     {t}: {len(T)} at the right time, {len(X)} at another time (long comparison pictures left out): at most {low * mean:.1f} accidents; the mark was a tenth, {len(T) / 10:.1f}")
print("  look without names:")
for t in dict.fromkeys(r["was"] for r in sorted(look, key=lambda r: r["was"])):
    R = [r for r in look if r["was"] == t]; print(f"     {t}:", dict(Counter(r["answer"] for r in R)), "| brightest day agrees:", sum(r["brightest_day_agrees"] == "yes" for r in R))
