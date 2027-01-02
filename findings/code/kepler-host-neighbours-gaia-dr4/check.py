#!/usr/bin/env python3
"""Recompute every number in the entry from the three tables beside this file (numpy only, a few seconds)."""
import collections, csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
read = lambda n: list(csv.DictReader(open(HERE / n)))
num = lambda x: float(x) if x else np.nan


def star(r, p):
    k = max(1.0, num(r[p + "ruwe"])) if r[p + "ruwe"] else 1.0
    e = [max(floor, k * num(r[p + n])) for n, floor in (("parallax_error", .02), ("pmra_error", .03), ("pmdec_error", .03))]
    return num(r[p + "parallax"]), np.array([num(r[p + "pmra"]), num(r[p + "pmdec"])]), np.array(e)


def compare(r):
    (pa, ma, ea), (pb, mb, eb) = star(r, "h_"), star(r, "c_")
    e = np.hypot(ea, eb)
    sep = 3600 * np.hypot((num(r["c_ra"]) - num(r["h_ra"])) * np.cos(np.radians(num(r["h_dec"]))), num(r["c_dec"]) - num(r["h_dec"]))
    o = dict(r, pa=pa, pb=pb, ep=e[0], sep=sep, au=1000 * sep / pa)
    o["dv"], sv = 4.74 / pa * np.hypot(*(ma - mb)), 4.74 / pa * max(e[1:])
    o["limit"] = 2 + 42.1 * np.sqrt(2.5 / o["au"])            # km/s: 2 plus the escape speed for 2.5 solar masses
    o["far"] = abs(pa - pb) > 5 * e[0] and abs(pa - pb) > .05 * pa
    o["fast"] = o["dv"] > o["limit"] + 5 + 3 * sv
    usable = "true" not in (r["h_flag"].lower(), r["c_flag"].lower()) and 3 * e[0] < .6 and 3 * max(e[1:]) < 1.5 and pa > 3 * ea[0]
    o["verdict"] = ("not testable" if not usable else "shares" if abs(pa - pb) < 3 * e[0] and o["dv"] < o["limit"] + 3 * sv
                    else "does not" if o["far"] or o["fast"] else "unclear")
    o["clean"] = all(r[p + "ruwe"] and num(r[p + "ruwe"]) < 1.4 for p in ("h_", "c_"))
    return o


count = lambda rows, k="verdict": dict(collections.Counter(r[k] for r in rows))
P = read("pairs.csv")
print("companions", len(P), "systems", len({r["koi"] for r in P}), count(P, "label"), count(P, "status"))
T = [compare(r) for r in P if r["status"] == "tested"]
T = [r for r in T if r["verdict"] != "not testable"]
print("tested", len(T), "hosts", len({r["h_source_id"] for r in T}), count(T, "label"))
for lab in ("bound", "unbound", "uncertain", "conflict"):
    x = [r for r in T if r["label"] == lab]
    print("%-10s" % lab, count(x), " RUWE under 1.4 for both:", count([r for r in x if r["clean"]]),
          " under 1 arcsec:", count([r for r in x if r["sep"] < 1]), " 1 to 2:", count([r for r in x if 1 <= r["sep"] < 2]), " over 2:", count([r for r in x if r["sep"] >= 2]))
for p in ("hirsch_2017", "atkinson_2017", "ziegler_2018"):
    print(p, {lab: count([r for r in T if r[p] == lab]) for lab in ("bound", "unbound", "uncertain")})
for lab, v in (("bound", "does not"), ("unbound", "shares")):
    x = [r for r in T if r["label"] == lab and r["verdict"] == v]
    print("called", lab + ",", v, len(x), "| companion parallax already in DR3:", sum(r["companion_parallax_in_dr3"] == "1" for r in x), "| motion over the limit:", sum(r["fast"] for r in x),
          "| slowest %.1f, fastest %.1f km/s" % (min(r["dv"] for r in x), max(r["dv"] for r in x)))
    for r in x:
        print("   KOI-%s %s %.2f arcsec, %.0f au, parallax %.2f and %.2f +- %.2f mas, %.1f km/s (limit %.1f)" % (r["koi"], r["planet_host"], r["sep"], r["au"], r["pa"], r["pb"], r["ep"], r["dv"], r["limit"]))
seen = lambda r: (r["skydex_2026_12_22"] != "", r["michel_mugrauer_2024"] == "1", r["meets_el_badry_2021_cuts"] == "1")
for name, x in (("all tested", T), ("unbound, shares", [r for r in T if (r["label"], r["verdict"]) == ("unbound", "shares")]), ("bound, does not", [r for r in T if (r["label"], r["verdict"]) == ("bound", "does not")])):
    print("IN EARLIER GAIA LISTS", name, len(x), "| Skydex 2026-12-22, Michel 2024, El-Badry cuts:", [sum(c) for c in zip(*map(seen, x))], "| any:", sum(any(seen(r)) for r in x),
          "| Skydex says:", dict(collections.Counter(r["skydex_2026_12_22"] for r in x)), "| in none:", [r["koi"] for r in x if not any(seen(r))] if len(x) < 30 else "")
F = [compare(r) for r in read("field_stars.csv")]
c = count(F)
print("FIELD STARS", len(F), c, "share %.1f%%" % (100 * c["shares"] / len(F)))
f = c["shares"] / len(F)
for lab in ("bound", "unbound"):      # unrelated pairs that share by chance = unrelated pairs seen to differ * f / (1 - f)
    n = sum(r["label"] == lab and r["verdict"] == "does not" for r in T)
    print("sharing by chance, expected among those called", lab, "%.1f" % (n * f / (1 - f)))
W = [r for r in map(compare, read("equal_pairs.csv")) if r["verdict"] != "not testable"]
print("EQUAL PAIRS", len(W), count(W))
x = [r for r in W if r["verdict"] == "does not"]
print("   failing on parallax alone:", sum(not r["fast"] for r in x), " failing on motion: %d, slowest %.0f km/s" % (sum(r["fast"] for r in x), min(r["dv"] for r in x if r["fast"])))
with open(HERE / "chart.csv", "w", newline="") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(["koi", "separation_au", "speed_difference_kms", "outcome"])
    for r in T:
        if r["label"] in ("bound", "unbound") and r["verdict"] != "unclear":
            w.writerow([r["koi"], round(r["au"]), "%.3f" % r["dv"], "called %s, %s" % (r["label"], "shares" if r["verdict"] == "shares" else "does not share")])
