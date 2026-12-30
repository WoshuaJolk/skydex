"""Offline check: recounts the numbers of the entry from the attached tables. Standard library only."""
import csv, json, os, statistics as st
from collections import Counter

HERE = os.environ.get("OUT", os.path.dirname(os.path.abspath(__file__))); read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + ".csv"), newline="")))
P, N, S, T, O, Z, C, H = map(read, ("positions", "cases", "same_plate", "published_twice", "odessa", "one_asteroid", "controls", "changes")); J = json.load(open(os.path.join(HERE, "counts.json"))); bad = []


def say(name, got, want):
    print(("ok    " if got == want else "WRONG ") + f"{name}: {got}" + ("" if got == want else f"   expected {want}")); bad.extend([name] if got != want else [])


f = lambda r, k: float(r[k]); med = lambda q, k: round(st.median(f(p, "arcsec_off_at_%s_time" % k) for p in q), 1); status = lambda q, s: sum(r["status"] == s for r in q)

print("--- the archive"); say("positions before 1993, with a computed place, asteroids", (J["positions"], J["computed"], J["asteroids"]), (944332, 934806, 67869)); say("more than 5 sigma and 6 arcsec off, percent of them explained", (J["off"], round(100 * len(P) / J["off"])), (28164, 3))

print("--- wrong times"); say("positions, confirmed, probable", (len(P), status(P, "confirmed"), status(P, "probable")), (908, 713, 195)); say("cases, confirmed, probable", (len(N), status(N, "confirmed"), status(N, "probable")), (360, 218, 142))
say("asteroids, observatories", (len({p["number"] for p in P}), len({p["observatory"] for p in P})), (524, 76)); say("first and last printed time, first confirmed", (min(p["printed_ut"] for p in P)[:10], max(p["printed_ut"] for p in P)[:10], min(p["printed_ut"] for p in P if p["status"] == "confirmed")[:10]), ("1860 07 28", "1992 10 01", "1902 08 31"))
turned = [r for r in C if r["offsets_turned_by"] in ("60", "90", "120", "240", "270", "300")]; c = {r["offsets_turned_by"]: r for r in C}; mean = lambda k: round(st.mean(int(r[k]) for r in turned), 1)
print("    evidence: cases, positions, median arcsec off at the printed and at the changed time, cases by chance (mean of six controls)")
for k, want in {"several asteroids": (102, 505, 19.9, 1.5, 0.7), "Odessa 1947": (43, 106, 92.4, 13.3, None), "plate log": (29, 47, 27.9, 0.7, 0.8), "published twice": (24, 27, 20.7, 0.5, None), "other asteroid at the right time": (20, 28, 48.7, 1.6, 0), "whole hours": (125, 177, 33.9, 1.1, 2.0), "whole day": (17, 18, 607.1, 1.9, 0)}.items():
    q = [p for p in P if p["evidence"] == k]; n = k.replace(" ", "_"); say("  " + k, (sum(r["evidence"] == k for r in N), len(q), med(q, "printed"), med(q, "corrected"), mean(n) if n in C[0] else None), want)
say("positions that aren't nearer after the change", sum(f(p, "arcsec_off_at_corrected_time") >= f(p, "arcsec_off_at_printed_time") for p in P), 0)
say("Sun less than 6 degrees down or an asteroid below 5 degrees at the changed time: cases", sum(f(r, "sun_height_corrected") > -6 or f(r, "asteroid_height_corrected") < 5 for r in N), 0); say("other positions of the same plates that share the error", len(S), 66)

print("--- AstDyS"); say("throws out, uses", tuple(sum(p["used_by_astdys"] == x for p in P) for x in ("0", "1")), (888, 20)); say("thrown out, but the archive has the measurement a second time under the right time", sum(p["used_by_astdys"] == "0" and p["right_copy_in_the_archive"] != "" for p in P), 27)
early = [p for p in P if p["years_before_first_used_by_astdys"]]; best = max(early, key=lambda p: f(p, "years_before_first_used_by_astdys")); say("older than anything AstDyS uses: asteroids, most years", (len({p["number"] for p in early}), best["number"], best["years_before_first_used_by_astdys"]), (18, "7195", "38.1"))

print("--- controls"); say("cases without Odessa and double publications: found, with the offsets turned", (int(c["0"]["all_cases"]), sorted(int(r["all_cases"]) for r in turned)), (293, [2, 2, 3, 4, 4, 6])); say("  mirrored; of them with the same change as in the real search", (int(c["mirror"]["all_cases"]), int(c["mirror"]["of_them_with_the_same_change_as_in_the_real_search"])), (16, 12))
say("one asteroid fits any other change, not contradicted, not counted: cases, by chance", (sum(not r["counted_as"] and r["contradicted"] == "0" for r in Z), round(st.mean(int(r["of_them_not_contradicted"]) - int(r["whole_hours"]) - int(r["whole_day"]) for r in turned))), (358, 76))

print("--- whole hours, whole days"); v = {round(f(r, "change_hours"), 1): (int(r["nights"]), f(r, "nights_by_chance")) for r in H}; say("nights with one asteroid that fits a change of -1, 1 hours, and by chance", [v[-1.], v[1.]], [(56, 0.33), (47, 0.33)])
d = [r for r in N if r["evidence"] == "whole day"]; w = [max(f(r, "error_hours"), .005) ** -2 for r in d]; s = [abs(f(r, "measured_change_hours")) for r in d]; say("whole days: mean change and its error (hours)", (round(sum(a * b for a, b in zip(w, s)) / sum(w), 2), round(sum(w) ** -.5, 2)), (23.92, 0.02))

print("--- plate logs, digits"); say("the log has the changed time: confirmed cases; the printed time: probable cases; of these, the plate numbers fit only the changed time", (sum(r["status"] == "confirmed" and r["plate_log_agrees_with"] == "changed" for r in N), sum(r["plate_log_agrees_with"] == "printed" for r in N), sum(r["plate_numbers_fit"] == "changed" for r in N)), (36, 6, 3))
say("probable cases that one wrong digit of the place explains within 3 arcsec", sum(r["status"] == "probable" and f(r, "arcsec_off_if_one_digit_of_the_place_is_wrong") < 3 for r in N), 4)
T = [r for r in T if r["listed"] == "1"]; say("listed lines with a second publication; the asteroid asks for the time of that one (within 2 errors)", (len(T), sum(abs(f(r, "other_minus_printed_hours") - f(r, "change_found_hours")) <= 2 * f(r, "error_hours") for r in T)), (30, 30))

print("--- Odessa"); q = [o for o in O if "1947 07 20" <= o["printed_ut"][:10] <= "1947 11 05"]; say("positions of 20 July to 4 November 1947, listed", (len(q), sum(o["listed"] == "1" for o in q)), (131, 106))
say("median change in hours: 1946, all of July to November 1947, 1949", [round(st.median(f(o, "best_change_hours") for o in x), 1) for x in ([o for o in O if o["printed_ut"][:4] == "1946"], q, [o for o in O if o["printed_ut"][:4] == "1949"])], [-0.1, -2.9, 0.1])
r = [r for r in N if r["evidence"] == "Odessa 1947"]; say("nights, of them with the Sun above the horizon at the printed time", (len(r), sum(f(x, "sun_height_printed") > 0 for x in r)), (43, 11))

print("\nall numbers agree" if not bad else f"\n{len(bad)} numbers differ: {bad}"); raise SystemExit(bool(bad))
