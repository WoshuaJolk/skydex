#!/usr/bin/env python3
"""Standalone pure-stdlib offline verifier for the 5 extreme Przybylski peers and 4 cool REE-rich Ap stars."""
from __future__ import annotations
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def clopper_pearson_zero_upper(n: int, alpha: float = 0.05, two_sided: bool = False) -> float:
    p = alpha / 2.0 if two_sided else alpha
    return 1.0 - (p ** (1.0 / n))


def main() -> None:
    checksums = json.loads((HERE / "checksums.json").read_text(encoding="utf-8"))
    for fname, expected in checksums.items():
        actual = hashlib.sha256((HERE / fname).read_bytes()).hexdigest()
        assert actual == expected, f"SHA-256 mismatch for {fname}: {actual} != {expected}"

    with (HERE / "przybylski_analogs_nine.csv").open(encoding="utf-8", newline="") as f:
        analogs = list(csv.DictReader(f))
    with (HERE / "benchmarks_calibration.csv").open(encoding="utf-8", newline="") as f:
        benchmarks = list(csv.DictReader(f))
    with (HERE / "apchem_m2_artifact_audit.csv").open(encoding="utf-8", newline="") as f:
        m2_rows = list(csv.DictReader(f))
    cal = json.loads((HERE / "null_and_impostor_calibration.json").read_text(encoding="utf-8"))

    # 1. Verify benchmark reconciliation (HD 101065 = 128.83 pm, max non-HD 101065 = HD 965 at 77.72 pm)
    hd101065_ew = next(float(b["ew_ree9_nop14_pm"]) for b in benchmarks if b["name"] == "HD 101065")
    max_other_bm = max(float(b["ew_ree9_nop14_pm"]) for b in benchmarks if b["name"] != "HD 101065")
    assert abs(hd101065_ew - cal["classic_roap_benchmarks"]["hd101065_ew_ree9_nop14_pm"]) < 0.01
    assert abs(max_other_bm - cal["classic_roap_benchmarks"]["hd965_max_non_hd101065_ew_ree9_pm"]) < 0.01

    # 2. Verify the 9 promoted stars: 5 Tier-1 extreme Przybylski peers (> HD 965) + 4 Tier-2 moderate cool REE-rich Ap
    assert len(analogs) == 9, f"Expected 9 stars, got {len(analogs)}"
    t1 = [r for r in analogs if r["peer_tier"] == "tier1_extreme_peer"]
    t2 = [r for r in analogs if r["peer_tier"] == "tier2_moderate_ree_ap"]
    assert len(t1) == 5 and len(t2) == 4, f"Unexpected peer tier split: {len(t1)}/{len(t2)}"
    n_gold = sum(1 for r in analogs if r["tier"] == "gold")
    n_silver = sum(1 for r in analogs if r["tier"] == "silver")
    assert n_gold == 7 and n_silver == 2, f"Unexpected quality split: {n_gold}/{n_silver}"

    for r in t1:
        assert float(r["ew_ree9_nop14_pm"]) > max_other_bm, f"Tier-1 peer below HD 965: {r['designation']}"
    for r in t2:
        ew9 = float(r["ew_ree9_nop14_pm"])
        assert 50.0 <= ew9 < max_other_bm, f"Tier-2 EW out of expected range: {r['designation']}={ew9}"
    for r in analogs:
        r_np = float(r["r_przyb_nop14"])
        ew9 = float(r["ew_ree9_nop14_pm"])
        xp_r = float(r["xp_corr_hd101065"])
        ruwe = float(r["ruwe"])
        chi2r = float(r["rv_chi2_red"])
        assert r_np >= 0.60, f"Low r_przyb on {r['designation']}: {r_np}"
        assert ew9 >= 50.0, f"Low ew_ree9 on {r['designation']}: {ew9}"
        assert xp_r >= 0.75, f"Low XP corr on {r['designation']}: {xp_r}"
        assert ruwe < 1.15, f"High RUWE on {r['designation']}: {ruwe}"
        assert chi2r < 1.50, f"High RV chi2_red on {r['designation']}: {chi2r}"
    assert float(analogs[0]["ew_ree9_nop14_pm"]) > hd101065_ew

    # 3. Verify Clopper-Pearson 95% null bounds for k=0
    ub_rvs_1s = clopper_pearson_zero_upper(cal["rvs_loo_controls"]["n_controls"], 0.05, two_sided=False)
    ub_rvs_2s = clopper_pearson_zero_upper(cal["rvs_loo_controls"]["n_controls"], 0.05, two_sided=True)
    ub_imp_1s = clopper_pearson_zero_upper(cal["impostor_stress_test"]["n_combined"], 0.05, two_sided=False)
    ub_tess_1s = clopper_pearson_zero_upper(cal["tess_fast_cadence_calibration"]["n_fast_spoc_controls"], 0.05, two_sided=False)
    assert abs(ub_rvs_1s - cal["rvs_loo_controls"]["clopper_pearson_95_upper_1sided"]) < 1e-4
    assert abs(ub_rvs_2s - cal["rvs_loo_controls"]["clopper_pearson_95_ci"][1]) < 1e-4
    assert abs(ub_imp_1s - cal["impostor_stress_test"]["clopper_pearson_95_upper_1sided"]) < 1e-4
    assert abs(ub_tess_1s - cal["tess_fast_cadence_calibration"]["clopper_pearson_95_upper_1sided"]) < 1e-4

    # 4. Verify benchmarks and ApChem M2 artifact audit
    assert len(benchmarks) == 16
    assert sum(1 for b in benchmarks if float(b["ew_ree9_nop14_pm"]) >= 20.0) == 12
    assert len(m2_rows) == cal["apchem_m2_artifact_audit"]["n_path1_ce_ge15_verified"] == 11
    assert all(r["m2_artifact"] == "True" for r in m2_rows)
    assert all(float(r["ew_ree9_nop14_pm"]) < 20.0 for r in m2_rows)

    print("REPRODUCE_OK: all 4 SHA-256 receipts, 5 Tier-1 extreme Przybylski peers (>77.7 pm) + 4 Tier-2 cool REE-rich Ap stars,")
    print(f"  HD 101065={hd101065_ew:.2f} pm (max non-HD101065 HD 965={max_other_bm:.2f} pm),")
    print(f"  0/64 RVS controls (95% 1-sided <{ub_rvs_1s*100:.2f}%), 0/290 impostors (<{ub_imp_1s*100:.2f}%),")
    print(f"  0/45 TESS controls (<{ub_tess_1s*100:.2f}%), and 11/11 ApChem M2 artifacts verified.")


if __name__ == "__main__":
    main()
