"""Recounts the numbers of the Letter from the tables in this folder. Needs scipy. Usage: python3 counts.py"""
import csv, os
from scipy.stats import fisher_exact

here = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(here, f), encoding="utf-8")))
new = read("second-sample-and-real-orbits.csv"); kep = read("kepler-triples.csv")
first = read("first-sample-claims.csv"); fr = read("first-sample-real-orbits.csv"); old = read("old-positions-test.csv")
pairs = [r for r in new if r["group"] == "new pair"]; real = [r for r in new if r["group"].startswith("real")]; shared = [r for r in new if r["group"].startswith("shared")]
still = {"p": lambda r: r["no_wobble"] == "yes" or (r["wobble_seen"] == "no" and r["no_wobble"] == ""), "k": lambda r: r["motion_seen"] == "no"}
def n(rows, kind="p"): return sum(map(still[kind], rows)), len(rows)
def p(a, b): return "%.1e" % fisher_exact([[a[0], a[1] - a[0]], [b[0], b[1] - b[0]]], "greater")[1]
def show(name, a, r, k): print(f"{name:46s} {a[0]:3d} of {a[1]:3d} | real orbits {r[0]} of {r[1]}, p {p(a, r)} | Kepler {k[0]} of {k[1]}, p {p(a, k)}")
on = lambda rows, col: [r for r in rows if r[col] == "yes"]
yr = lambda r: float(r["cycle_or_orbit_yr"]); long3 = lambda rows: [r for r in rows if float(r["orbit_yr"]) > 3]
inr = [r for r in real if r["group"] == "real orbit, in range"]; laps = lambda rows: [r for r in rows if r["lap_count"] == "PASS" and r["name"] != "ET Leo"]
c1, k1 = on(pairs, "counted_first_choice"), on(kep, "counted_first_choice")
print("FIRST CHOICE OF STARS"); R, K = n(on(inr, "counted_first_choice")), n(k1, "k")
show("new pairs", n(c1), R, K); show("without RZ Tau", n([r for r in c1 if r["name"] != "RZ Tau"]), R, K); show("cycle counts passed, without ET Leo", n(laps(c1)), R, K)
show("without RZ Tau, ET Leo, VZ Psc", n([r for r in c1 if r["name"] not in ("RZ Tau", "ET Leo", "VZ Psc")]), R, K)
print("shared with the first sample", n(on(shared, "counted_first_choice")))
for a, b in ((5.5, 20), (20, 60)): print(f"cycles {a}-{b} yr", n([r for r in c1 if a < yr(r) <= b]), "real", n([r for r in on(inr, "counted_first_choice") if a < yr(r) <= b]))
print("half size", n(on(pairs, "counted_first_choice_half_size")), "real", n(on(real, "counted_first_choice_half_size")))
def stars(col, kind, without=()):                         # one line per star: its first counted solution
    seen = {}
    for r in first:
        if r[col] == "yes" and r["pair_type"] == kind and r["name"] not in without: seen.setdefault(r["name"], r)
    return sum(r["motion_by_our_test"] == "False" and r["openorbit_entry"] in ("", "no") for r in seen.values()), len(seen)
for t in ("contact", "other"): show(f"first sample, {t} pairs", stars("counted_first_choice", t), (sum(r["motion"] == "False" for r in fr if r["in_range"] == "yes"), sum(r["in_range"] == "yes" for r in fr)), K); print("   first counted with the listed third light:", stars("counted_first_choice_listed_light", t))
print("SECOND CHOICE OF STARS"); c2, k2, r2 = on(pairs, "counted_second_choice"), on(kep, "counted_second_choice"), on(real, "counted_second_choice"); R, K = n(r2), n(k2, "k")
show("new pairs", n(c2), R, K); show("cycle counts passed, without ET Leo", n(laps(c2)), R, K); show("against Kepler over 3 yr", n(c2), R, n(long3(k2), "k"))
for a, b in ((5.5, 20), (20, 60)): print(f"cycles {a}-{b} yr", n([r for r in c2 if a < yr(r) <= b]), "real", n([r for r in r2 if a < yr(r) <= b]))
fr2 = [r for r in fr if r["counted_second_choice"] == "yes"]; rr = (sum(r["motion"] == "False" for r in fr2), len(fr2))
show("first sample, contact pairs", stars("counted_second_choice", "contact"), rr, K); show("first sample, other pairs", stars("counted_second_choice", "other"), rr, K); show("first sample, against Kepler over 3 yr", stars("counted_second_choice", "contact"), rr, n(long3(k2), "k"))
h, hk, hr = on(pairs, "counted_second_choice_half_size"), on(kep, "counted_second_choice_half_size"), on(real, "counted_second_choice_half_size")
print("   first counted with the listed third light: contact", stars("counted_second_choice_listed_light", "contact"), "other", stars("counted_second_choice_listed_light", "other"))
show("half size", n(h), n(hr), n(hk, "k")); show("half size, against Kepler over 3 yr", n(h), n(hr), n(long3(hk), "k")); show("half size, counts passed, Kepler over 3 yr", n(laps(h)), n(hr), n(long3(hk), "k"))
print("FIRST SAMPLE AND THE SURVEY'S CYCLE COUNTS"); lap = {r["gaia_dr4_source_id"]: r["lap_count"] for r in new if r["lap_count"]}
print("misses of the first choice that are in the survey:", sorted({(r["name"], lap[r["gaia_dr4_source_id"]]) for r in first if r["counted_first_choice"] == "yes" and r["pair_type"] == "contact" and r["no_motion"] == "yes" and r["gaia_dr4_source_id"] in lap}))
show("first choice without BS Cas", stars("counted_first_choice", "contact", ("BS Cas",)), (0, sum(r["in_range"] == "yes" for r in fr)), n(k1, "k")); show("second choice without BS Cas", stars("counted_second_choice", "contact", ("BS Cas",)), rr, n(k2, "k"))
print("STRICT COUNT, ALL STARS CUT ALIKE")
for size in ("full", "half"):
    c = f"strict_{size}_size"; four = ("ET Leo", "VZ Psc", "V1848 Ori", "EK Com"); r = n([x for x in real if x[c] == "yes"])
    show(size + " size", n(on(pairs, c)), r, n(on(kep, c), "k")); show(size + ", against Kepler over 3 yr", n(on(pairs, c)), r, n(long3(on(kep, c)), "k"))
    show(size + ", without the four, Kepler over 3 yr", n([x for x in on(pairs, c) if x["name"] not in four]), r, n(long3(on(kep, c)), "k"))
print("OLD POSITIONS"); s = lambda g, m=0: [float(r["score"]) for r in old if r["group"] == g and float(r["cycle_or_orbit_yr"]) > m]
print("pairs without motion %d, score %.1f; over 20 yr %d, %.1f; real orbits %d, over 20 yr %d, %.1f" % (len(s("pair without motion")), sum(s("pair without motion")), len(s("pair without motion", 20)), sum(s("pair without motion", 20)), len(s("real orbit")), len(s("real orbit", 20)), sum(s("real orbit", 20))))
print("COUNTS BESIDE THE TABLE (first choice of stars)"); R, K = n(on(inr, "counted_first_choice")), n(k1, "k"); moved = len(c1) - n(c1)[0]
for size in ("full", "half"): k = sum(r[f"smallest_orbit_seen_{size}_size"] == "yes" for r in c1); show(f"smallest orbit, misses only, {size} size", (k, k + moved), R, K)
tw = [r for r in c1 if float(r["cycles_covered"]) >= 2]; print("cycle covered at least twice", n(tw))
fit = [r for r in c1 if not still["p"](r) and r["fitted_size_over_timing_size"]]; print("pairs that move %d, fitted size within a factor of two %d" % (moved, sum(0.5 <= float(r["fitted_size_over_timing_size"]) <= 2 for r in fit)))
print("neighbours flagged as moving %d of %d" % (sum(int(r["neighbours_flagged"] or 0) for r in c1), sum(int(r["neighbours_tested"] or 0) for r in c1)))
one = {}
for r in first:
    if r["counted_first_choice_listed_light"] == "yes": one.setdefault(r["name"], r)   # this count was made with the earlier list only
seen = sum(r["motion_by_our_test"] == "True" or r["openorbit_entry"] not in ("", "no") for r in one.values())
for c, t in (("strict_both_sizes", "first sample, strict at both sizes"), ("strict_both_sizes_phase_free", "first sample, strict, phase left free")): k = sum(r[c] == "yes" for r in one.values()); print(t, (k, k + seen), "against Kepler 9 of 66 p", p((k, k + seen), K))
u = [r for r in fr if r["in_range"] == "yes"]; print("first sample's real orbits in range", (sum(r["motion"] == "False" for r in u), len(u)))
print("SECOND CHOICE WITH 20000 PLANTED ORBITS, FOUR LATER TESTS (section 3.4)"); J = read("counts-with-20000-orbits.csv"); size = lambda r, m="M0": float(r["expected_mas_" + m]) / float(r["size_caught_99_mas"])
def kept(group, m="M0", f=lambda r: True):               # one line per star
    k = list({r["gaia_dr4_source_id"]: r for r in J if r["group"] == group and r["share_" + m] and float(r["share_" + m]) >= 0.99 and f(r)}.values()); return sum(r["no_motion"] == "yes" for r in k), len(k)
for m, t in (("M0", "the letter's orbits"), ("E", "eccentric"), ("P", "phase of the cycle"), ("M", "pair masses"), ("ALL", "these three together"), ("ALLT", "very eccentric, phase, masses"), ("D", "dark third star"), ("B", "double third star")):
    show(t, kept("pairs", m), kept("real", m), kept("kepler", m if m in "DB" else "M0"))
y = lambda r: float(r["orbit_yr"]); low = sorted(size(r) for r in J if r["group"] == "real" and float(r["share_M0"] or 0) >= 0.99 and y(r) <= 20); print("size ratios of the lowest real orbits up to 20 yr", ["%.2f" % x for x in low[:3]])
a, b = (kept(g, "M0", lambda r: y(r) <= 20 and size(r) >= low[2]) for g in ("pairs", "real")); print("range that real orbits test: pairs", a, "(15 pairs were asked for) real", b, "p", p(a, b))
k3 = kept("kepler", "M0", lambda r: y(r) > 3); print("Kepler triples over 3 yr", k3, "p", p(kept("pairs"), k3))
for line in (0.98, 0.9925): g = lambda s, f=lambda r: True: (lambda k: (sum(r["no_motion"] == "yes" for r in k), len(k)))(list({r["gaia_dr4_source_id"]: r for r in J if r["group"] == s and float(r["share_M0"] or 0) >= line and f(r)}.values())); print("line at %.2f per cent: p against Kepler triples over 3 yr" % (100 * line), p(g("pairs"), g("kepler", lambda r: y(r) > 3)))
s = [size(r) for r in {r["gaia_dr4_source_id"]: r for r in J if r["group"] == "pairs"}.values() if float(r["share_M0"]) >= 0.99 and r["no_motion"] == "yes"]; print("pairs without motion below the range %d, below every real orbit %d; real orbits up to 20 yr %d, below the range %d" % (sum(x < low[2] for x in s), sum(x < low[0] for x in s), len(low), sum(x < low[2] for x in low)))
f = lambda lo, hi: lambda r: y(r) <= 20 and lo <= size(r) < hi; print("inside that range, size ratio 10 or more: pairs", kept("pairs", "M0", f(10, 1e9)), "real", kept("real", "M0", f(10, 1e9)), "; below 10: pairs", kept("pairs", "M0", f(low[2], 10)), "real", kept("real", "M0", f(low[2], 10)))
N = [r for r in read("new-real-orbits.csv") if r["list"] == "inside" and r["M0"] == "yes"]; print("new real orbits counted %d, without motion %d" % (len(N), sum(r["motion"] == "no" for r in N)))
I = [r for r in read("orbits-planted-in-neighbours.csv") if r["neighbour_moves_by_itself"] == "no"]; print("quiet neighbours %d, share seen at the detectable size %.1f, at 1.5 times it %.1f per cent" % (len(I), 100 * sum(float(r["share_seen_at_ratio_1.0"]) for r in I) / len(I), 100 * sum(float(r["share_seen_at_ratio_1.5"]) for r in I) / len(I)))
