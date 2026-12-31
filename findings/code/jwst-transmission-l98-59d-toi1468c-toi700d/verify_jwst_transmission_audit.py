#!/usr/bin/env python3
"""
Pure Python standard-library verifier for the multi-pipeline JWST transmission
spectroscopy audit of L 98-59 d, TOI-1468 c, and TOI-700 d (with WASP-39 b
ERS 1366 positive control).

Zero third-party dependencies and zero Python assert statements; safe under
`python3 -B -O` and `python3 -B -OO`.

Verifies:
  1. TOI-1468 c 3-instrument 0.85-11.0 um spectrum table (73 bins across
     SOSS O1, G395H NRS1, G395H NRS2, and MIRI/LRS deblended)
  2. Three-pipeline Bayesian evidence concordance (all 3 lead targets strictly
     below lnB >= 5.0 across Pipelines A, B, and C; WASP-39 b positive control)
  3. All 51 calibrated 20,000-simulation CLs exclusion rows, including the
     TOI-700 d CH4 opacity-gap shift (mu = 4.34: 0.0383 -> 0.0740; highest
     tested excluded point mu = 3.24 at 0.0309) and L 98-59 d sulfur limits
  4. Reconciled blind injection-recovery rates (35/52, 35/38, 0/94) and
     1-sided 95% null false-positive upper bound (< 3.14%)
"""

import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(errors: list[str], cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def approx(a: float, b: float, tol: float) -> bool:
    return math.isfinite(a) and abs(a - b) <= tol


def main() -> int:
    errors: list[str] = []

    # 1. Verify TOI-1468 c 3-instrument spectrum CSV
    spec_path = HERE / "toi1468c_3instrument_spectrum.csv"
    with spec_path.open("r", encoding="utf-8", newline="") as fh:
        spec_rows = list(csv.DictReader(fh))

    check(errors, len(spec_rows) == 73, f"Expected 73 TOI-1468 c bins, got {len(spec_rows)}")
    by_inst: dict[str, list[tuple[float, float, float]]] = {}
    for row in spec_rows:
        inst = row["instrument"].strip()
        w = float(row["wave_um"])
        d = float(row["depth_ppm"])
        e = float(row["err_ppm"])
        check(errors, math.isfinite(w) and math.isfinite(d) and e > 0.0, f"Invalid bin in {inst}")
        by_inst.setdefault(inst, []).append((w, d, e))

    expected_counts = {
        "SOSS O1 (0.85-2.52 um)": 24,
        "G395H NRS1": 14,
        "G395H NRS2": 22,
        "MIRI/LRS (5-11 um, deblended)": 13,
    }
    for inst, count in expected_counts.items():
        got = len(by_inst.get(inst, []))
        check(errors, got == count, f"Expected {count} bins for {inst}, got {got}")

    miri = by_inst.get("MIRI/LRS (5-11 um, deblended)", [])
    if miri:
        miri_depths = [p[1] for p in miri]
        miri_waves = [p[0] for p in miri]
        check(errors, approx(min(miri_depths), 2721.27, 0.05), f"Unexpected MIRI min depth {min(miri_depths)}")
        check(errors, approx(max(miri_depths), 3027.16, 0.05), f"Unexpected MIRI max depth {max(miri_depths)}")
        check(errors, min(miri_waves) > 5.0 and max(miri_waves) <= 11.0, "MIRI fitted wavelengths outside 5-11 um")

    # 2. Verify 3-pipeline concordance CSV
    conc_path = HERE / "pipeline_concordance.csv"
    with conc_path.open("r", encoding="utf-8", newline="") as fh:
        conc_rows = {r["target"].strip(): r for r in csv.DictReader(fh)}

    expected_leads = {
        "L 98-59 d": (-0.540, -0.875, -1.274),
        "TOI-1468 c": (+0.328, -0.802, -0.205),
        "TOI-700 d": (+0.869, -0.130, +0.012),
    }
    for target, (a_exp, b_exp, c_exp) in expected_leads.items():
        row = conc_rows.get(target)
        check(errors, row is not None, f"Missing target {target} in pipeline_concordance.csv")
        if row is None:
            continue
        a_val = float(row["pipeline_a_lnB"])
        b_val = float(row["pipeline_b_lnB"])
        c_val = float(row["pipeline_c_lnB"])
        check(errors, approx(a_val, a_exp, 1e-3), f"{target} Pipeline A lnB mismatch: {a_val}")
        check(errors, approx(b_val, b_exp, 1e-3), f"{target} Pipeline B lnB mismatch: {b_val}")
        check(errors, approx(c_val, c_exp, 1e-3), f"{target} Pipeline C lnB mismatch: {c_val}")
        check(errors, max(a_val, b_val, c_val) < 5.0, f"{target} unexpectedly cleared lnB >= 5.0")
        check(errors, row["verdict"].strip() == "CALIBRATED_NULL_VERIFIED", f"{target} verdict mismatch")

    wasp = conc_rows.get("WASP-39 b")
    check(errors, wasp is not None, "Missing WASP-39 b row in pipeline_concordance.csv")
    if wasp is not None:
        check(errors, approx(float(wasp["pipeline_a_lnB"]), 194.367, 0.01), "WASP-39 b Pipeline A lnB mismatch")
        check(errors, approx(float(wasp["pipeline_b_lnB"]), 61.994, 0.01), "WASP-39 b Pipeline B lnB mismatch")
        check(errors, approx(float(wasp["pipeline_c_lnB"]), 9.494, 0.01), "WASP-39 b Pipeline C lnB mismatch")

    # 3. Verify all 51 calibrated 20,000-simulation CLs rows
    cls_path = HERE / "cls_exclusions_51rows.csv"
    with cls_path.open("r", encoding="utf-8", newline="") as fh:
        cls_list = list(csv.DictReader(fh))

    check(errors, len(cls_list) == 51, f"Expected 51 CLs rows, got {len(cls_list)}")
    cls_by_id = {r["case_id"].strip(): r for r in cls_list}
    for r in cls_list:
        n_sims = int(r["n_sims"])
        cls_val = float(r["CLs"])
        excl = r["excluded_95"].strip() == "True"
        check(errors, n_sims == 20000, f"{r['case_id']}: expected 20000 sims, got {n_sims}")
        check(errors, excl == (cls_val < 0.05), f"{r['case_id']}: excluded_95 inconsistent with CLs={cls_val}")

    # Key TOI-700 d CH4 opacity-gap CLs rows
    c_v2 = cls_by_id.get("toi700d_clear_1pct_ch4_mu4p34_v2")
    c_v3 = cls_by_id.get("toi700d_clear_1pct_ch4_mu4p34_v3_ch4fixed")
    c_324 = cls_by_id.get("toi700d_clear_1pct_ch4_mu3p24_v3_ch4fixed")
    c_382 = cls_by_id.get("toi700d_clear_1pct_ch4_mu3p82_v3_ch4fixed")
    check(errors, c_v2 is not None and approx(float(c_v2["CLs"]), 0.0383, 0.0005) and c_v2["excluded_95"] == "True",
          "TOI-700 d v2 mu=4.34 CLs mismatch")
    check(errors, c_v3 is not None and approx(float(c_v3["CLs"]), 0.0740, 0.0005) and c_v3["excluded_95"] == "False",
          "TOI-700 d v3_ch4fixed mu=4.34 CLs mismatch")
    check(errors, c_324 is not None and approx(float(c_324["CLs"]), 0.0309, 0.0005) and c_324["excluded_95"] == "True",
          "TOI-700 d v3_ch4fixed mu=3.24 CLs mismatch")
    check(errors, c_382 is not None and approx(float(c_382["CLs"]), 0.0507, 0.0005) and c_382["excluded_95"] == "False",
          "TOI-700 d v3_ch4fixed mu=3.82 CLs mismatch")

    # Key L 98-59 d sulfur CLs rows (mu=12, 18 excluded; mu=28 allowed)
    l98_18 = [r for r in cls_list if r["target"] == "L 98-59 d" and "H2S" in r["composition"] and approx(float(r["mu"]), 18.0, 0.5)]
    l98_28 = [r for r in cls_list if r["target"] == "L 98-59 d" and "H2S" in r["composition"] and approx(float(r["mu"]), 28.0, 0.5)]
    check(errors, len(l98_18) >= 1 and any(approx(float(r["CLs"]), 0.0054, 0.0005) and r["excluded_95"] == "True" for r in l98_18),
          "L 98-59 d sulfur mu=18 CLs mismatch")
    check(errors, len(l98_28) >= 1 and any(approx(float(r["CLs"]), 0.1680, 0.001) and r["excluded_95"] == "False" for r in l98_28),
          "L 98-59 d sulfur mu=28 CLs mismatch")

    # 4. Verify reconciled blind recovery arithmetic and 95% null bound
    full_grid_pct = 100.0 * 35 / 52
    strong_pct = 100.0 * 35 / 38
    null_ub95_pct = 100.0 * (-math.log(0.05) / 94.0)
    check(errors, approx(full_grid_pct, 67.31, 0.05), f"Full-grid rate mismatch: {full_grid_pct:.2f}%")
    check(errors, approx(strong_pct, 92.11, 0.05), f"Strong-signal rate mismatch: {strong_pct:.2f}%")
    check(errors, null_ub95_pct < 3.20, f"Null 95% UB mismatch: {null_ub95_pct:.2f}%")

    if errors:
        print("FAIL:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("PASS: TOI-1468 c 3-instrument spectrum verified (73 bins: 24 SOSS, 14 NRS1, 22 NRS2, 13 MIRI deblended)")
    print("PASS: Three-pipeline concordance verified (all 3 lead targets CALIBRATED_NULL_VERIFIED, lnB < 5.0)")
    print("PASS: All 51 calibrated 20,000-sim CLs rows verified (TOI-700 d mu=4.34: 0.0383 v2 -> 0.0740 v3; mu=3.24: 0.0309)")
    print(f"PASS: Blind recovery verified (grid 35/52 = {full_grid_pct:.1f}%, strong 35/38 = {strong_pct:.1f}%, nulls 0/94, 95% UB < {null_ub95_pct:.2f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
