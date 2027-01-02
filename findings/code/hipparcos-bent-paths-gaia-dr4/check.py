#!/usr/bin/env python3
"""Recomputes every count in the entry from stars.csv and controls.csv and runs the DR4 orbits back to 1991 (numpy, some seconds)."""
import csv, math, pathlib, random
import numpy as np
H = pathlib.Path(__file__).parent
S = list(csv.DictReader(open(H / "stars.csv"))); C = list(csv.DictReader(open(H / "controls.csv")))
SIGNS = ("orbit", "bend", "velocity", "neighbour")
num = lambda s: float(s) if s else math.nan
for r in S + C:
    r["v"] = num(r["V"])
    r["tested"] = r["gaia_dr4"] != ""
    if not r["tested"]: r["status"] = "not tested"; continue
    r["sign"] = any(r[k] == "1" for k in SIGNS)
    r["status"] = "sign" if r["sign"] else "quiet" if num(r["ruwe"]) <= 1.4 else "poor fit"
    r["pm"] = num(r["pm_change_chi2"]) > 11.83                      # 3 errors, two directions
    r["other"] = r["pm"] or r["double_simbad"] == "1" or r["double_wds"] == "1"
by = {r["hip"]: r for r in C}
def share(rows, k="sign"): return sum(bool(r[k]) for r in rows), len(rows), 100 * sum(bool(r[k]) for r in rows) / max(1, len(rows))
NAME = {"G": "BENT", "X": "NOISY"}
T = {g: [r for r in S if r["list"] == g and r["tested"]] for g in "GX"}; K = {g: [r for r in C if r["list"] == g] for g in "GX"}
for g in "GX":
    t, k = T[g], K[g]
    print("==", NAME[g], "listed", sum(r["list"] == g for r in S), "tested", len(t), "controls", len(k))
    for n, d in (("list", t), ("controls", k)):
        print(" ", n, "sign %d of %d = %.1f%%" % share(d), {s: sum(r["status"] == s for r in d) for s in ("sign", "poor fit", "quiet")},
              {s: sum(r[s] == "1" for r in d) for s in SIGNS}, "without neighbours %d" % sum(any(r[x] == "1" for x in SIGNS[:3]) for r in d),
              "| DR3 solution %d" % sum(r["dr3_solution"] == "1" for r in d),
              "| motion changed %d of %d" % (sum(r["pm"] for r in d), sum(r["pm_change_chi2"] != "" for r in d)))
        q = [r for r in d if r["status"] == "quiet"]; m = [r for r in q if r["pm_change_chi2"]]
        print("    quiet: motion changed %d of %d; known or other sign of a double %d of %d; nothing anywhere %d" %
              (sum(r["pm"] for r in m), len(m), sum(r["other"] for r in q), len(q), sum(not r["other"] for r in m)))
    print("  sign and no DR3 solution", sum(r["sign"] and r["dr3_solution"] == "0" for r in t))
    print("  quiet share, list over controls: %.2f" % ((share([dict(q=r["status"] == "quiet") for r in t], "q")[2]) / share([dict(q=r["status"] == "quiet") for r in k], "q")[2]))
    P = [(r, by[r["second_control"]]) for r in t if r["second_control"]]
    rnd = random.Random(1)
    def excess(P, label):
        ids = sorted({b["hip"] for a, b in P}); e = []
        for _ in range(300):
            w = dict.fromkeys(ids, 0)
            for i in rnd.choices(ids, k=len(ids)): w[i] += 1
            n = sum(w[b["hip"]] for a, b in P)
            e.append(sum(a["sign"] for a, b in rnd.choices(P, k=len(P))) / len(P) - sum(w[b["hip"]] * b["sign"] for a, b in P) / max(1, n))
        m = sum(e) / len(e); sd = math.sqrt(sum((x - m) ** 2 for x in e) / len(e)); a = share([p[0] for p in P])[2]; b = share([p[1] for p in P])[2]
        print("  second matching %-12s pairs %4d  list %.1f  controls %.1f  excess %.1f +- %.1f" % (label, len(P), a, b, a - b, 100 * sd))
    excess(P, "all")
    for lo, hi in ((4, 6), (6, 8), (8, 10), (10, 14)): excess([p for p in P if lo <= p[0]["v"] < hi], "V %d-%d" % (lo, hi))
    for lo, hi in ((0, 5), (5, 7), (7, 1e9)):
        d = [r for r in t if lo <= num(r["size"]) < hi]; print("  size %s-%s:" % (lo, hi), "sign %d of %d = %.1f%%" % share(d), "quiet", sum(r["status"] == "quiet" for r in d))
b = [r for r in T["G"] + T["X"] if r["v"] < 4]; kb = [r for r in K["G"] + K["X"] if r["v"] < 4]
print("brighter than V 4: list %d of %d (%.0f%%)," % share(b), "controls %d of %d (%.0f%%)" % share(kb))
rows = []
for g, k, n in ((T["G"], 0, "bent path"), (T["X"], 0, "noisy"), (K["G"] + K["X"], 1, "ordinary stars")):
    for lo, hi in ((4, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 12)):
        d = [r for r in g if lo <= r["v"] < hi]; a, m, p = share(d)
        rows.append([n, round(sum(r["v"] for r in d) / m, 2), round(p, 1), round(100 * math.sqrt(p / 100 * (1 - p / 100) / m), 1), m])
old = list(csv.reader(open(H / "chart.csv")))[1:] if (H / "chart.csv").exists() else None
if old is None:
    with open(H / "chart.csv", "w", newline="") as f: csv.writer(f).writerows([["group", "V", "percent_with_sign", "error", "stars"]] + rows)
else: assert [[str(x) for x in r] for r in rows] == old, "chart.csv differs"
g = T["G"]; x = T["X"]
assert (len(g), sum(r["sign"] for r in g), len(x), sum(r["sign"] for r in x)) == (2604, 1464, 1528, 468)
print("all counts reproduced")

# the DR4 orbit of each bent-path star, run back to the years of Hipparcos, against the bend published in 1997
O = list(csv.DictReader(open(H / "orbits.csv"))); EPOCH = 2017.5; t = np.linspace(1989.85, 1993.21, 200); res = []
for r in O:
    P, eP, T0, eT, e, a, i, w, N, ox, oy = (float(r[k]) for k in ("period_d", "e_period", "t_periastron_d", "e_t_periastron", "eccentricity", "axis_mas",
                                            "inclination", "arg_periastron", "node", "hip_bend_ra", "hip_bend_dec"))
    i, w, N = np.radians([i, w, N]); M = (2 * np.pi * ((t - EPOCH) * 365.25 - T0) / P + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = np.cos(E) - e, math.sqrt(1 - e * e) * np.sin(E)
    dec = a * ((np.cos(w) * np.cos(N) - np.sin(w) * np.sin(N) * np.cos(i)) * x + (-np.sin(w) * np.cos(N) - np.cos(w) * np.sin(N) * np.cos(i)) * y)
    ra = a * ((np.cos(w) * np.sin(N) + np.sin(w) * np.cos(N) * np.cos(i)) * x + (-np.sin(w) * np.sin(N) + np.cos(w) * np.cos(N) * np.cos(i)) * y)
    n = 3 if int(r["hip_parameters"]) >= 9 else 2; px, py = (2 * np.polyfit(t - 1991.25, q, n)[-3] for q in (ra, dec))
    phase = math.hypot(eP / P * abs((1991.25 - EPOCH) * 365.25 / P), eT / P)
    res.append((P, phase, math.atan2(py, px), math.atan2(oy, ox), math.hypot(ox, oy) / math.hypot(px, py), math.hypot(ox, oy) / math.hypot(float(r["e_bend_ra"]), float(r["e_bend_dec"])) * math.sqrt(2)))
res = np.array(res); ang = lambda a, b: np.degrees(abs((a - b + np.pi) % (2 * np.pi) - np.pi)); d = ang(res[:, 2], res[:, 3])
use = (res[:, 1] < .1) & (res[:, 0] > 600); near = d < 45
print("== ORBITS RUN BACK: %d orbits, %d usable, %d within 45 degrees (%.1f%%), half within %.0f degrees, median size ratio %.2f" %
      (len(d), use.sum(), (near & use).sum(), 100 * near[use].mean(), np.median(d[use]), np.median(res[use, 4])))
rng = np.random.default_rng(1); print("   bends shuffled among these stars: %.1f%% +- %.1f" % tuple(100 * f([(ang(res[use, 2], rng.permutation(res[use, 3])) < 45).mean() for _ in range(1000)]) for f in (np.mean, np.std)))
for lo, hi in ((0, 600), (600, 1000), (1000, 1500), (1500, 2200), (2200, 1e6)):
    z = (res[:, 1] < .1) & (res[:, 0] > lo) & (res[:, 0] <= hi); print("   period %g to %g days: %d of %d within 45 degrees (%.0f%%)" % (lo, hi, near[z].sum(), z.sum(), 100 * near[z].mean()))
for lo, hi in ((0, 4), (4, 7), (7, 99)):
    z = use & (res[:, 5] >= lo) & (res[:, 5] < hi); print("   bend of %g to %g errors: %d of %d (%.0f%%)" % (lo, hi, near[z].sum(), z.sum(), 100 * near[z].mean()))
assert (int(use.sum()), int((near & use).sum())) == (878, 757)
q = list(csv.DictReader(open(H / "no_sign.csv"))); want = {r["hip"] for r in T["G"] + T["X"] if r["status"] == "quiet" and r["pm_change_chi2"] and not r["other"]}
assert {r["hip"] for r in q} == want; print("no_sign.csv:", sum(r["list"] == "bent path" for r in q), "bent,", sum(r["list"] == "noisy" for r in q), "noisy")
