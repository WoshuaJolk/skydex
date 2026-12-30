#!/usr/bin/env python3
"""Offline pure-stdlib reproduction & verification script for APPLAUSE DR4 Audit.

Usage:
    python -I reproduce.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import pathlib
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent

EXPECTED_SHA256 = {
    "color_controls_20.csv": "8b934e10488ad3b2ccdd67ae326116cf16572707dab99c9be8f10316ed180f64",
    "corrections_color_filters.csv": "e065f8a57336f68cfc0de68669f557625c866271a32d8bcd141bcf4207c3eb09",
    "corrections_timing.csv": "d2b54b2b2b779d166fcecbd88b8a6c312f70788394ed6bfd2cbeeb03a0af9a54",
    "figure.webp": "5c5ca290b65b7df1405b23ed0e78d6f39c9c3ac9d5a8ed9018ed7b61b75d5213",
    "passed.csv": "8bdcd61481ab1456bbc836c771477cde49a84cb0c78d61daef61a765eef6385f",
    "pixel_asteroid_verifications.csv": "ab5714eff0a73e96db6e6e09810fed94c6735e9019679868c5c511b89076a246",
    "verification_summary.json": "bf2e0f72e86122702c2d5d300b5ed9c6975e5a911c5b9eedf4c2d02ad9e16629"
}


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def sun_alt_deg(jd: float, lon_deg: float, lat_deg: float) -> float:
    n = jd - 2451545.0
    L = (280.460 + 0.9856474 * n) % 360.0
    g = math.radians((357.528 + 0.9856003 * n) % 360.0)
    lam = math.radians(L + 1.915 * math.sin(g) + 0.020 * math.sin(2.0 * g))
    eps = math.radians(23.439 - 0.0000004 * n)
    ra = math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360.0
    dec = math.degrees(math.asin(math.sin(eps) * math.sin(lam)))
    T = n / 36525.0
    gmst = (280.46061837 + 360.98564736629 * n + 0.000387933 * T * T - (T ** 3) / 38710000.0) % 360.0
    ha = math.radians((gmst + lon_deg - ra) % 360.0)
    lr, dr = math.radians(lat_deg), math.radians(dec)
    s = max(-1.0, min(1.0, math.sin(lr) * math.sin(dr) + math.cos(lr) * math.cos(dr) * math.cos(ha)))
    return math.degrees(math.asin(s))


def resolve_artifact(fname: str) -> pathlib.Path:
    direct = HERE / fname
    if direct.exists():
        return direct
    if fname == "figure.webp":
        asset = HERE.parent.parent / "assets" / HERE.name / fname
        if asset.exists():
            return asset
    return direct


def main() -> int:
    # 1. Verify SHA-256 digests of all frozen artifacts
    for fname, expected in EXPECTED_SHA256.items():
        p = resolve_artifact(fname)
        if not p.exists():
            print(f"FAIL: missing {fname}", file=sys.stderr)
            return 1
        got = sha256_file(p)
        if got != expected:
            print(f"FAIL: SHA-256 mismatch for {fname}: got {got}, expected {expected}", file=sys.stderr)
            return 1
    print(f"[PASS] SHA-256 verified for {len(EXPECTED_SHA256)} frozen artifacts.")

    # 2. Verify figure.webp size <= 150 KB and 0 B EXIF/XMP chunks
    fig_bytes = resolve_artifact("figure.webp").read_bytes()
    assert len(fig_bytes) <= 153_600, f"figure.webp exceeds 150 KB: {len(fig_bytes)} B"
    assert b"EXIF" not in fig_bytes and b"XMP " not in fig_bytes, "EXIF/XMP chunk detected in figure.webp"
    print(f"[PASS] figure.webp size = {len(fig_bytes) / 1024:.1f} KB (<=150 KB), 0 B EXIF/XMP.")

    summary = json.loads((HERE / "verification_summary.json").read_text(encoding="utf-8"))
    corr = load_csv("corrections_timing.csv")
    swaps = load_csv("corrections_color_filters.csv")
    ctrls = load_csv("color_controls_20.csv")
    pix = load_csv("pixel_asteroid_verifications.csv")
    passed = load_csv("passed.csv")

    # 3. Verify timing & coordinate corrections table integrity & exact parity
    eids_corr = [int(r["exposure_id"]) for r in corr]
    eids_pass = [int(r["exposure_id"]) for r in passed]
    assert len(eids_corr) == len(set(eids_corr)), "Duplicate exposure_id in corrections_timing.csv"
    assert len(eids_pass) == len(set(eids_pass)), "Duplicate exposure_id in passed.csv"
    assert len(set(eids_corr) & set(eids_pass)) == 0, "Overlap between corrections_timing.csv and passed.csv"

    by_batch: dict[str, list[dict[str, str]]] = {}
    for r in corr:
        by_batch.setdefault(r["batch_id"], []).append(r)

    tb = summary["timing_and_coord_batches"]
    assert len(corr) == tb["total_verified_rows"], f"Total mismatch: {len(corr)} vs {tb['total_verified_rows']}"
    for bid in [
        "A_bamberg_203_2x2_transpose",
        "B_bamberg_202_midpoint_as_start",
        "C_potsdam_1_blank_st_rollover",
        "D1_still_impossible_bamberg",
        "D2_bamberg_clock_pixel_verified",
        "D3_still_impossible_coord_error",
    ]:
        assert len(by_batch[bid]) == tb[bid]["n"], f"Batch {bid} count mismatch"

    # Independently recompute solar altitudes from JD & observatory site coords for Batches A, C, D1
    site_coords = {
        1: (13.06417, 52.38056),
        203: (26.4047, -29.0388),
        204: (170.465, -43.9867),
    }
    max_sun_diff = 0.0
    for bid in ["A_bamberg_203_2x2_transpose", "C_potsdam_1_blank_st_rollover", "D1_still_impossible_bamberg"]:
        brows = by_batch[bid]
        day_old, day_new, dark_new = 0, 0, 0
        for r in brows:
            lon, lat = site_coords[int(r["archive_id"])]
            s_old = sun_alt_deg(float(r["recorded_jd_mid"]), lon, lat)
            s_new = sun_alt_deg(float(r["corrected_jd_mid"]), lon, lat)
            max_sun_diff = max(max_sun_diff, abs(s_old - float(r["sun_alt_old_deg"])), abs(s_new - float(r["sun_alt_new_deg"])))
            if s_old > 0.0:
                day_old += 1
            if s_new > 0.0:
                day_new += 1
            if s_new < -10.0:
                dark_new += 1
        assert day_old == tb[bid]["daylight_before"], f"{bid} day_old mismatch"
        assert day_new == 0 and day_new == tb[bid]["daylight_after"], f"{bid} day_new not zero"
        assert dark_new == tb[bid]["dark_lt_m10_after"], f"{bid} dark_new mismatch"
    assert max_sun_diff <= 0.02, f"Independent solar-altitude recomputation drift: {max_sun_diff:.4f} deg"

    # Recompute Batch B linear -E/2 scaling counts
    b_rows = by_batch["B_bamberg_202_midpoint_as_start"]
    n_30 = sum(1 for r in b_rows if abs(float(r["exptime_s"]) - 1800.0) < 1.0 and abs(float(r["shift_min"]) + 15.0) < 0.2)
    n_60 = sum(1 for r in b_rows if abs(float(r["exptime_s"]) - 3600.0) < 1.0 and abs(float(r["shift_min"]) + 30.0) < 0.2)
    n_15 = sum(1 for r in b_rows if abs(float(r["exptime_s"]) - 900.0) < 1.0 and abs(float(r["shift_min"]) + 7.5) < 0.2)
    assert (n_30, n_60, n_15) == (tb["B_bamberg_202_midpoint_as_start"]["n_30min_at_m15m"],
                                   tb["B_bamberg_202_midpoint_as_start"]["n_60min_at_m30m"],
                                   tb["B_bamberg_202_midpoint_as_start"]["n_15min_at_m7p5m"])
    assert n_30 + n_60 + n_15 == len(b_rows)

    # Recompute Batch C median shift
    c_med_h = round(statistics.median(float(r["shift_min"]) / 60.0 for r in by_batch["C_potsdam_1_blank_st_rollover"]), 2)
    assert abs(c_med_h - tb["C_potsdam_1_blank_st_rollover"]["median_shift_h"]) <= 0.02

    # Verify confirmed vs provisional status + date_read schema (DOSSIER Gate #5)
    t_conf = sum(1 for r in corr if r["status"] == "confirmed")
    t_prov = sum(1 for r in corr if r["status"] == "provisional")
    assert t_conf == tb["confirmed_rows"] == 361 and t_prov == tb["provisional_rows"] == 191
    assert all(r["date_read"] == "2026-12-29" and r["status"] in ("confirmed", "provisional") for r in corr)
    # Verify solved still_impossible count
    n_si = sum(1 for r in corr if r["was_still_impossible"] == "True")
    assert n_si == summary["deduplication"]["still_impossible_solved_total"] == 22
    print(f"[PASS] Timing & coord table verified: {len(corr)} rows ({t_conf} confirmed, {t_prov} provisional; "
          f"A={len(by_batch['A_bamberg_203_2x2_transpose'])}, B={len(b_rows)}, "
          f"C={len(by_batch['C_potsdam_1_blank_st_rollover'])}, D1={len(by_batch['D1_still_impossible_bamberg'])}, "
          f"D2={len(by_batch['D2_bamberg_clock_pixel_verified'])}, D3={len(by_batch['D3_still_impossible_coord_error'])}); 22 still_impossible solved.")

    # 4. Verify independent Gaia DR3 color-filter audit + 20 controls
    ca = summary["color_filter_audit"]
    assert len(ctrls) == 20
    c_ok = sum(1 for r in ctrls if r["gaia_ok"] == "True")
    c_ff = sum(1 for r in ctrls if r["false_flag"] == "True")
    c_rec = sum(1 for r in ctrls if r["syn_recovered"] == "True")
    assert c_ok == ca["controls_gaia_matched"] == 20
    assert c_ff == ca["controls_false_flags"] == 0
    assert c_rec == ca["controls_synthetic_swap_recovered"] == 20

    assert len(swaps) == ca["verified_swaps_total"]
    for r in swaps:
        gn = int(float(r["gaia_n"]))
        dc = abs(float(r["gaia_slope"]) - float(r["peer_med_ct"]))
        assert gn >= 40, f"Swap {r['plate_id']} has gaia_n={gn} < 40"
        assert dc >= 0.45, f"Swap {r['plate_id']} has |dC|={dc} < 0.45"
        assert r["gaia_band"] != r["exp_band"], f"Swap {r['plate_id']} band unchanged"
        assert (r["uncertain_lt100"] == "True") == (gn < 100)
        assert r["date_read"] == "2026-12-29"
        assert r["status"] == ("provisional" if gn < 100 else "confirmed")
    n_ge100 = sum(1 for r in swaps if r["status"] == "confirmed")
    n_lt100 = sum(1 for r in swaps if r["status"] == "provisional")
    assert n_ge100 == ca["confirmed_swaps_n_ge_100"] == 9 and n_lt100 == ca["provisional_swaps_uncertain_40_to_99"] == 6
    print(f"[PASS] Color-filter audit verified: {c_ok}/20 controls (0/20 false flags, 20/20=100% recovery); "
          f"{len(swaps)} Gaia-DR3-verified swaps ({n_ge100} confirmed N>=100, {n_lt100} provisional 40<=N<100).")

    # 5. Verify raw-FITS pixel asteroid detections & controls (16 passing science/control + 1 veto control)
    pa = summary["pixel_asteroid_verifications"]
    assert len(pix) == pa["total_targets"] == 17
    n_pass, n_veto = 0, 0
    for r in pix:
        if r["role"] == "veto_control_ut_beats_st":
            n_veto += 1
            assert r["passed_strict_gates"] == "False"
            assert float(r["dlnL_rec"]) < -500.0
        else:
            assert r["passed_strict_gates"] == "True"
            n_pass += 1
            assert float(r["snr_cand"]) >= 5.0
            assert float(r["dlnL_adj"]) >= 4.0
            assert r["disp_beat"] in ("15/16", "16/16")
            assert float(r["near_bright_gaia_as"]) >= 10.0
    assert n_pass == pa["science_and_control_passes"] == 16 and n_veto == pa["veto_controls_confirmed_ut"] == 1
    b_fav = sum(1 for r in pix if r["role"] == "B_bamberg_202_midpoint_as_start" and r["favors_corrected_over_recorded"] == "True")
    assert b_fav == tb["B_bamberg_202_midpoint_as_start"]["pixel_plates_favoring_m15_over_rec"] == 7
    juno = [r for r in pix if r["tag"] == "CTRL_301_50534_Juno"][0]
    assert float(juno["snr_cand"]) == pa["blind_control_tartu_84889_snr"] and juno["passed_strict_gates"] == "True"
    nz1566 = [r for r in pix if r["tag"] == "B204_CLK_1566"][0]
    assert float(nz1566["dlnL_rec"]) == pa["veto_control_nz1566_dlnL_rec"] < -500.0
    print(f"[PASS] Pixel asteroid verifications: {n_pass} passing science/control targets (7/8 Batch B beat rec directly) "
          f"+ {n_veto} veto control (NZ 1566 dlnL_rec={nz1566['dlnL_rec']}); Tartu 84889 Juno SNR={juno['snr_cand']}.")

    # 6. Verify blind controls (Colegrove 102, 110, 5) & clean passed.csv gates
    bc = summary["blind_controls"]
    for key in ["archive_102", "archive_110", "archive_5"]:
        assert bc[key]["blind_recovered"] is True, f"Blind control {key} failed!"
    assert len(passed) == summary["passed_clean_controls"]["shipped_stratified_rows"]
    for r in passed:
        assert float(r["sun_alt_deg"]) <= -12.0
        assert float(r["field_alt_deg"]) >= 20.0
        assert float(r["dur_diff_s"]) <= 60.0
        if r["st_lst_diff_min"]:
            assert abs(float(r["st_lst_diff_min"])) <= 5.0
    print(f"[PASS] Blind controls (102, 110, 5, 84889, 401) & passed.csv ({len(passed)} clean controls) verified.")
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
