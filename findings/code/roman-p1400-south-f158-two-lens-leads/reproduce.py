#!/usr/bin/env python3
"""Standalone pure-stdlib offline verifier for the NASA Roman P1400 HLWAS-South F158
two strong-lens follow-up leads package (`roman-p1400-south-f158-two-lens-leads`).
Runs cleanly under `python3 -I reproduce.py`.
"""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "candidates_two_leads_table.csv"
CAL_PATH = HERE / "calibration_summary.json"
FIG_PATH = HERE.parents[1] / "assets" / HERE.name / "figure.webp"

C_KMS = 299792.458
H0 = 70.0
OM0 = 0.3
OL0 = 0.7


def comoving_dist_mpc(z: float, n_steps: int = 400) -> float:
    """Flat-LCDM comoving distance via composite Simpson's rule (pure stdlib)."""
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


def ang_sep_arcsec(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    cosd = math.cos(math.radians(0.5 * (dec1 + dec2)))
    return 3600.0 * math.hypot((ra1 - ra2) * cosd, dec1 - dec2)


def binom_cdf_upper(k: int, n: int, p: float) -> float:
    """Exact P(X >= k) for Binomial(n, p)."""
    total = 0.0
    for j in range(k, n + 1):
        total += math.comb(n, j) * (p ** j) * ((1.0 - p) ** (n - j))
    return total


def clopper_pearson_95(k: int, n: int):
    """Exact two-sided 95% Clopper-Pearson interval via bisection (pure stdlib)."""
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
    exp_csv_sha = cal["sealed_digests_sha256"]["candidates_two_leads_table.csv"]
    got_csv_sha = hashlib.sha256(CSV_PATH.read_bytes()).hexdigest()
    assert got_csv_sha == exp_csv_sha, f"CSV SHA mismatch: {got_csv_sha} != {exp_csv_sha}"

    assert FIG_PATH.exists(), f"Missing figure asset: {FIG_PATH}"
    fb = FIG_PATH.read_bytes()
    assert len(fb) <= 150_000, f"figure.webp exceeds 150,000 B ({len(fb)} B)"
    assert b"EXIF" not in fb and b"XMP " not in fb, "figure.webp contains EXIF/XMP metadata"
    got_fig_sha = hashlib.sha256(fb).hexdigest()
    assert got_fig_sha == cal["sealed_digests_sha256"]["figure.webp"], "figure.webp SHA mismatch"

    # 2. Verify the 2 holding leads + 2 confirmed benchmarks: cosmology, L2 dithers, honesty caveats, clearances
    with CSV_PATH.open("r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    leads = [r for r in rows if r["grade"] == "Grade B-/C"]
    ctrls = [r for r in rows if r["grade"] == "Pos Ctrl"]
    assert len(leads) == 2, f"Expected 2 Grade B-/C leads, found {len(leads)}"
    assert len(ctrls) == 2, f"Expected 2 confirmed benchmark positive controls, found {len(ctrls)}"

    # Flat-LCDM SIE velocity dispersion check across all 4 systems (2 leads + 2 benchmarks)
    for r in leads + ctrls:
        z_l = float(r["z_spec"])
        te = float(r["theta_e_arcsec"])
        sig_tab = float(r["sigma_sie_zs2_kms"])
        sig_calc = sigma_sie_kms(te, z_l, 2.0)
        assert abs(sig_calc - sig_tab) <= 0.6, f"{r['name']}: sigma_SIE mismatch {sig_calc:.2f} vs {sig_tab}"
        assert int(r["l2_clean_dithers"]) >= 2, f"{r['name']}: requires >=2 clean L2 dithers"

    # Lead-specific verification + >60" exclusion from prior P1400 claims
    prior_excl = cal["excluded_p1400_prior_claims_deg"]
    by_name = {r["name"]: r for r in leads}
    assert "DESI J022026.93-173317.9" in by_name
    assert "DESI J023354.33-080016.3" in by_name

    lead1 = by_name["DESI J022026.93-173317.9"]
    assert int(lead1["l2_clean_dithers"]) == 3 and int(lead1["l2_checked_dithers"]) == 3
    assert lead1["m1_beats_m3b"] == "True"
    assert abs(float(lead1["sigma_sie_zs2_kms"]) - float(lead1["sigma_fj_kms"])) / float(lead1["sigma_fj_kms"]) < 0.10

    lead2 = by_name["DESI J023354.33-080016.3"]
    assert int(lead2["l2_clean_dithers"]) == 3 and int(lead2["l2_checked_dithers"]) == 3
    assert lead2["opposite_parity"] == "False", "Lead 2 must honestly record singly-imaged fit"
    assert abs(float(lead2["q_lens"]) - 0.35) < 1e-3, "Lead 2 must honestly record q_lens=0.35 lower bound"
    assert lead2["m1_beats_m3b"] == "False", "Lead 2 must honestly record M3b favored in single-band F158"
    d_gr = float(lead2["arc_gr_ls10"]) - float(lead2["def_gr_ls10"])
    assert abs(d_gr - (-1.742)) < 0.01, f"Unexpected Lead 2 g-r contrast: {d_gr:.3f}"

    min_sep = 1e9
    for r in leads:
        ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
        for ex in prior_excl:
            sep = ang_sep_arcsec(ra, dec, ex["ra_deg"], ex["dec_deg"])
            min_sep = min(min_sep, sep)
            assert sep > 60.0, f"{r['name']} overlaps prior claim {ex['name']} ({sep:.1f} arcsec)"

    assert cal["prior_art_exclusions"]["prior_art_hits_on_two_leads"] == 0
    assert len(cal["red_team_vetting_rejections"]) == 4

    # 3. Verify exact Clopper-Pearson 95% CIs on N=53 real-host injections & N=56 negative controls
    inj = cal["injection_recovery"]
    lo_i, hi_i = clopper_pearson_95(inj["k_recovered"], inj["n_total"])
    assert abs(lo_i - inj["ci95_clopper_pearson"][0]) < 2e-3
    assert abs(hi_i - inj["ci95_clopper_pearson"][1]) < 2e-3
    for bucket in ("by_theta_e_arcsec", "by_unlensed_m_f158"):
        for _, b in inj[bucket].items():
            blo, bhi = clopper_pearson_95(b["k"], b["n"])
            assert abs(blo - b["ci95_cp"][0]) < 2e-3
            assert abs(bhi - b["ci95_cp"][1]) < 2e-3

    neg = cal["negative_controls"]
    lo_n, hi_n = clopper_pearson_95(neg["automated_fp"], neg["n_total"])
    assert abs(lo_n - neg["automated_ci95_cp"][0]) < 2e-3
    assert abs(hi_n - neg["automated_ci95_cp"][1]) < 2e-3
    _, hi_pv = clopper_pearson_95(neg["post_visual_fp"], neg["n_total"])
    assert abs(hi_pv - neg["post_visual_ci95_upper"]) < 2e-3

    print("PASS: Sealed digests, figure.webp constraints, flat-LCDM SIE velocity dispersions")
    print("      (2 Grade B-/C leads + 2 benchmarks), 3/3 clean L2 dithers, 4 red-team rejections,")
    print(f"      prior-art clearance (min sep {min_sep:.1f}\" > 60\"), and Clopper-Pearson 95% CIs verified")
    print(f"      ({inj['k_recovered']}/{inj['n_total']} injections = {inj['completeness']*100:.1f}%, "
          f"{neg['automated_fp']}/{neg['n_total']} auto -> {neg['post_visual_fp']}/{neg['n_total']} post-visual FPR).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
