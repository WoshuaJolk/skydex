"""Recounts the numbers of this follow-up from stars-compared.csv (Python 3, nothing else needed).

Columns of stars-compared.csv (matches within 0.3 arcsec):
our_list, our_id          bright (doi:10.5281/zenodo.25661008) or faint (doi:10.5281/zenodo.25710333), and the star's number there
our_group                 pulsator, or one of the groups of stars with eclipse-like dips
ra_deg, dec_deg, f146_ab  position (degrees) and brightness (AB magnitude, F146)
depth_percent, period_days   depth of the dip or swing, and my period where there is one
in_skydex                 eclipsing: in the catalogue (RLMCV) or the table of dips without a period (RLMCE); other variable: another type in
                          the catalogue; slow (unvetted): only in the unvetted table of slow variables; no: in none of these three.
                          "no" does not mean absent from SkyDex. It does not cover the parent's table of dips seen only on 17 November (column
                          in_skydex_17_nov_table); the table of 2,389 dimmings of another SkyDex entry (column in_skydex_dimmings); the parent's
                          table of rejected periodic signals, which has faint 608 as a copy of a brighter neighbour's signal; and the control
                          table of SkyDex's flare search (12 December 2026), which has faint 759 and 1674; and D. Rubin's table of 22 shallow dips
                          (16 December 2026), which has bright 371
skydex_id, skydex_period_days, skydex_follow_up   name and period there; mark of the follow-up of 13 December (G. Adam)
in_scope_ml               eclipsing (their EA, EB or EW), other variable (their other types) or no; "no" covers five stars that scope-ml has as a possible camera artifact
                          (bright 81, 332, 455 and 544, faint 529). These are the labels of the scope-ml team, not mine, used with permission
                          and kept in this column of their own. They are PRELIMINARY: given by Claude (AI), by eye from plots, on 10 December 2026,
                          and not all checked by a person. Cite: Agrawal et al., "The Roman Source Classification Project: V. Period Estimation
                          and Recognition of Variable Stars in the Commissioning Data", in preparation; https://github.com/scope-ml/roman ;
                          list downloaded 28 December 2026. This column is not under the CC BY 4.0 licence of the rest
scope_ml_same_period      does scope-ml's period, divided by mine, agree with 1 (yes) or with a half or 2 within 2 % (empty: nothing to compare)
in_vishnu597, vishnu597_period_days   the same for vishnu597
in_skydex_17_nov_table    yes: in the parent's unvetted table of 233 dips seen only on 17 November (dips_dateA_only_unvetted.csv)
skydex_13_dec_best_period_days   best value of SkyDex's period search of 13 December (pull request 969, tables.txt, P_bls); none was accepted there
in_skydex_dimmings        yes: in the table of 2,389 dimmings by P. M. Cao, Anna Cao and Alex Cao (entry roman-lmc-short-brightening-event-search,
                          survivors_D_inv.csv, 12 December 2026); eclipses are the obvious source by their own words, not classified one by one
in_hernandez              candidate or shape cut: in the first (440 stars) or second (433) table of N. Hernandez (doi:10.5281/zenodo.25522371)
"""
import csv, os
from collections import Counter
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stars-compared.csv"), encoding="utf8")))
L = ("in_skydex", "in_scope_ml", "in_vishnu597")
E = [r for r in R if r["our_group"] != "pulsator"]; P = [r for r in R if r["our_group"] == "pulsator"]
print(f"our stars: {len(R)}; with eclipse-like dips {len(E)} (bright list {sum(r['our_list'] == 'bright' for r in E)}, faint list {sum(r['our_list'] == 'faint' for r in E)}); pulsators {len(P)}")
S = [r for r in E if r["in_skydex"] == "eclipsing"]; ids = Counter(r["skydex_id"][:5] for r in S)
print(f"called eclipsing in the parent's tables: {len(S)}, {len({r['skydex_id'] for r in S})} different stars: {dict(ids)}")
anyl = [r for r in E if any(r[k] == "eclipsing" for k in L)]; rest = [r for r in E if r not in anyl]
print(f"called eclipsing by at least one of the three lists: {len(anyl)}; by none: {len(rest)}; of these in no list as a variable star of any kind: {sum(all(r[k] == 'no' for k in L) for r in rest)}")
def same(rows):
    n = ok = 0
    for r in rows:
        if r["period_days"] and r["skydex_period_days"]:
            n += 1; q = float(r["period_days"]) / float(r["skydex_period_days"]); ok += any(abs(q / m - 1) < .02 for m in (1, .5, 2))
    return f"{ok} of {n}"
print("periods that agree within 2 % (same, half or double): eclipse-like", same(E), "| pulsators", same(P))
print("eclipse-like stars marked by the follow-up of 13 December (neighbour copy or centroid shift):", sum(bool(r["skydex_follow_up"]) for r in E))
print("RLMCE stars without a period there and with one here:", sum(bool(r["period_days"]) and not r["skydex_period_days"] and r["skydex_id"].startswith("RLMCE") for r in E))
from statistics import median
for l in ("bright", "faint"):
    d = [[float(r["depth_percent"]) for r in g if r["our_list"] == l and r["depth_percent"]] for g in (rest, anyl)]
    print(f"{l} list, middle depth of the dips: called eclipsing by none {median(d[0]):.2f} %, by at least one {median(d[1]):.2f} %")
c = [r["scope_ml_same_period"] for r in E if r["period_days"] and not r["skydex_period_days"] and r["skydex_id"].startswith("RLMCE")]
print("of the 16, scope-ml's period:", dict(Counter(x or "none to compare" for x in c)))
Z = [r for r in rest if all(r[k] == "no" for k in L)]
print("of those called eclipsing by none, in the parent's unvetted table of slow variables:", sum(r["in_skydex"] == "slow (unvetted)" for r in rest))
N = lambda rows, k="in_skydex_17_nov_table": sum(r[k] != "no" for r in rows)
print(f"in the parent's unvetted table of dips seen only on 17 November: of all with eclipse-like dips {N(E)} (of these in_skydex = no {sum(r['in_skydex'] == 'no' for r in E if r['in_skydex_17_nov_table'] == 'yes')}), of those called eclipsing by none {N(rest)}, of those in no list {N(Z)}; in no list and not there either: {len(Z) - N(Z)}")
H = "in_hernandez"
print(f"in the two tables of N. Hernandez: of all with eclipse-like dips {N(E, H)} (first {sum(r[H] == 'candidate' for r in E)}, second {sum(r[H] == 'shape cut' for r in E)}), of those called eclipsing by none {N(rest, H)}, of those in no list {N(Z, H)}")
def kinds(rows):
    c = Counter()
    for r in rows:
        if r["period_days"] and r["skydex_period_days"]:
            q = float(r["period_days"]) / float(r["skydex_period_days"])
            c[next((n for n, m in (("same", 1), ("half", .5), ("double", 2)) if abs(q / m - 1) < .02), "other")] += 1
    return ", ".join(f"{k} {c[k]}" for k in ("same", "half", "double", "other"))
print("my period against the parent's, eclipse-like:", kinds(E))
print("my period against the parent's, pulsators:", kinds(P))
print("pulsators in none of the three lists:", sum(all(r[k] == "no" for k in L) for r in P))
X = [r for r in E if r["period_days"] and not r["skydex_period_days"] and r["skydex_id"].startswith("RLMCE")]
def agree(k, lim):
    """How many of the 16 have the same period within lim, and how many would if the other list's periods were dealt out at random (mean)."""
    a = [(float(r["period_days"]), float(r[k])) for r in X if r[k]]
    return sum(abs(p / q - 1) < lim for p, q in a), len(a), sum(abs(p / q - 1) < lim for p, _ in a for _, q in a) / len(a)
for name, k, lim in (("SkyDex's search of 13 December", "skydex_13_dec_best_period_days", .01), ("vishnu597", "vishnu597_period_days", .02)):
    print("of the 16, {}: {} of {} within {:.0%}; by chance {:.1f}".format(name, *agree(k, lim)[:2], lim, agree(k, lim)[2]))
# The scope-ml periods are not in the table (only the labels are, by permission); that they are 1.87 to 2.07 times mine for 8 of the 16 was counted from scope-ml's own file.
M = "in_skydex_dimmings"
left = [r for r in Z if r["in_skydex_17_nov_table"] == "no" and r[M] == "no" and (r["our_list"], r["our_id"]) not in (("faint", "1674"), ("bright", "371"))]
print(f"in SkyDex's table of dimmings of 12 December: of all with eclipse-like dips {N(E, M)}, of those called eclipsing by none {N(rest, M)}, of those in no list {N(Z, M)}, of the 17 November dips among them {sum(r[M] == 'yes' for r in Z if r['in_skydex_17_nov_table'] == 'yes')}")
print("in no list, not among the 17 November dips, not among the dimmings, not faint 1674 (flare search) and not bright 371 (D. Rubin):", len(left))
print("of these, in the two tables of N. Hernandez:", N(left, H))
