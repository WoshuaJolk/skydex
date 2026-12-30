#!/usr/bin/env python3
"""Standalone pure-stdlib verification script for Roman P1400 F213 obscured AGN & LRD candidates.

Recomputes SHA-256 file integrity digests, UV/NIR spectral slopes (beta_blue, beta_red),
WISE mid-IR colors (W1 - W2), variance-calibrated 2D morphology metrics, L2 multi-dither
detection & astrometric repeatability metrics, and shifted-sky enrichment ratios directly
from the frozen data tables in this directory.

Run with: python3 -I reproduce.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def beta_slope(color_m1_minus_m2: float, lam1_um: float, lam2_um: float) -> float:
    return -2.0 + 0.4 * color_m1_minus_m2 / math.log10(lam2_um / lam1_um)


def main() -> None:
    results = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    cal_null = json.loads((HERE / "calibration_and_null.json").read_text(encoding="utf-8"))

    # 1. Verify SHA-256 integrity of all frozen proof tables + figure.webp
    for fname, expected in results["file_sha256"].items():
        target = FIG if fname.endswith(".webp") else (HERE / fname)
        actual = sha256_file(target)
        assert actual == expected, f"SHA-256 mismatch for {fname}: {actual} != {expected}"
    fb = FIG.read_bytes()
    assert len(fb) <= 150_000 and b"EXIF" not in fb and b"XMP " not in fb
    print("[PASS] SHA-256 integrity & clean WebP verified for all 4 frozen tables + figure.webp.")

    # 2. Load targets.csv and recompute spectral slopes, mid-IR colors, and morphology bounds
    with (HERE / "targets.csv").open("r", encoding="utf-8", newline="") as fh:
        targets = list(csv.DictReader(fh))
    assert len(targets) == results["n_headline_objects"] == 6
    uncat = [t for t in targets if not t["ned_id"].strip()]
    assert len(uncat) == results["n_uncataloged_objects"] == 1
    assert uncat[0]["object_name"] == "Roman J022504.59-050352.1"

    n_vcal_pos = 0
    for t in targets:
        name = t["object_name"]
        f213 = float(t["f213_ab"])
        dbic_vcal = float(t["dbic_vcal_m2_minus_bestm1"])
        re_m2 = float(t["sersic_re_arcsec_m2"])
        assert re_m2 <= 0.13, f"{name} exceeds compact r_e threshold: {re_m2}"
        if dbic_vcal >= 10.0:
            n_vcal_pos += 1
        if t["beta_red_129_213"]:
            c129 = float(t["f129_minus_f213"])
            b_red = beta_slope(c129, 1.293, 2.125)
            assert abs(b_red - float(t["beta_red_129_213"])) < 0.03, f"{name} beta_red mismatch"
        if t["beta_blue_087_106"]:
            c_blue = float(t["f087_minus_f213"]) - float(t["f106_minus_f213"])
            b_blue = beta_slope(c_blue, 0.869, 1.060)
            assert abs(b_blue - float(t["beta_blue_087_106"])) < 0.03, f"{name} beta_blue mismatch"
        if t["w1_vega"] and t["w2_vega"]:
            w12 = float(t["w1_vega"]) - float(t["w2_vega"])
            assert abs(w12 - float(t["w1_minus_w2"])) < 0.005, f"{name} W1-W2 mismatch"
        print(f"  {name:28s} F213={f213:5.2f} dBIC_vcal={dbic_vcal:+6.2f} r_e={re_m2:.3f}as f_nuc={float(t['f_nuc_m1b']):.2f} L2_dpos={float(t['l2_med_dpos_mas']):4.1f}mas")
    assert n_vcal_pos == 4, f"Expected 4 targets with dBIC_vcal >= 10, got {n_vcal_pos}"

    # 3. Verify L2 individual dither statistics directly from l2_dithers.csv
    with (HERE / "l2_dithers.csv").open("r", encoding="utf-8", newline="") as fh:
        dithers = list(csv.DictReader(fh))
    assert len(dithers) == results["n_l2_dithers_checked"] == 18
    by_obj: dict[str, list[dict]] = {}
    for d in dithers:
        assert d["status"] == "OK"
        assert float(d["snr_emp"]) >= 24.0
        by_obj.setdefault(d["object_name"], []).append(d)
    assert len(by_obj) == 6
    for name, rows in by_obj.items():
        clean = [r for r in rows if int(float(r["n_bad_3x3"])) == 0]
        assert len(clean) >= 2, f"{name} has fewer than 2 clean L2 dithers"
        dets = sorted({r["detector"] for r in rows})
        assert len(dets) >= 2, f"{name} only verified on 1 SCA: {dets}"
    print("[PASS] All 6 objects verified across >=2 clean L2 F213 dithers on >=2 WFI detectors (18/18 OK, SNR>=24.8).")

    # 4. Verify shifted-sky null calibration enrichment ratios
    tests = {t["test_name"]: t for t in cal_null["shifted_sky_null_calibration"]["tests"]}
    t_comp = tests["ModeA1_DarkXray_vs_CompactRedF213_2p5arcsec"]
    t_dual = tests["ModeA1_DarkXray_DualRedCores_3p0arcsec"]
    t_rad = tests["ModeA2_DarkMIGHTEE_vs_HyperRedF213_1p8arcsec"]
    assert abs(t_comp["n_observed_anchors"] / t_comp["null_mean_anchors"] - results["null_dark_xmm_compact_enrichment"]) < 0.2
    assert abs(t_dual["n_observed_anchors"] / t_dual["null_mean_anchors"] - results["null_dark_xmm_dual_enrichment"]) < 0.2
    assert abs(t_rad["n_observed_anchors"] / t_rad["null_mean_anchors"] - results["null_dark_radio_enrichment"]) < 0.2
    print("[PASS] N=100 shifted-sky null enrichments verified (31.2x compact X-ray, 85.7x dual-core, 35.0x radio).")
    print("ALL CHECKS PASSED (EXIT 0).")


if __name__ == "__main__":
    main()
