"""Checks the numbers of the entry against the tables of this folder, and dates the ten plates again with a second, simpler fit of stars.csv. Needs numpy. No download."""
import csv, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); read = lambda n: list(csv.DictReader(open(os.path.join(os.environ.get("OUT", HERE), n), newline=""))); bad = 0


def check(what, got, want, tol=0.):
    global bad; ok = got == want if isinstance(want, (str, tuple, list)) else abs(got - want) <= tol; bad += not ok; print("ok " if ok else "NO ", what, got, "" if ok else "expected %s" % (want,))


B, W, S, R, A, C = read("printed.csv"), read("wrong_dates.csv"), read("stars.csv"), read("plates_roeser.csv"), read("plates_ac2000_north.csv") + read("plates_ac2000_south.csv"), read("controls.csv")
f = lambda r, k: float(r[k]); big = lambda r: abs(f(r, "true_minus_listed_years")) >= 5 * f(r, "error")
check("wrong plates", len(W), 10); check("wrong in AC 2000.2", sum(r["ac2000_is"] == "wrong" for r in W), 5); check("wrong in Roeser's files", sum(r["roeser_is"] == "wrong" for r in W), 7); check("in both", sum(r["roeser_is"] == r["ac2000_is"] == "wrong" for r in W), 2)
check("plates tested one by one", len(R), 6227); check("of them wrong", sum(map(big, R)), 7); check("typical error", round(float(np.median([f(r, "error") for r in R])), 1), .8, .001)
check("plates of AC 2000.2 tested", len(A), 16957); check("of them wrong, with 100 stars or more", sum(big(r) and int(r["stars"]) >= 100 for r in A), 3); check("left out, with fewer stars", sum(big(r) and int(r["stars"]) < 100 for r in A), 2); check("typical error", round(float(np.median([f(r, "error") for r in A])), 1), 1.6, .001)
for r in C: print("   ", *r.values())
check("control, zones -2 to +31: plates beyond 4 times their uncertainty", int(C[1]["over_4_sigma"]), 0); check("control, AC 2000.2: beyond 4, beyond 5, largest with 100 stars", (int(C[3]["over_4_sigma"]), int(C[3]["over_5_sigma"]), float(C[3]["largest_of_these_in_sigma"])), (8, 1, 4.9)); check("plates of AC 2000.2 with 100 stars", int(C[2]["plates_with_100_stars"]), 11020)
other = [r for r in A if not -2.6 < f(r, "dec") < 31.6]; check("outside Roeser's zones, with 100 stars", sum(int(r["stars"]) >= 100 for r in other), 8276)
both = [r for r in R if r["date_in_ac2000"] and int(r["stars_with_that_date"]) >= 3]; d = [abs(f(r, "date_in_ac2000") - f(r, "listed_date")) for r in both]
check("plates with a date in both versions", len(both), 5602); check("different by more than 0.015 years", sum(x > .0151 for x in d), 179); check("by more than 0.3 years", sum(x > .3 for x in d), 16)
s = [r for r in R if r["date_in_strasbourg_version"]]; check("plates also in the Strasbourg version, with the same date", (len(s), sum(abs(f(r, "date_in_strasbourg_version") - f(r, "listed_date")) < .006 for r in s)), (6133, 6052)); check("wrong there", sum(r["strasbourg_is"] == "wrong" for r in W), 6)
book = lambda r: float(r["date_in_the_book"]) if "Dec" not in r["date_in_the_book"] else int(r["date_in_the_book"][:4]) + (334 + int(r["date_in_the_book"].split()[-1]) - .5) / 365
check("printed volumes: the book has the date of AC 2000.2, not Roeser's", (sum(abs(book(r) - f(r, "date_ac2000")) < .006 for r in B), sum(abs(book(r) - f(r, "date_roeser")) > .012 for r in B)), (5, 5))
night = lambda k: [w["date_ac2000"] for w in W if w[k]]
check("other plates nearby on the listed night", night("other_plates_nearby_on_the_listed_night(ra)"), ["1946.575", "1905.573"]); check("other plates nearby on that day of the year that the stars point to", night("other_plates_nearby_on_that_night(ra)"), ["1912.811", "1946.575", "1948.926"])
Mo, Ms = read("moscow.csv"), read("moscow_stars.csv"); five, three = [r for r in Mo if r["wrong_in"] != "Roeser"], [r for r in Mo if r["wrong_in"] == "Roeser" and r["observatory"] in ("Toulouse", "Paris")]


def mean(q): s, e = np.array(q, float).T; w = e ** -2; return round(float((w * s).sum() / w.sum()), 2), round(float(w.sum() ** -.5), 2)


def simple(n):
    """the same slope once more: plain least squares with one offset, stars beyond 3 times the scatter left out"""
    a = np.array([[float(x) for x in list(r.values())[4:9]] for r in Ms if r["row_of_wrong_dates"] == n]); p, x, y, u, v = a.T; N = len(a); keep = np.ones(N, bool); one, no = np.ones(N), np.zeros(N); M = np.c_[np.r_[one, no], np.r_[no, one], np.r_[p * u, p * v]]; z = np.r_[x, y]
    for _ in range(30): k = np.r_[keep, keep]; b = np.linalg.lstsq(M[k], z[k], rcond=None)[0]; e = z - M @ b; s = np.sqrt((e[k] ** 2).sum() / (k.sum() - 3)); keep = np.hypot(e[:N], e[N:]) < 3 * np.sqrt(2) * s
    return b[-1], s * np.sqrt(np.linalg.inv(M[k].T @ M[k])[-1, -1])


for q, name, want, least in ((five, "the five that are wrong in AC 2000.2", (.94, .12), True), (three, "Toulouse and Paris", (-.18, .08), False)):
    check("second typing, share of the expected effect, " + name, mean([(r["share_seen_second_way"], r["error_second_way"]) for r in q]), want); s, e = mean([simple(r["row_of_wrong_dates"]) for r in q]); ok = (s > 4 * e and abs(s - 1) < 3 * e) if least else (abs(s) < 3 * e and 1 - s > 4 * e); bad += not ok; print("ok " if ok else "NO ", "   with a simpler fit %.2f +- %.2f" % (s, e))
print("\nThe ten plates again: least squares with an offset and a linear distortion for each group of stars, stars beyond 3 times the scatter left out one round at a time")
for n, w in enumerate(W, 1):
    a = np.array([[float(x) for x in list(r.values())[1:]] for r in S if r["row_of_wrong_dates"] == str(n)]); G = a[:, 0].astype(int); share, ra, de, ep, x, y, u, v = a[:, 1:9].T; N = len(a); keep = np.ones(N, bool); B = np.zeros((N, 0))
    for g in np.unique(G): k = G == g; X, Y = ra - ra[k].mean(), de - de[k].mean(); B = np.c_[B, k * 1., k * X, k * Y]
    q = B.shape[1]; M = np.r_[np.c_[B, 0 * B, share * u], np.c_[0 * B, B, share * v]]; z = np.r_[x, y]
    for _ in range(30):
        k = np.r_[keep, keep]; b = np.linalg.lstsq(M[k], z[k], rcond=None)[0]; e = z - M @ b; s = np.sqrt((e[k] ** 2).sum() / (k.sum() - 2 * q - 1)); new = np.hypot(e[:N], e[N:]) < 3 * np.sqrt(2) * s
        if (new == keep).all(): break
        keep = new
    k = np.r_[keep, keep]; err = s * np.sqrt(np.linalg.inv(M[k].T @ M[k])[-1, -1]); listed = f(w, "date_ac2000") if w["ac2000_is"] == "wrong" else f(w, "date_roeser"); date, want = listed + b[-1], f(w, "date_from_stars")
    ok = abs(date - want) < 2.5 * err and abs(date - listed) > 5 * err; bad += not ok; print("ok " if ok else "NO ", "%-9s %s %-4s listed %8.3f, the stars say %6.1f +- %.1f (%d stars in %d groups), %.0f times the uncertainty away; table: %.1f" % (w["observatory"], w["zone"], w["plate"], listed, date, err, keep.sum(), len(np.unique(G)), abs(date - listed) / err, want))
print("\nall agree" if not bad else "\n%d checks failed" % bad); raise SystemExit(bad > 0)
