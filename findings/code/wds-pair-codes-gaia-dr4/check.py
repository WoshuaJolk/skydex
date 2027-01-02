#!/usr/bin/env python3
"""Recompute every number in the entry from pairs.csv and field_stars.csv (standard library only, offline, a few seconds)."""
import collections, csv, math, pathlib

HERE = pathlib.Path(__file__).parent
num = lambda x: float(x) if x not in ("", None) else float("nan")
read = lambda n: list(csv.DictReader(open(HERE / n, encoding="utf-8")))
YES, NO = "VTZ", "USY"          # codes for physical and non-physical pairs


def star(r, p):
    """parallax, motion and their errors: DR4 errors times RUWE where above 1, plus a floor"""
    k, g = max(1.0, num(r[p + "ruwe"])), num(r[p + "g"])
    fp, fm = (0.06, 0.10) if g < 6.5 else (0.03, 0.05) if g < 8 else (0.02, 0.03)
    return (num(r[p + "parallax"]), num(r[p + "pmra"]), num(r[p + "pmdec"]), math.hypot(k * num(r[p + "parallax_error"]), fp),
            math.hypot(k * max(num(r[p + "pmra_error"]), num(r[p + "pmdec_error"])), fm))


def judge(r):
    (w1, x1, y1, e1, s1), (w2, x2, y2, e2, s2) = star(r, "a_"), star(r, "b_")
    r["ox"] = ((num(r["b_ra"]) - num(r["a_ra"]) + 180) % 360 - 180) * 3600 * math.cos(math.radians(num(r["a_dec"])))
    r["oy"] = (num(r["b_dec"]) - num(r["a_dec"])) * 3600
    sep, d, sd, k = math.hypot(r["ox"], r["oy"]), abs(w2 - w1), math.hypot(e1, e2), 4.74 / w1
    r["mx"], r["my"], dv, sv = x2 - x1, y2 - y1, k * math.hypot(x2 - x1, y2 - y1), k * math.hypot(s1, s2)
    limit = 2 + 42.1 * math.sqrt(1.5 * num(r["mass"]) / (1000 * sep / w1))
    far, fast = d > 5 * sd and d > 0.05 * w1, dv > limit + 5 + 3 * sv
    r.update(w1=w1, w2=w2, dv=dv, far=far, fast=fast, au=1000 * sep / w1, slow=dv < limit + 3 * sv,
             clean=num(r["a_ruwe"]) <= 1.4 and num(r["b_ruwe"]) <= 1.4,
             verdict="shares" if d < 3 * sd and dv < limit + 3 * sv else "does not" if far or fast else "unclear")
    return r


def century(r):
    """motion of star B past star A from the first WDS measure to Gaia (mas/yr), angle moved to the axes of 2000"""
    t, ra, de = num(r["first_year"]), math.radians(num(r["a_ra"])), math.radians(num(r["a_dec"]))
    a = math.radians(num(r["first_angle"]) + 0.0056 * (2000 - t) * math.sin(ra) / math.cos(de))
    T, s = 2017.5 - t, num(r["first_separation"])
    return 1000 * (r["ox"] - s * math.sin(a)) / T, 1000 * (r["oy"] - s * math.cos(a)) / T, 1000 * (0.5 + 0.01 * s) / T


P = [judge(r) for r in read("pairs.csv")]
F = [judge(r) for r in read("field_stars.csv")]
T, O = [r for r in P if r["set"] == "list"], [r for r in P if r["set"] == "orbit"]
tab = lambda x: dict(collections.Counter(r["verdict"] for r in x))
print("orbits", len(O), tab(O), "clean", tab([r for r in O if r["clean"]]))
print("field", len(F), tab(F), "share %.1f%%" % (100 * sum(r["verdict"] == "shares" for r in F) / len(F)))
print("tested", len(T), "clean", sum(r["clean"] for r in T))
for what, sel in (("all", lambda r: True), ("clean", lambda r: r["clean"])):
    for c in YES + NO:
        x = [r for r in T if r["code"] == c and sel(r)]
        print(what, c, len(x), tab(x))
C = [r for r in T if r["clean"]]
bad = [r for r in C if r["code"] in YES and r["verdict"] == "does not"]
good = [r for r in C if r["code"] in NO and r["verdict"] == "shares"]
near = [r for r in good if r["w1"] >= 2]
DOUBT = {"BPM 553", "AG  224"}   # differ in distance only and move alike: kept out of the count
ALL27, bad = bad, [r for r in bad if r["discoverer"] not in DOUBT]
print("called physical, do not share", len(ALL27), "| two doubtful ones set aside:", len(bad), "| by distance", sum(r["far"] for r in bad), "| motion too fast", sum(r["fast"] for r in bad), "| distance only", [(r["discoverer"], r["components"]) for r in ALL27 if r["far"] and r["slow"]])
print("called non-physical, share", len(good), "within 500 pc", len(near), collections.Counter(r["code"] for r in near), "largest relative parallax difference %.3f" % max(abs(r["w2"] - r["w1"]) / r["w1"] for r in near), "widest %.0f au" % max(r["au"] for r in near))
# chance among the non-physical codes under the rule as written: local share of field stars that pass, smoothed with ten stars at the overall rate
f0, loc = sum(r["verdict"] == "shares" for r in F) / len(F), collections.defaultdict(list)
for r in F:
    loc[r["pair_second_star"]].append(r["verdict"] == "shares")
fl = lambda r: (sum(loc[r["b_source_id"]]) + 10 * f0) / (len(loc[r["b_source_id"]]) + 10)
miss = [fl(r) for r in C if r["code"] in NO and r["verdict"] != "shares"]
print("chance sharers, rule as written: %.1f of %d | one overall rate: %.1f" % (sum(f / (1 - f) for f in miss), len(good), len(miss) * f0 / (1 - f0)))
one = {(r["a_source_id"], r["b_source_id"]): r["verdict"] == "shares" for r in F}
hosts = collections.Counter(a for (a, b), v in one.items() if v)
print("field, each couple once: %d of %d share; beyond 500 pc the four first stars with most: %d of these" % (sum(one.values()), len(one), sum(n for a, n in hosts.most_common(4))))
for lo, hi in ((0, 2), (2, 1e9), (1.25, 1e9), (4, 1e9)):
    x = [r for r in F if lo <= r["w1"] < hi]; f = sum(r["verdict"] == "shares" for r in x) / len(x)
    y = [r for r in C if r["code"] in NO and lo <= r["w1"] < hi]; n = sum(r["verdict"] != "shares" for r in y)
    print("parallax %g to %g: field %d, sharing %d (%.1f%%); non-physical pairs %d, sharing %d, expected by chance %.1f" % (lo, hi, len(x), round(f * len(x)), 100 * f, len(y), len(y) - n, n * f / (1 - f)))
print("straight path computed", tab([r for r in T if r["code"] == "U" and r["straight_path"] == "1"]))
n = collections.Counter()
for r in bad:
    x, y, e = century(r)
    n["seen moving apart (over 3 errors)" if math.hypot(x, y) > 3 * e else "too slow or too short", "as DR4 says" if math.hypot(x - r["mx"], y - r["my"]) < 3 * e else "not as DR4 says"] += 1
print("old measures of the", len(bad), dict(n))
for name, x in (("do not share", bad), ("share within 500 pc", near)):
    y = [abs(num(r["a_rv"]) - num(r["b_rv"])) for r in x if r["a_rv"] and r["b_rv"]]
    print("radial velocities,", name, "both known", len(y), "within 5 km/s", sum(v < 5 for v in y), "over 10", sum(v > 10 for v in y))
for name, x in (("do not share", bad), ("share within 500 pc", near)):
    print(name, "| Kervella", sum(r["kervella_2022"] == "listed" for r in x), "| multiple star catalogue", sum(bool(r["multiple_star_catalogue_2023"]) for r in x), "| El-Badry cuts met", sum(r["el_badry_2021_cuts_on_dr3"] == "meets cuts" for r in x),
          "| in none", sum(not r["kervella_2022"] and not r["multiple_star_catalogue_2023"] and r["el_badry_2021_cuts_on_dr3"] != "meets cuts" for r in x))
for r in sorted(bad, key=lambda r: "VTZ".index(r["code"])) + near:
    print(r["code"], r["wds"], r["discoverer"], r["components"], "%.1f\" %.2f %.2f mas (DR3 %s %s) %.1f km/s %.0f au" % (math.hypot(r["ox"], r["oy"]), r["w1"], r["w2"], r["a_dr3_parallax"][:5], r["b_dr3_parallax"][:5], r["dv"], r["au"]), "motion" if r["fast"] else "", "distance" if r["far"] else "")
with open(HERE / "chart.csv", "w", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(["wds", "discoverer", "components", "parallax_first_star", "parallax_second_star", "outcome"])
    for x, lab in ((bad, "listed physical, not together"), ([r for r in O if r["clean"]], "with a computed orbit (control)")):
        for r in x: w.writerow([r["wds"], r["discoverer"], r["components"], "%.3f" % r["w1"], "%.3f" % r["w2"], lab])
