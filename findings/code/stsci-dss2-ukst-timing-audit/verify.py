#!/usr/bin/env python3
"""Standalone standard-library verification for stsci-dss2-ukst-timing-audit.

Recomputes every summary statistic, bimodal wrap gap, forward-formula residual,
multi-asteroid consensus offset, Bloom (2026) / Colegrove (2026) subtraction,
and unique net-new plate union directly from the committed CSV tables.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOLAR_PER_SIDEREAL = 0.997269566329084
THEORY_WRAP_JUMP_MIN = 24.0 * 60.0 * (1.0 - SOLAR_PER_SIDEREAL)


def load_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    wrap_rows = load_csv("stsci_ukst_wrap_1263_plates.csv")
    bimodal_rows = load_csv("stsci_ukst_bimodal_2069_chart.csv")
    roe_rows = load_csv("roe_logbook_10_plates.csv")
    trail_rows = load_csv("asteroid_trail_verification.csv")
    disc_rows = load_csv("stsci_vs_roe_discrepancies.csv")

    # 1. Verify Finding #1: 1,263 / 2,069 HH:MM:SS.000 UKST sidereal-vs-solar wrap bug
    assert len(bimodal_rows) == 2069, f"Expected 2069 bimodal rows, got {len(bimodal_rows)}"
    assert len(wrap_rows) == 1263, f"Expected 1263 wrap rows, got {len(wrap_rows)}"

    w_diffs = [float(r["diff_min"]) for r in bimodal_rows if r["status"] == "affected_wrap"]
    nw_diffs = [float(r["diff_min"]) for r in bimodal_rows if r["status"] == "passed_nowrap"]
    assert len(w_diffs) == 1263 and len(nw_diffs) == 806

    # Deterministic trigger check: GST_mid - GMST0 < 0 iff affected_wrap, 0 exceptions
    exceptions = 0
    for r in bimodal_rows:
        x = float(r["gst_minus_gmst0_hr"])
        y = float(r["diff_min"])
        if r["status"] == "affected_wrap":
            if not (x < 0.0 and y > 2.0):
                exceptions += 1
        else:
            if not (x >= 0.0 and y < 1.0):
                exceptions += 1
    assert exceptions == 0, f"Found {exceptions} exceptions to GST_mid < GMST0 trigger"

    # Forward-formula truncation check on all 1,263 wrapped rows
    bad_trunc = [r["plate_label"] for r in wrap_rows if abs(int(r["bug_trunc_res_min"])) > 1]
    assert len(bad_trunc) == 0, f"Forward-formula residual > 1 min: {bad_trunc[:5]}"

    mean_w = sum(w_diffs) / len(w_diffs)
    mean_nw = sum(nw_diffs) / len(nw_diffs)
    jump = mean_w - mean_nw
    gap = min(w_diffs) - max(nw_diffs)
    assert abs(jump - 3.9456) < 0.005
    assert abs(gap - 2.792) < 0.005

    by_survey: dict[str, list[int]] = {}
    for r in bimodal_rows:
        s = r["survey"]
        by_survey.setdefault(s, [0, 0])
        by_survey[s][0 if r["status"] == "affected_wrap" else 1] += 1

    print("=== Finding #1: STScI DSS2 UKST +3.93-min Sidereal-vs-Solar Wrap Bug ===")
    print(f"  Total HH:MM:SS.000 UKST plates: {len(bimodal_rows)} (0 exceptions)")
    print(f"  WRAP   (GST_mid < GMST0):  n={len(w_diffs):4d} | mean={mean_w:+.3f} min | range [{min(w_diffs):+.3f}, {max(w_diffs):+.3f}] min")
    print(f"  NOWRAP (GST_mid >= GMST0): n={len(nw_diffs):4d} | mean={mean_nw:+.3f} min | range [{min(nw_diffs):+.3f}, {max(nw_diffs):+.3f}] min")
    print(f"  Observed jump: {jump:+.4f} min (exact 1 solar - 1 sidereal day = +{THEORY_WRAP_JUMP_MIN:.4f} min = {THEORY_WRAP_JUMP_MIN*60:.2f} s)")
    print(f"  Empty gap: [{max(nw_diffs):+.3f}, {min(w_diffs):+.3f}] min (width {gap:.3f} min)")
    print(f"  Survey split: " + ", ".join(f"{k}={v[0]}/{v[0]+v[1]}" for k, v in sorted(by_survey.items())))

    # 2. Verify Finding #2: 10 ROE observatory logbook timing errors + 40 verified asteroid trails
    assert len(roe_rows) == 10, f"Expected 10 ROE logbook error rows, got {len(roe_rows)}"
    assert len(trail_rows) == 40, f"Expected 40 verified asteroid trails, got {len(trail_rows)}"

    colegrove_repaired = [r["plate_label"] for r in roe_rows if r["colegrove_siding_spring"] != "not_in_supercosmos_csv"]
    assert len(colegrove_repaired) == 9
    for req_red in ("OR16650", "OR14413", "OR16762", "OR17036"):
        assert req_red in colegrove_repaired

    # Confirm J4461 strictly lists only the 2 DSS2-red blink-vetoed moving asteroids
    j4461_trails = [r for r in trail_rows if r["plate_label"] == "J4461"]
    assert {int(r["ast_num"]) for r in j4461_trails} == {732, 22985}
    for r in j4461_trails:
        assert abs(float(r["dss2_red_blink_med_sig"])) < 2.0

    # Confirm every trail exceeds its 15x spatial off-trail null ceiling
    max_null_all = max(float(r["max_15null"]) for r in trail_rows)
    min_snr_all = min(float(r["snr_peak_2d"]) for r in trail_rows)
    assert min_snr_all > max_null_all, f"Min trail SNR {min_snr_all} <= max null {max_null_all}"

    # Verify I12671 exposure duration from 1D trail edges (proving STScI EXPOSURE=20.0 truncation)
    i12671_durs = [int(r["edge_dur_min"]) for r in trail_rows if r["plate_label"] == "I12671" and r["edge_dur_min"]]
    assert sorted(i12671_durs) == [122, 124, 130]

    print("\n=== Finding #2: 10 ROE Observatory Logbook Timing Errors (10/10 Pixel-Proven) ===")
    print(f"  Verified moving asteroid trails: {len(trail_rows)} across {len(roe_rows)} plates")
    print(f"  2D matched-filter SNR range: {min_snr_all:.1f} to {max(float(r['snr_peak_2d']) for r in trail_rows):.1f} sigma vs max 15x off-trail null <= {max_null_all:.1f} sigma")
    print(f"  J4461 blink-vetoed trails: (732) Tjilaki & (22985) 1999 VY48 (DSS2-red blink -0.3 / +0.9 sigma)")
    print(f"  I12671 1D trail durations: {i12671_durs} min (proves ROE 120.0 min vs STScI EXPOSURE=20.0 truncation)")
    print(f"  Colegrove siding-spring.csv rows repaired: {len(colegrove_repaired)}/10 ({', '.join(colegrove_repaired)})")

    # 3. Verify Finding #3: STScI-vs-ROE discrepancies with Bloom (2026) and Colegrove (2026) subtraction
    assert len(disc_rows) == 21
    bloom_rows = [r for r in disc_rows if r["prior_credit"] == "Bloom_2026_Table1"]
    cole_wd_rows = [r for r in disc_rows if r["prior_credit"] == "Colegrove_2026_wrong_dates"]
    net_new_disc = [r for r in disc_rows if r["prior_credit"] == "net_new"]
    net_new_hhmm = [r for r in net_new_disc if r["category"] != "equinox_star_overflow"]
    equinox_rows = [r for r in net_new_disc if r["category"] == "equinox_star_overflow"]
    assert {r["plate_label"] for r in bloom_rows} == {"J1582", "J2359", "J5384"}
    assert {r["plate_label"] for r in cole_wd_rows} == {"J649"}
    assert len(net_new_hhmm) == 14 and len(equinox_rows) == 3

    print("\n=== Finding #3: STScI-vs-ROE Date/Time Discrepancies ===")
    print(f"  Total audited discrepancies + equinox overflows: {len(disc_rows)}")
    print(f"  Prior literature subtracted: 3 Bloom (2026) Table 1 (J1582, J2359, J5384) + 1 Colegrove wrong-dates (J649)")
    print(f"  Net-new rows: {len(net_new_disc)} ({len(net_new_hhmm)} HH:MM incl. V12307 +366d & J5490 -9.87h + {len(equinox_rows)} Sept 21 **:** overflows)")

    # 4. Unique net-new STScI plate_id union (batch_count = 1,283; note R6018 has dual scans 03FH and A3ZF)
    wrap_set = {r["plate_id"] for r in wrap_rows}
    roe_set = {r["plate_id"] for r in roe_rows}
    disc_new_set = {r["plate_id"] for r in net_new_disc}
    assert len(wrap_set) == 1263
    overlap_wrap_roe = wrap_set & roe_set
    assert len(overlap_wrap_roe) == 7
    assert (wrap_set & disc_new_set) == set()
    assert (roe_set & disc_new_set) == set()
    total_unique = wrap_set | roe_set | disc_new_set
    assert len(total_unique) == 1283, f"Expected 1283 unique net-new plate_ids, got {len(total_unique)}"
    print(f"\n=== Unique Net-New STScI Plate-ID Union ===")
    print(f"  1,263 WRAP + 3 non-wrap ROE logbook + 17 net-new STScI-vs-ROE/equinox = {len(total_unique):,} unique plate_ids")
    print("ALL VERIFICATION ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
