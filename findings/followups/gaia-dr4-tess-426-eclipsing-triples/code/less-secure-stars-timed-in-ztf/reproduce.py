"""Recounts the numbers of this follow-up from thirty-nine-stars.csv (Python 3, nothing else needed).

Columns of thirty-nine-stars.csv, one row per star. A size is the height of the eclipse delay (minutes), with the sign of the parent's fit;
"over_listed" is that size divided by the parent's size.
tic, gaia_dr4_source_id, ra_deg, dec_deg, G, pair_period_d, outer_period_d    from the parent's triples_catalog.csv
listed_size_min                  the parent's size in minutes: A times predicted_ltte_min
ztf_points                       ZTF measurements used (green and red, good flags); 0 for TIC 126040805, which could not be timed
planted_swings_caught_of_50      of 50 planted swings of the listed size, how many the rule found; 40 or more = the star can be judged;
                                 blank = not tested (one star, TIC 126040805: no usable ZTF measurements)
ztf_size_over_listed, error      my size with Gaia's orbit held fixed, no slow drift
ztf_size_min                     the same in minutes
size_over_listed_drift_allowed, error_drift_allowed   the same with a slow steady drift fitted too (only for the 20 stars that can be judged)
verdict                          repeats, or can't tell
roberts_24dec_...                Andrew Roberts, doi:10.5281/zenodo.25611593 (all_7846_pairs.csv, delay_amplitude_s); passed = that record's strict rule
roberts_26dec_...                Andrew Roberts, doi:10.5281/zenodo.25643213 (chatgpt_answers.csv, delay_s and answer)
Roberts' columns are Roberts' measurements (CC BY 4.0), divided by the parent's size.
"""
import csv, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "thirty-nine-stars.csv"))))
f = lambda r, k: float(r[k] or 0); n = lambda c: sum(1 for r in R if c(r))
J = [r for r in R if r["verdict"] == "repeats"]; T = [r for r in R if r["verdict"] != "repeats"]
print("stars", len(R), "| timed in ZTF", n(lambda r: f(r, "ztf_points") > 0), "| can be judged", n(lambda r: f(r, "planted_swings_caught_of_50") >= 40), "| repeat", len(J), "| can't tell", len(T))
print("planted swings caught of 50: stars that can be judged %g to %g, the others that were timed %g to %g" % tuple(g(f(r, "planted_swings_caught_of_50") for r in L if r["planted_swings_caught_of_50"]) for L in (J, T) for g in (min, max)))
print("ZTF size over listed size, 20 stars: %.2f to %.2f" % (min(f(r, "ztf_size_over_listed") for r in J), max(f(r, "ztf_size_over_listed") for r in J)))
print("within 25 % of the listed size:", sum(abs(f(r, "ztf_size_over_listed") - 1) <= .25 for r in J))
P = [r for r in J if r["roberts_24dec_passed"] == "yes"]
print("timed by Roberts, 24 December:", n(lambda r: r["roberts_24dec_passed"] != "not timed"), "| passed:", n(lambda r: r["roberts_24dec_passed"] == "yes"), "| of my 20:", len(P))
print("largest difference between Roberts' size and mine for those:", round(max(abs(f(r, "ztf_size_over_listed") - f(r, "roberts_24dec_size_over_listed")) for r in P), 2))
print("not passed on 24 December, among my 20 (mine | drift allowed | Roberts, 26 December):")
for r in J:
    if r not in P: print("  TIC", r["tic"], r["ztf_size_over_listed"], "+-", r["error"], "|", r["size_over_listed_drift_allowed"], "+-", r["error_drift_allowed"], "|", r["roberts_26dec_size_over_listed"] or "not in that table", r["roberts_26dec_answer"])
