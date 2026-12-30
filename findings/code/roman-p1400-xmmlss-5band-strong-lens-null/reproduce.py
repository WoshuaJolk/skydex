#!/usr/bin/env python3
"""Standalone pure-stdlib offline verifier for the NASA Roman Program 1400 5-band XMM-LSS
strong-lens and Einstein-spiral calibrated null result. Runs cleanly under `python3 -I reproduce.py`.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "benchmarks_and_impostors.csv"
CAL_PATH = HERE / "null_calibration_sealed.json"
FIG_PATH = HERE.parents[1] / "assets" / HERE.name / "figure.webp"

C_KMS = 299792.458
H0 = 70.0
OM0 = 0.3
OL0 = 0.7


def comoving_dist_mpc(z: float, n_steps: int = 400) -> float:
    if z <= 0.0:
        return 0.0
    h = z / n_steps
    s = 0.0
    for i in range(n_steps + 1):
        zi = i * h
        ez = math.sqrt(OM0 * (1.0 + zi) ** 3 + OL0)
        w = 1.0 if (i == 0 or i == n_steps) else (4.0 if i % 2 == 1 else 2.0)
        s += w / ez
    return (C_KMS / H0) * (h / 3.0) * s


def sigma_sie_kms(theta_e_arcsec: float, z_l: float, z_s: float = 2.0) -> float:
    dc_l = comoving_dist_mpc(z_l)
    dc_s = comoving_dist_mpc(z_s)
    d_ls_over_ds = (dc_s - dc_l) / dc_s
    te_rad = theta_e_arcsec / 206264.806247
    return C_KMS * math.sqrt(te_rad / (4.0 * math.pi * d_ls_over_ds))


def binom_cdf_upper(k: int, n: int, p: float) -> float:
    total = 0.0
    for j in range(k, n + 1):
        total += math.comb(n, j) * (p ** j) * ((1.0 - p) ** (n - j))
    return total


def clopper_pearson_95(k: int, n: int):
    if k == 0:
        lo = 0.0
    else:
        a, b = 0.0, 1.0
        for _ in range(60):
            m = 0.5 * (a + b)
            if binom_cdf_upper(k, n, m) < 0.025:
                a = m
            else:
                b = m
        lo = 0.5 * (a + b)
    if k == n:
        hi = 1.0
    else:
        a, b = 0.0, 1.0
        for _ in range(60):
            m = 0.5 * (a + b)
            if (1.0 - binom_cdf_upper(k + 1, n, m)) < 0.025:
                b = m
            else:
                a = m
        hi = 0.5 * (a + b)
    return round(lo, 4), round(hi, 4)


def main() -> int:
    cal = json.loads(CAL_PATH.read_text(encoding="utf-8"))

    # 1. Verify SHA-256 sealed digests and WebP constraints
    assert hashlib.sha256(CSV_PATH.read_bytes()).hexdigest() == cal["sealed_digests_sha256"]["benchmarks_and_impostors.csv"]
    if FIG_PATH.exists():
        fb = FIG_PATH.read_bytes()
        assert len(fb) <= 150 * 1024, f"figure.webp exceeds 150 KB ({len(fb)} B)"
        assert b"EXIF" not in fb and b"XMP " not in fb, "figure.webp contains EXIF/XMP metadata"
        assert hashlib.sha256(fb).hexdigest() == cal["sealed_digests_sha256"]["figure.webp"]

    # 2. Verify all 10 benchmark & audited rows: cosmology and outcome counts
    with CSV_PATH.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    benches = [r for r in rows if r["classification"] == "Benchmark"]
    watch = [r for r in rows if r["classification"].startswith("Watchlist")]
    rejs = [r for r in rows if r["classification"] == "Rejected"]
    assert len(benches) == 3 and len(watch) == 1 and len(rejs) == 6

    for r in rows:
        sig_calc = sigma_sie_kms(float(r["theta_e_arcsec"]), float(r["z_spec"]), 2.0)
        sig_tab = float(r["sigma_sie_zs2_kms"])
        assert abs(sig_calc - sig_tab) <= 0.6, f"{r['name']}: sigma_SIE mismatch {sig_calc:.2f} vs {sig_tab}"

    # 3. Verify exact Clopper-Pearson 95% CIs on N=54 injections and N=60 negative controls
    inj = cal["injections_summary"]
    lo_i, hi_i = clopper_pearson_95(inj["k_recovered"], inj["n_total"])
    assert abs(lo_i - inj["ci95_clopper_pearson"][0]) < 2e-3
    assert abs(hi_i - inj["ci95_clopper_pearson"][1]) < 2e-3

    neg = cal["negative_controls_summary"]
    lo_n, hi_n = clopper_pearson_95(neg["k_false_positives"], neg["n_total"])
    assert abs(lo_n - neg["ci95_clopper_pearson"][0]) < 2e-3
    assert abs(hi_n - neg["ci95_clopper_pearson"][1]) < 2e-3

    # 4. Verify completeness-corrected Poisson 95% CL upper limits (0 detections)
    fp = cal["footprint_and_sample"]
    ul = cal["upper_limits_95cl_grade_ab_plus"]
    mu95 = -math.log(0.05)
    c_nom = inj["completeness"]
    c_low = inj["ci95_clopper_pearson"][0]
    c_big = inj["by_theta_e"]['1.25-1.85"']["completeness"]

    assert abs(mu95 / (fp["virgin_ellipticals_fitted_3band"] * c_nom) - ul["virgin_ellipticals_rate_upper_95cl_nominal"]) < 5e-4
    assert abs(mu95 / (fp["virgin_ellipticals_fitted_3band"] * c_low) - ul["virgin_ellipticals_rate_upper_95cl_conservative_clow"]) < 5e-4
    assert abs(mu95 / (fp["virgin_ellipticals_fitted_3band"] * c_big) - ul["virgin_ellipticals_large_te_1p25_1p85_rate_upper_95cl"]) < 5e-4
    assert abs(mu95 / (fp["virgin_spirals_fitted_3band"] * c_nom) - ul["virgin_spirals_rate_upper_95cl_nominal"]) < 5e-4
    assert abs(mu95 / (fp["virgin_total_fitted_3band"] * c_nom) - ul["virgin_combined_rate_upper_95cl_nominal"]) < 5e-4

    print("PASS: Verified sealed SHA-256 digests, 5-band benchmark & impostor cosmology,")
    print(f"      real-host injection completeness ({inj['k_recovered']}/{inj['n_total']} = {c_nom:.1%}, 95% CI [{lo_i:.1%}, {hi_i:.1%}]),")
    print(f"      automated negative-control FPR ({neg['k_false_positives']}/{neg['n_total']} = {neg['fpr']:.1%}), and")
    print(f"      95% CL upper limits: <{ul['virgin_ellipticals_rate_upper_95cl_nominal']:.2%} (N={fp['virgin_ellipticals_fitted_3band']} virgin ellipticals),")
    print(f"      <{ul['virgin_spirals_rate_upper_95cl_nominal']:.2%} (N={fp['virgin_spirals_fitted_3band']} virgin spirals), <{ul['virgin_combined_rate_upper_95cl_nominal']:.2%} combined.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
