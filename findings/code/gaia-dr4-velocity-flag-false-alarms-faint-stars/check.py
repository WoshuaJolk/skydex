#!/usr/bin/env python3
"""Recomputes the numbers of the entry from the tables next to it. Python standard library only, one second.

counts.csv         stars and flagged stars per survey and brightness bin
robust_counts.csv  totals for stars that also have Gaia's outlier-free scatter
flagged_stars.csv  every star with rv_renormalised_gof above 20, before or after recomputing it
"""
import csv, math, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def recompute(r):
    """The flag with outlier transits left out. Gaia's own scale factor is worked back from the published flag."""
    nu, flag = float(r["rv_nb_transits"]) - 1, float(r["rv_renormalised_gof"])
    mode = float(r["rv_uwe"]) / (flag / math.sqrt(4.5 * nu) + 1 - 2 / (9 * nu)) ** 1.5
    n = max(float(r["rv_nb_stat_transits_robust"]) - 1, 1)
    return math.sqrt(4.5 * n) * ((float(r["rv_uwe_robust"]) / mode) ** (2 / 3) + 2 / (9 * n) - 1)


count = {(r["sample"], r["group"], r["bin"]): [int(r[k]) for k in ("stars", "above_4", "above_20")] for r in rows("counts.csv")}
print("Share of steady stars with the flag above 20 (GRVS 10 to 11, then 11.75 to 12)")
for sample, group in dict.fromkeys(k[:2] for k in count):
    (n0, a0, k0), (n1, a1, k1) = count[sample, group, "bright"], count[sample, group, "faint"]
    f = (k1 / n1) / (k0 / n0)
    s = 3 * math.sqrt(1 / k1 - 1 / n1 + 1 / k0 - 1 / n0)
    print(f"  {sample}, {group}: {k0}/{n0} = {100 * k0 / n0:.2f}%, {k1}/{n1} = {100 * k1 / n1:.2f}%; "
          f"factor {f:.1f}, 3-sigma range {f * math.exp(-s):.1f} to {f * math.exp(s):.1f}; above 4: {100 * a0 / n0:.1f}%, {100 * a1 / n1:.1f}%")

total = {(r["sample"], r["bin"]): {k: int(v) for k, v in r.items() if k not in ("sample", "bin")} for r in rows("robust_counts.csv")}
stars = rows("flagged_stars.csv")
print("\nFlagged stars, and the flag recomputed without outlier transits")
for (sample, which), t in total.items():
    here = [r for r in stars if (r["sample"], r["bin"]) == (sample, which)]
    flagged = [r for r in here if float(r["rv_renormalised_gof"]) > 20]
    left_out = [int(r["rv_nb_stat_transits"]) - int(r["rv_nb_stat_transits_robust"]) for r in flagged]
    still = sum(recompute(r) > 20 for r in here)
    print(f"  {sample}, {which}: {len(flagged)} flagged; median scatter {statistics.median(float(r['rv_uwe']) for r in flagged):.1f} "
          f"with all transits, {statistics.median(float(r['rv_uwe_robust']) for r in flagged):.1f} without outliers; "
          f"at least one outlier in {100 * sum(d >= 1 for d in left_out) / len(flagged):.0f}%, one to three in {100 * sum(1 <= d <= 3 for d in left_out) / len(flagged):.0f}% "
          f"(unflagged stars, at least one: {100 * t['not_above_20_with_dropped_transit'] / t['not_above_20']:.1f}%)")
    print(f"      recomputed flag above 20: {still}/{t['stars']} = {100 * still / t['stars']:.2f}%; above 4: {100 * t['recomputed_above_4'] / t['stars']:.1f}%; "
          f"documented three-part rule: {100 * t['three_part_rule'] / t['stars']:.1f}%, same rule with flag above 20: {100 * t['three_part_rule_and_above_20'] / t['stars']:.2f}%")
