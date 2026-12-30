#!/usr/bin/env python3
"""
Standalone pure-stdlib offline verifier for:
  gaia-dr4-parallax-bias-accreted-halo-planet-null

Recomputes directly from frozen dual-mode Gaia DR4 orbit tables:
  1. SHA-256 integrity of halo_hosts_dual_orbits.csv
  2. Exact counts of raw vs tentative_parallax_bias-corrected halo hosts
  3. Exact raw-only parallax-bias false-positive fraction (9/52 = 17.31%) and Clopper-Pearson 95% CI
  4. Exact M1-M4 breakdown confirming 0 undisputed confirmed M1 accreted-halo exoplanets
  5. Exact Clopper-Pearson 95% one-sided & completeness-corrected upper limits on f_accreted
"""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def beta_reg_inc(a, b, x):
    """Regularized incomplete beta function I_x(a,b) via Lentz continued fraction (pure stdlib)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    if x > (a + 1.0) / (a + b + 2.0):
        return 1.0 - beta_reg_inc(b, a, 1.0 - x)
    ln_bt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x)
    bt = math.exp(ln_bt)
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < 1e-30:
        d = 1e-30
    d = 1.0 / d
    h = d
    for m in range(1, 200):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    return bt * h / a


def cp_ci95(k, n):
    lo = 0.0
    if k > 0:
        a, b = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (a + b)
            # P(X >= k | p=mid) = I_mid(k, n-k+1) = 0.025
            if beta_reg_inc(k, n - k + 1, mid) < 0.025:
                a = mid
            else:
                b = mid
        lo = 0.5 * (a + b)
    hi = 1.0
    if k < n:
        a, b = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (a + b)
            # P(X <= k | p=mid) = 1 - I_mid(k+1, n-k) = 0.025 -> I_mid = 0.975
            if beta_reg_inc(k + 1, n - k, mid) < 0.975:
                a = mid
            else:
                b = mid
        hi = 0.5 * (a + b)
    return lo, hi


def main():
    cal = json.loads((HERE / "calibration_summary.json").read_text(encoding="utf-8"))
    for fname, expected in cal["sha256"].items():
        actual = hashlib.sha256((HERE / fname).read_bytes()).hexdigest()
        assert actual == expected, f"SHA-256 mismatch for {fname}"
    print("[OK] Frozen CSV SHA-256 integrity verified.")

    with (HERE / "halo_hosts_dual_orbits.csv").open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    n_tot = len(rows)
    n_raw = sum(1 for r in rows if r["halo_raw"] == "True")
    n_corr = sum(1 for r in rows if r["halo_corr"] == "True")
    n_raw_fp = sum(1 for r in rows if r["halo_raw"] == "True" and r["halo_corr"] == "False")
    n_corr_only = sum(1 for r in rows if r["halo_raw"] == "False" and r["halo_corr"] == "True")
    n_m1 = sum(1 for r in rows if r["primary_model"] == "M1")

    assert n_tot == 53 and n_raw == 52 and n_corr == 44 and n_raw_fp == 9 and n_corr_only == 1 and n_m1 == 0

    fp_rate = n_raw_fp / n_raw
    fp_lo, fp_hi = cp_ci95(n_raw_fp, n_raw)
    assert abs(fp_lo - cal["kinematic_halo_census_genuine"]["raw_only_fp_ci95"][0]) < 1e-4
    assert abs(fp_hi - cal["kinematic_halo_census_genuine"]["raw_only_fp_ci95"][1]) < 1e-4

    n_clean = cal["sample_denominators"]["n_ps_combined_clean_6d"]
    assert n_clean == 3478
    ul95_raw = 1.0 - (0.05) ** (1.0 / n_clean)
    tpr_c3 = cal["galah_dr4_pure_gse_chem3"]["metrics"]["llr_gt_0"]["tpr"]
    tpr_c2 = cal["galah_dr4_pure_gse_chem2"]["metrics"]["llr_gt_0"]["tpr"]
    ul95_c3 = ul95_raw / tpr_c3
    ul95_c2 = ul95_raw / tpr_c2

    assert abs(ul95_raw - cal["upper_limits"]["clopper_pearson_95pct_onesided_ul_clean6d"]) < 1e-5
    assert abs(ul95_c3 - cal["upper_limits"]["completeness_corrected_95pct_onesided_ul_chem3_tpr"]) < 1e-4
    assert abs(ul95_c2 - cal["upper_limits"]["completeness_corrected_95pct_onesided_ul_chem2_tpr"]) < 1e-4

    print(f"[OK] Genuine halo union: N={n_tot} (raw={n_raw}, bias-corr={n_corr}, corr-only={n_corr_only})")
    print(f"[OK] Parallax-bias raw halo FP rate: {n_raw_fp}/{n_raw} = {fp_rate*100:.2f}% (CP 95% CI: [{fp_lo*100:.2f}%, {fp_hi*100:.2f}%])")
    print(f"[OK] Undisputed confirmed M1 accreted planets: 0/{n_clean} -> 95% UL < {ul95_raw*100:.4f}% (completeness-corr: < {ul95_c3*100:.4f}% chem3, < {ul95_c2*100:.4f}% chem2)")
    print("[PASS] All offline verification assertions succeeded.")


if __name__ == "__main__":
    main()
