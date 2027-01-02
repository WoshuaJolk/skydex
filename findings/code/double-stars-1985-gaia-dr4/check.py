#!/usr/bin/env python3
"""Recompute every number in the entry from pairs.csv, field_stars.csv and orbit_pairs.csv (numpy only, a few seconds)."""
import collections, csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent


def num(x, default=np.nan):
    return float(x) if x not in ("", None) else default


def read(name):
    return list(csv.DictReader(open(HERE / name)))


def star(r, p):
    """parallax, motion and their errors (DR4 errors times RUWE where that is above 1, plus a floor)"""
    k = max(1.0, num(r[p + "ruwe"], 1.0))
    bright = num(r[p + "g"]) < 8
    return dict(plx=num(r[p + "parallax"]), pm=np.array([num(r[p + "pmra"]), num(r[p + "pmdec"])]),
                e_plx=np.hypot(k * num(r[p + "parallax_error"]), 0.03 if bright else 0.02),
                e_pm=np.hypot(k * max(num(r[p + "pmra_error"]), num(r[p + "pmdec_error"])), 0.05 if bright else 0.03))


def compare(r, mass):
    a, b = star(r, "p_"), star(r, "c_")
    dec = np.radians(num(r["p_dec"]))
    sep = 3600 * np.hypot((num(r["c_ra"]) - num(r["p_ra"])) * np.cos(dec), num(r["c_dec"]) - num(r["p_dec"]))
    o = dict(sep=sep, au=1000 * sep / a["plx"], plx=a["plx"], plx2=b["plx"])
    d, sd = abs(a["plx"] - b["plx"]), np.hypot(a["e_plx"], b["e_plx"])
    k = 4.74 / a["plx"]
    o["dv"], sv = k * np.hypot(*(a["pm"] - b["pm"])), k * np.hypot(a["e_pm"], b["e_pm"])
    limit = 2 + 42.1 * np.sqrt(1.5 * mass / o["au"])       # 2 km/s plus escape speed
    o["distance_differs"] = d > 5 * sd and d > 0.05 * a["plx"]
    o["verdict"] = ("unusable" if not a["plx"] > 3 * a["e_plx"] else "shares" if d < 3 * sd and o["dv"] < limit + 3 * sv
                    else "does not" if o["distance_differs"] or o["dv"] > limit + 5 + 3 * sv else "unclear")
    o["single"] = r.get("primary_data", "Gaia DR4") == "Gaia DR4" and all(r[p + "ruwe"] and num(r[p + "ruwe"]) < 1.4 for p in ("p_", "c_"))
    o["good_errors"] = 3 * sd <= 0.3 and 3 * sv <= 5
    return o


LABEL = {"PH": "physical", "OPT": "optical", "?": "undecided"}
pairs = read("pairs.csv")
T = []
for r in pairs:
    r["label"] = LABEL[r["label_1985"].split()[0].rstrip("?") or "?"]
    if r["tested"] == "1":
        r.update(compare(r, num(r["mass_primary_1985"], 5.0)))
        T.append(r)
print("listed companions", len(pairs), collections.Counter(r["label"] for r in pairs), "primaries", len({r["hd"] for r in pairs}))
print("tested", len(T), collections.Counter(r["label"] for r in T), "Hipparcos used for", sum(r["primary_data"] != "Gaia DR4" for r in T))


def table(rows, what):
    c = collections.Counter((r["label"], r["verdict"]) for r in rows)
    print(what, {lab: [c[lab, v] for v in ("shares", "does not", "unclear")] for lab in LABEL.values()})


table(T, "ALL [shares, does not, unclear]")
table([r for r in T if r["single"]], "DR4 RUWE below 1.4 for both stars")
for lab in ("physical", "optical"):
    x = [r for r in T if r["label"] == lab and r["verdict"] == "shares" and not r["single"]]
    c = collections.Counter(compare(dict(r, p_ruwe="1", c_ruwe="1"), num(r["mass_primary_1985"], 5.0))["verdict"] for r in x)
    print("sharing pairs outside that subset,", lab, len(x), "without the RUWE factor on errors:", dict(c))
for w in ("CP", "PP", "LO", "none"):
    print("1992 class", w, dict(collections.Counter((r["label"], r["verdict"]) for r in T if r["class_1992"] == w)))
for lo, hi in ((0, 10), (10, 20), (20, 40), (40, 999)):
    table([r for r in T if lo <= r["sep"] < hi], "separation %d to %d arcsec" % (lo, hi))
for lab in ("physical", "optical"):
    x = [r for r in T if r["label"] == lab and r["verdict"] == "does not"]
    print(lab, "do not share: distance differs", sum(r["distance_differs"] for r in x), "motion only", sum(not r["distance_differs"] for r in x))
    print("  ", ", ".join("HD %s %s (%.2f, %.2f mas, %.0f km/s)" % (r["hd"], r["companion"], r["plx"], r["plx2"], r["dv"]) for r in x) if lab == "physical" else "")
    for v in ("shares", "does not"):
        print("  ", v, "1985 question mark:", sum("?" in r["label_1985"] for r in T if r["label"] == lab and r["verdict"] == v),
              " in Kervella 2022:", collections.Counter(r["kervella_2022"] or "no" for r in T if r["label"] == lab and r["verdict"] == v))
s = [r for r in T if r["label"] == "optical" and r["verdict"] == "shares"]
print("optical, shares:", ", ".join("HD %s %s (%.2f, %.2f)" % (r["hd"], r["companion"], r["plx"], r["plx2"]) for r in s))
print("median separation of these (au)", round(np.median([r["au"] for r in s])), "under 10,000 au", sum(r["au"] < 10000 for r in s))
print("undecided:", ", ".join("HD %s %s %s" % (r["hd"], r["companion"], r["verdict"]) for r in T if r["label"] == "undecided"))
for c in "12345678":
    x = [r for r in T if r["label"] == "optical" and c in r["label_1985"]]
    only = [r for r in x if r["label_1985"].split()[-1] == c]
    print("1985 criterion", c, collections.Counter(r["verdict"] for r in x), " alone:", collections.Counter(r["verdict"] for r in only))

F = [dict(r, **compare(r, num(r["mass_primary_1985"], 5.0))) for r in read("field_stars.csv")]
c = collections.Counter(r["verdict"] for r in F)
print("FIELD STARS", len(F), c, "share %.1f%%" % (100 * c["shares"] / len(F)))
# Chance: each pair is unrelated with probability u (fitted), and an unrelated star then shares at the rate f seen among
# the similar stars 30 to 290 arcsec from the same primary, smoothed with the overall rate as three extra stars.
# A related companion is taken to share with 95 per cent.
n = {lab: sum(int(r["of_these_tested"]) for r in T if r["label"] == lab) for lab in ("physical", "optical")}
k = {lab: sum(int(r["of_these_sharing"]) for r in T if r["label"] == lab) for lab in n}
rate = sum(k.values()) / sum(n.values())
print("similar stars near the tested pairs", n, "sharing", k, "overall %.3f" % rate)
for lab in n:
    x = [r for r in T if r["label"] == lab and r["verdict"] != "unclear"]
    f = np.array([(int(r["of_these_sharing"]) + 3 * rate) / (int(r["of_these_tested"]) + 3) for r in x])
    v, u = np.array([r["verdict"] == "shares" for r in x]), 0.5
    for _ in range(500):
        p = np.where(v, u * f / (u * f + (1 - u) * .95), u * (1 - f) / (u * (1 - f) + (1 - u) * .05))
        u = p.mean()
    print("chance sharers expected, %s: %.1f of %d (unrelated share of the list %.2f)" % (lab, p[v].sum(), v.sum(), u))
    print("   most likely:", ", ".join("HD %s %s %.2f" % (r["hd"], r["companion"], q) for q, r in sorted(zip(p, x), key=lambda t: -t[0]) if r["verdict"] == "shares" and q > 0.1))
O = [dict(r, **compare(r, 2.0)) for r in read("orbit_pairs.csv") if r["p_parallax"] and r["c_parallax"]]
O = [r for r in O if r["plx"] > 0]
for r in O:       # testable by the errors: as for the list, with the distance from DR4
    a, b = star(r, "p_"), star(r, "c_")
    r["testable"] = 3 * np.hypot(a["e_plx"], b["e_plx"]) <= max(0.3, 0.25 * a["plx"]) and 3 * 4.74 / a["plx"] * np.hypot(a["e_pm"], b["e_pm"]) <= 5
x = [r for r in O if r["testable"] and r["verdict"] != "unusable"]
print("PAIRS WITH ORBITS testable", len(x), collections.Counter(r["verdict"] for r in x))

# would an unrelated field star have passed the 1985 brightness test? Main sequence in Gaia colours, approximate.
COL = [-.3, 0, .2, .4, .6, .82, 1., 1.2, 1.4, 1.8, 2.5]
MAG = [-1, 1.2, 2., 2.9, 3.7, 4.7, 5.6, 6.5, 7.2, 8.2, 9.5]
n = k = 0
for r in F:
    if r["verdict"] == "does not" and r["c_bp_rp"] and r["distance_1985_pc"]:
        e = max(0.0, num(r["reddening_by"], 0.0))
        m = num(r["c_g"]) - 5 * np.log10(num(r["distance_1985_pc"]) / 10) - 3.7 * e
        n += 1
        k += -2.5 < m - np.interp(num(r["c_bp_rp"]) - 1.8 * e, COL, MAG) < 0.5
print("unrelated field stars that pass the brightness test", k, "of", n, "(%.0f%%)" % (100 * k / n))

with open(HERE / "chart.csv", "w", newline="") as h:
    w = csv.writer(h, lineterminator="\n")
    w.writerow(["hd", "companion", "separation_au", "speed_difference_kms", "outcome"])
    for r in T:
        if r["label"] != "undecided" and r["verdict"] != "unclear":
            w.writerow([r["hd"], r["companion"], round(r["au"]), "%.3f" % r["dv"],
                        "called %s, %s" % (r["label"], "shares" if r["verdict"] == "shares" else "does not share")])
