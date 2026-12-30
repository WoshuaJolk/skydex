#!/usr/bin/env python3
"""verify.py: recomputes the numbers of the entry from the tables beside it. Standard library only, a few seconds. Exit 1 on any mismatch."""
import csv, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n), newline="")))
bad = 0
def check(what, got, want, tol=0):
    global bad
    ok = abs(got - want) <= tol if isinstance(want, (int, float)) else got == want
    bad += not ok; print(("ok   " if ok else "FAIL ") + f"{what}: {got if not isinstance(got, float) else round(got, 4)}" + ("" if ok else f"  (entry says {want})"))
def logpmf(j, n, p): return math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log1p(-p)
def bisect(f, lo, hi, n=80):                        # root of a function that rises through zero
    for _ in range(n):
        m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return (lo + hi) / 2
def tail(r, n, p): return sum(math.exp(logpmf(j, n, p)) for j in range(r, n + 1))          # P(X >= r)
def lower(r, n, a): return bisect(lambda p: tail(r, n, p) - a, 1e-9, 1 - 1e-9)             # exact lower bound of a share
def upper(r, n, a): return bisect(lambda p: a - (1 - tail(r + 1, n, p)), 1e-9, 1 - 1e-9) if r < n else 1.0
def interval(r, n): return 100 * lower(r, n, 0.025), 100 * upper(r, n, 0.025)

S, P, L = rd("sample.csv"), rd("planted_eclipses.csv"), rd("listed_stars.csv"); tot = lambda c: sum(int(r[c]) for r in S)
check("stars with 30 or more usable points", tot("searched_30_or_more_points"), 139895); check("stars covered by the limit", tot("covered_by_limit"), 114587)

lo, hi = interval(17, 9388); check("false alarms, percent", 100 * 17 / 9388, 0.18, 0.005); check("  95% from", lo, 0.11, 0.005); check("  95% to", hi, 0.29, 0.005)
check("crossings expected at 0.1%", 126946 * 0.001, 127, 0.5); check("crossings expected at the measured rate", 126946 * 17 / 9388, 230, 0.5)

Q = [r for r in P if 0.3 <= float(r["depth_g_mag"])]; f = lambda R: (sum(int(r["found"]) for r in R), len(R))
check("planted eclipses", len(P), 3200); check("0.3 to 3 mag: found, planted", f(Q), (1113, 2196)); check("  percent", 100 * f(Q)[0] / f(Q)[1], 51, 0.5)
for t, w in (("below 18.5", 65), ("18.5 to 19", 61), ("19 to 19.5", 53), ("19.5 to 20", 41)):
    k, n = f([r for r in Q if r["brightness_G"] == t]); check(f"  G {t}, percent ({k} of {n})", 100 * k / n, w, 0.5); s = next(r for r in S if r["brightness_G"] == t); check("    same in sample.csv", (int(s["planted_found"]), int(s["planted_0p3_to_3_mag"])), (k, n)); check("    lower bound used", lower(k, n, 0.0125 / 4), float(s["recovery_lower_bound"]), 1e-5)
check("longest planted eclipse, share of its period", max(float(r["length_min"]) / 60 / float(r["period_h"]) for r in P), 0.15, 0.001)

def limit(k):
    pr = [(int(s["covered_by_limit"]), lower(int(s["planted_found"]), int(s["planted_0p3_to_3_mag"]), 0.0125 / 4)) for s in S]
    def cdf(x):
        p = [1.0] + [0.0] * k
        for n, e in pr:
            q = [math.exp(logpmf(j, n, x * e)) for j in range(k + 1)]; p = [sum(p[i] * q[j - i] for i in range(j + 1)) for j in range(k + 1)]
        return sum(p)
    return bisect(lambda x: 0.0125 - cdf(x), 1e-6, 0.02, 40)
K = sum(r["counted_in_limit"] == "yes" for r in L); u = limit(K); N = tot("covered_by_limit")
check("stars counted in the limit", K, 146); check("limit, percent", 100 * u, 0.34, 0.005); check("limit with 63 known systems, percent", 100 * (u * N + 63) / (N + 63), 0.39, 0.005); check("fewer than one star in 250", (u * N + 63) / (N + 63) < 1 / 250, True)
c = next(r for r in rd("limit_by_kind.csv") if r["eclipse"] == "1.5-3 mag, 2-4.5 min"); check("limit for the shortest, deepest eclipses, percent", float(c["limit_percent"]), 1.8, 0.05)

T = rd("twenty_known_eclipsers.csv"); ok = lambda R: sum("RECOVERED" == r["result"].upper() for r in R); fresh = [r for r in T if r["looked_at_before_in_ztf"] == "no"]
check("known systems kept apart: found, all", (ok(T), len(T)), (10, 20)); check("  without two studied before", (ok(fresh), len(fresh)), (9, 18))
C = rd("catalogue_check.csv"); check("catalogue systems: all, same period, main list, second list only", tuple([len(C)] + [sum(int(r[c]) for r in C) for c in ("same_period", "main_list", "second_list_only")]), (88, 80, 46, 8))
check("  periods agree to 0.1%", sum(abs(float(r["our_period_h"]) / float(r["catalogue_period_h"]) - 1) < 1e-3 for r in C), 80)

W = {"known eclipser": (83, 13), "new eclipser": (0, 1), "known variable of another kind": (23, 19), "periodic, no eclipse": (3, 14), "fades for weeks": (2, 0), "detector artefact": (6, 0), "unresolved": (94, 49)}
for s, w in W.items(): check(f"listed stars, {s}", tuple(sum(r["status"] == s and r["list"] == l for r in L) for l in ("main", "second only")), w)
check("listed stars, all", tuple(sum(r["list"] == l for r in L) for l in ("main", "second only")), (211, 96)); check("  each star once", len({r["gaia_dr3_id"] for r in L}), 307)
m = [r for r in L if r["list"] == "main" and r["status"] == "unresolved"]; check("unresolved: single nights or periods near a day, more than half", sum(r["detail"].startswith(("dips on one night", "period close")) for r in m) > len(m) / 2, True)
X = [r for r in L if r["kept_apart_sample"] == "yes"]; Y = [r for r in L if r["other_ordinary_sample"] == "yes"]; kn = lambda R, s: sum(r["status"] == s for r in R)
check("kept-apart stars above the line, known eclipsing among them", (len(X), kn(X, "known eclipser")), (17, 4)); check("  percent without them", 100 * (17 - 4) / (9388 - 4), 0.14, 0.005)
check("other ordinary stars above the line: all, known eclipsing, known variable, left", (len(Y), kn(Y, "known eclipser"), kn(Y, "known variable of another kind"), len(Y) - kn(Y, "known eclipser") - kn(Y, "known variable of another kind")), (156, 42, 22, 92))
check("unresolved on the main list: not confirmed, not testable, not tested", tuple(sum(r["second_survey"] == s for r in m) for s in ("tested, not confirmed", "not testable", "not tested")), (11, 13, 70)); check("stars that could enter the lists", 139895 - 1517 - 305, 138073)
check("shortest planted eclipse is longer than 1.4 minutes", min(float(r["length_min"]) for r in P) > 1.4, True)
check("every listed star is above its line", all(float(r["score"]) >= float(r["line"]) for r in L), True)

V = rd("second_survey_tests.csv"); n = lambda res, *w: sum(r["result"] == res and (not w or r["what_it_is"] in w) for r in V); KN = ("known eclipser", "in the public ZTF catalogue of eclipsing white dwarfs")
check("second-survey tests: all, confirmed, not confirmed, not testable", (len(V), n("confirmed"), n("tested, not confirmed"), n("not testable")), (135, 51, 58, 26))
check("known eclipsing systems: confirmed, not confirmed", (n("confirmed", *KN), n("tested, not confirmed", *KN)), (42, 8)); check("smooth variables and new systems confirmed", (n("confirmed", "smooth variable, not an eclipse"), n("confirmed", "new")), (8, 1))
A = [r for r in V if r["result"] == "confirmed" and "ATLAS" in r["confirmed_by"] and r["what_it_is"] in KN + ("new",)]; check("eclipsing systems confirmed by ATLAS: all, known", (len(A), sum(r["what_it_is"] in KN for r in A)), (41, 40))
check("  of them on the two lists", sum(r["on_list"] != "" for r in A), 30); check("tested stars on the two lists; confirmed below both lines", (sum(r["on_list"] != "" for r in V), sum(r["result"] == "confirmed" and r["on_list"] == "" for r in V)), (78, 18)); check("  confirmed stars with the same period in the full search", sum(r["same_period_in_search"] == "1" for r in V if r["result"] == "confirmed"), 51)
check("confirmed by the general rule, only by the rule for short dips", (sum(r["rule"] == "general" for r in V), sorted(r["name"] for r in V if r["rule"] == "short dips")), (49, ["WDJ082809.64+393621.99", "WDJ083605.04+225818.10"])); check("  their dips last at most 3 minutes", max(float(r["dip_min"]) for r in V if r["rule"] == "short dips") <= 3, True)
AT = [r for r in V if r["result"] == "confirmed" and "ATLAS" in r["confirmed_by"]]; own = [r for r in AT if r["atlas_own_photometry"] != "no data"]; check("confirmed by ATLAS images; with ATLAS's own photometry; confirmed there too", (len(AT), len(own), sum(r["atlas_own_photometry"] == "confirmed" for r in own)), (42, 34, 32)); check("stars without a result in ATLAS's own photometry", sum(r["atlas_own_photometry"] == "no data" for r in V), 12)
check("eclipsing systems confirmed by ATLAS images: with ATLAS's own photometry, confirmed there too", (sum(r["atlas_own_photometry"] != "no data" for r in A), sum(r["atlas_own_photometry"] == "confirmed" for r in A)), (33, 32)); check("  general rule in our images, only short dips in ATLAS's own photometry", [r["name"] for r in A if r["rule"] == "general" and r["atlas_own_rule"] == "short dips"], ["WDJ135057.39+255554.50"])
check("main list: kept-apart stars counted in the limit, stars not counted, known systems among those", (sum(r["counted_in_limit"] == "yes" for r in X), sum(r["list"] == "main" and r["counted_in_limit"] == "no" for r in L), sum(r["list"] == "main" and r["set_aside_known_eclipser"] == "yes" for r in L)), (17, 65, 36))
new = next(r for r in V if r["what_it_is"] == "new"); check("the new system in ATLAS's own photometry", new["atlas_own_photometry"], "no data"); check("the new system", (new["name"], new["gaia_dr3_id"]), ("WDJ083605.04+225818.10", "666075283592407040")); check("  period, minutes", 60 * float(new["period_h"]), 66.64, 0.005)

D = [r for r in rd("wdj1350p0522_near_dip.csv") if abs(float(r["minutes_from_predicted_centre"])) <= 3.63]; d = lambda b: [float(r["fainter_by_mag"]) for r in D if r["filter"] in b]
check("WDJ1350+0522, r and i in the dip: faintest, least faint", (round(max(d("ri")), 1), round(min(d("ri")), 1)), (0.4, 0.1)); check("  g in the dip stays within 0.06 mag", max(abs(x) for x in d("g")) < 0.06, True); check("  red exposures in the dip with a poor fit of a star's shape (above 2.5)", (sum(float(r["fit_chi"]) > 2.5 for r in D if r["filter"] in "ri"), len(d("ri"))), (5, 7)); check("  period, hours", float(next(r for r in V if r["name"] == "WDJ135024.28+052252.36")["period_h"]), 7.306, 0.0005)
Z = rd("detector_column_test.csv"); check("two listed stars: faint exposures on the detector columns 330 to 335", [(int(r["faint_by_more_than_0p25_mag"]), int(r["exposures"])) for r in Z if r["where"].endswith("330 to 335")], [(40, 180), (18, 93)])
for s, w in (("WDJ183418.10+223432.42", (25, 25, 6, 110)), ("WDJ080345.75+074422.09", (16, 17, 6, 184))):
    R = [(331.2 <= float(r["column"]) <= 333.2, float(r["fainter_by_mag"]) > 0.12) for r in rd("detector_column_nights.csv") if r["name"] == s]; check(f"{s}, best night: faint and all exposures on columns 331.2 to 333.2, then elsewhere", (sum(a and b for a, b in R), sum(a for a, b in R), sum(b and not a for a, b in R), sum(not a for a, b in R)), w)
print("ALL OK" if not bad else f"{bad} MISMATCHES"); sys.exit(bool(bad))
