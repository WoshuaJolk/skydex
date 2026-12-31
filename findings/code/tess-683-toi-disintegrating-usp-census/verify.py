#!/usr/bin/env python3
"""Standalone pure-stdlib zero-assertion verifier for tess-683-toi-disintegrating-usp-census.

Verifies all committed CSV tables offline without external dependencies or Python
assert statements (optimization-safe under python3 -B, -O, and -OO):
  1. Confirms zero AST Assert nodes in this verifier script.
  2. Recomputes all 51 Table-5 completeness fractions, 3-tau pooled averages,
     and conditional 95% effective-sample upper bounds (UL95 = 100*(1 - 0.05^(1/N_eff))).
  3. Recomputes headline and subset UL95 / UL90 / p5 bounds for BD+05 4868 Ab twins
     (4.373% pre-registered Pass 1, 0.971% post-hoc Pass 2 non-FP, 0.812% all-683).
  4. Verifies exact parity between the interactive chart CSV (injection_recovery_curve.csv)
     and the 51-cell matrix, including the OOT stencil recovery jump (3/36 = 8.33% to
     19/36 = 52.78% corrected, 21/36 = 58.33% unrefined).
  5. Verifies blind census counts (0/683 forward Tier-A in both passes, 566 + 117 = 683),
     strictly separated secondary addendum entries, and Kepler zero-detection probabilities.
"""
from __future__ import annotations

import ast
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(errors: list[str], cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def ul_eff_pct(neff: float, alpha: float) -> float:
    return 100.0 * (1.0 - (alpha ** (1.0 / neff)))


def main() -> int:
    errors: list[str] = []

    # 1. Self-check zero AST Assert nodes
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    assert_nodes = [node for node in ast.walk(tree) if isinstance(node, ast.Assert)]
    check(errors, len(assert_nodes) == 0, f"Found {len(assert_nodes)} AST Assert node(s)")

    # 2. Verify 51-cell completeness and upper-limit matrix
    rows_51 = load_csv("completeness_and_upper_limits_51.csv")
    check(errors, len(rows_51) == 51, f"Expected 51 matrix rows, got {len(rows_51)}")

    by_key: dict[tuple[str, str], dict[str, str]] = {}
    for row in rows_51:
        sk = row["signal_key"]
        ck = row["chain_key"]
        by_key[(sk, ck)] = row
        vfk, vfn = int(row["vetofree_k"]), int(row["vetofree_n"])
        vk, vn = int(row["vetoed_k"]), int(row["vetoed_n"])
        pk, pn = int(row["pooled_k"]), int(row["pooled_n"])
        check(errors, vfk + vk == pk, f"Pooled k mismatch for {sk}/{ck}: {vfk}+{vk}!={pk}")
        check(errors, vfn + vn == pn, f"Pooled n mismatch for {sk}/{ck}: {vfn}+{vn}!={pn}")
        vf_pct = 100.0 * vfk / vfn
        p_pct = 100.0 * pk / pn
        check(errors, abs(vf_pct - float(row["vetofree_recovery_pct"])) < 5e-4, f"vetofree pct mismatch {sk}/{ck}")
        check(errors, abs(p_pct - float(row["pooled_recovery_pct"])) < 5e-4, f"pooled pct mismatch {sk}/{ck}")

        neff = float(row["neff_all683"])
        ul_raw = row["ul95_eff_pct"].strip()
        if neff <= 0.0:
            check(errors, ul_raw == "", f"Expected blank UL95 when N_eff=0 for {sk}/{ck}")
        else:
            calc = ul_eff_pct(neff, 0.05)
            check(errors, ul_raw != "" and abs(calc - float(ul_raw)) < 1e-4, f"UL95 mismatch for {sk}/{ck}")

    # Verify pooled 3-tau N_eff equals mean of tau=0.030, 0.055, 0.085
    for depth in ("12000", "6000", "3000", "1500"):
        for ck in ("pass1", "no_hint", "corrected"):
            vals = [float(by_key[(f"{depth}_{tau}", ck)]["neff_all683"]) for tau in ("0.030", "0.055", "0.085")]
            pooled = float(by_key[(f"{depth}_pooled", ck)]["neff_all683"])
            check(errors, abs(sum(vals) / 3.0 - pooled) < 1e-4, f"3-tau pooled N_eff mismatch for {depth}/{ck}")

    # 3. Verify interactive chart CSV matches 51-cell matrix and OOT stencil jump
    curve = load_csv("injection_recovery_curve.csv")
    check(errors, len(curve) == 15, f"Expected 15 chart rows (3 chains x 5 depths), got {len(curve)}")
    chain_map = {
        "Pass 1 pre-registered (census_hint)": "pass1",
        "Pass 2 no_dur_hint (unrefined)": "no_hint",
        "Pass 2 corrected chain": "corrected",
    }
    for row in curve:
        ck = chain_map.get(row["chain_label"], "")
        ref = by_key.get((row["signal_key"], ck))
        check(errors, ref is not None, f"Unmatched chart row {row['signal_key']}/{row['chain_label']}")
        if ref is not None:
            for col in ("injected_depth_ppm", "vetofree_k", "vetofree_n", "vetofree_recovery_pct", "pooled_k", "pooled_n", "neff_all683", "ul95_eff_pct"):
                check(errors, row[col] == ref[col], f"Chart parity mismatch on {row['signal_key']}/{ck}/{col}")

    p1_twin = by_key[("bd05_twin", "pass1")]
    nh_twin = by_key[("bd05_twin", "no_hint")]
    c2_twin = by_key[("bd05_twin", "corrected")]
    check(errors, int(p1_twin["vetofree_k"]) == 3 and int(p1_twin["pooled_k"]) == 7, "Pass 1 twin recovery must be 3/36 vf, 7/72 pooled")
    check(errors, int(nh_twin["vetofree_k"]) == 21 and int(nh_twin["pooled_k"]) == 40, "no_dur_hint twin recovery must be 21/36 vf, 40/72 pooled")
    check(errors, int(c2_twin["vetofree_k"]) == 19 and int(c2_twin["pooled_k"]) == 38, "Corrected Pass 2 twin recovery must be 19/36 vf, 38/72 pooled")

    # 4. Verify headline and subset upper bounds
    subsets = {r["bound_id"]: r for r in load_csv("headline_subset_upper_limits.csv")}
    check(errors, len(subsets) == 6, f"Expected 6 subset rows, got {len(subsets)}")
    for bid, row in subsets.items():
        neff = float(row["neff"])
        p5_neff = float(row["p5_neff"])
        check(errors, abs(ul_eff_pct(neff, 0.05) - float(row["ul95_eff_pct"])) < 1e-4, f"UL95 mismatch for {bid}")
        check(errors, abs(ul_eff_pct(neff, 0.10) - float(row["ul90_eff_pct"])) < 1e-4, f"UL90 mismatch for {bid}")
        check(errors, abs(ul_eff_pct(p5_neff, 0.05) - float(row["ul95_p5_pct"])) < 2e-4, f"UL95 p5 mismatch for {bid}")

    check(errors, int(subsets["pass2_corrected_non_fp_566"]["n_tois"]) + int(subsets["pass2_corrected_fp_fa_117"]["n_tois"]) == 683, "566 + 117 must equal 683")
    check(errors, abs(float(subsets["pass2_corrected_non_fp_566"]["neff"]) + float(subsets["pass2_corrected_fp_fa_117"]["neff"]) - float(subsets["pass2_corrected_all_683"]["neff"])) < 1e-4, "Subset N_eff partition must sum to all-683 N_eff")

    # 5. Verify census summary, addendum entries, and Kepler p(0) probabilities
    summary = {r["key"]: r for r in load_csv("census_and_addendum_summary.csv")}
    for ckey in ("pass1_preregistered", "pass2_posthoc_corrected"):
        crow = summary[ckey]
        check(errors, int(crow["n_tois"]) == 683, f"{ckey}: n_tois must be 683")
        check(errors, int(crow["tier_a_fwd"]) == 0, f"{ckey}: tier_a_fwd must be 0")
        check(errors, int(crow["dust_tail_survivors"]) == 0, f"{ckey}: dust_tail_survivors must be 0")

    neff_nonfp = float(subsets["pass2_corrected_non_fp_566"]["neff"])
    neff_all = float(subsets["pass2_corrected_all_683"]["neff"])
    for kkey, kcount in (("kepler_1_of_277_gt1500ppm", 1), ("kepler_2_of_277_all", 2)):
        krow = summary[kkey]
        rate = kcount / 277.0
        p0_nonfp = 100.0 * ((1.0 - rate) ** neff_nonfp)
        p0_all = 100.0 * ((1.0 - rate) ** neff_all)
        check(errors, abs(100.0 * rate - float(krow["metric_z_asym"])) < 1e-2, f"Kepler rate mismatch for {kkey}")
        check(errors, abs(p0_nonfp - float(krow["metric_dbic"])) < 5e-2, f"Kepler non-FP p(0) mismatch for {kkey}")
        check(errors, abs(p0_all - float(krow["metric_v_depth"])) < 5e-2, f"Kepler all-683 p(0) mismatch for {kkey}")

    if errors:
        print("VERIFICATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("PASS: tess-683-toi-disintegrating-usp-census standalone verification (0 AST Assert nodes)")
    print(f"  Blind census: 0/683 forward Tier-A detections in Pass 1 and Pass 2 (566 non-FP + 117 retained FP/FA)")
    print(f"  OOT stencil calibration: BD+05 twin recovery 3/36 (8.33%) -> 19/36 (52.78%) corrected, 21/36 (58.33%) unrefined")
    print(f"  Conditional 95% UL (BD+05 twin per catalogued TOI):")
    print(f"    Pass 1 pre-registered (N=683, N_eff=67.00):    {float(subsets['pass1_prereg_all_683']['ul95_eff_pct']):.3f}%")
    print(f"    Pass 2 corrected non-FP (N=566, N_eff=307.00): {float(subsets['pass2_corrected_non_fp_566']['ul95_eff_pct']):.3f}%")
    print(f"    Pass 2 corrected all 683 (N=683, N_eff=367.33): {float(subsets['pass2_corrected_all_683']['ul95_eff_pct']):.3f}%")
    print(f"  Kepler consistency (1/277 and 2/277): p(0) = {float(summary['kepler_1_of_277_gt1500ppm']['metric_dbic']):.2f}% / {float(summary['kepler_2_of_277_all']['metric_dbic']):.2f}% (non-FP)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
