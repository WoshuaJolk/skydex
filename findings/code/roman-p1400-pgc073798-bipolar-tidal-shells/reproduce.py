#!/usr/bin/env python3
"""Offline pure-stdlib proof verifier for PGC 073798 bipolar Type-I tidal shells in Roman P1400."""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"
CSV_PATH = HERE / "pgc073798_shells_and_l2.csv"
CAL_PATH = HERE / "calibration_summary.json"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def beta_cdf_approx_check(k: int, n: int, lo: float, hi: float) -> None:
    """Verify exact Clopper-Pearson 95% CI endpoints via binomial tail sums."""
    def binom_pmf(i: int, m: int, p: float) -> float:
        return math.comb(m, i) * (p ** i) * ((1.0 - p) ** (m - i))
    if k > 0:
        tail_lo = sum(binom_pmf(i, n, lo) for i in range(k, n + 1))
        assert abs(tail_lo - 0.025) < 5e-3, f"Lower CI mismatch for {k}/{n}: tail={tail_lo}"
    if k < n:
        tail_hi = sum(binom_pmf(i, n, hi) for i in range(0, k + 1))
        assert abs(tail_hi - 0.025) < 5e-3, f"Upper CI mismatch for {k}/{n}: tail={tail_hi}"


def main() -> None:
    cal = json.loads(CAL_PATH.read_text(encoding="utf-8"))
    # 1. Verify sealed SHA-256 digests and WebP size / metadata rules
    assert sha256(FIG) == cal["sha256"]["figure.webp"], "figure.webp digest mismatch"
    assert sha256(CSV_PATH) == cal["sha256"]["pgc073798_shells_and_l2.csv"], "CSV digest mismatch"
    fb = FIG.read_bytes()
    assert len(fb) <= 150 * 1024 and b"EXIF" not in fb and b"XMP " not in fb

    # 2. Verify physical AB surface brightness zeropoint for MJy/sr (20.4722 exact vs 20.4724 pipeline constant)
    sb_zp = -2.5 * math.log10((1e6 / 3631.0) * (math.pi / (180.0 * 3600.0)) ** 2)
    assert abs(sb_zp - cal["survey_calibration"]["sb_zp_mjy_sr"]) < 5e-4

    # 3. Verify shell table, physical kpc conversions, caustic drops, and L2 dither counts
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    assert len(rows) == 2
    scale = cal["host"]["kpc_per_arcsec"]
    for r in rows:
        sep_kpc = float(r["sep_arcsec"]) * scale
        assert abs(sep_kpc - float(r["sep_kpc"])) < 0.05
        assert float(r["caustic_drop_2sersic_sigma"]) > 35.0
        assert int(r["l2_clean_dithers"]) >= 2

    # 4. Verify 3-SCA North & 2-SCA clean South L2 detector diversity & DQ cleanliness
    assert len({d["detector"] for d in cal["l2_dithers_north"]}) == 3
    assert all(d["bad_dq_frac"] < 0.03 and d["snr_2sersic"] > 30.0 for d in cal["l2_dithers_north"])
    assert len({d["detector"] for d in cal["l2_dithers_south_clean"]}) == 2
    assert all(d["bad_dq_frac"] < 0.02 and d["snr_2sersic"] > 60.0 for d in cal["l2_dithers_south_clean"])

    # 5. Verify exact Clopper-Pearson 95% CIs on N=40 synthetic shell injections and N=64 sign-flip FPR
    for b in cal["synthetic_shell_injection_recovery_n40"]:
        beta_cdf_approx_check(b["k"], b["n"], b["ci95"][0], b["ci95"][1])
    for key in ("sign_flip_raw_fpr", "sign_flip_seam_snr_fpr"):
        d = cal["survey_calibration"][key]
        beta_cdf_approx_check(d["k"], d["n"], d["ci95"][0], d["ci95"][1])

    print("PASS: PGC 073798 bipolar tidal shells digests, physics, L2 dithers, and Clopper-Pearson CIs verified.")


if __name__ == "__main__":
    main()
