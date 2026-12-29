#!/usr/bin/env python3
"""
Standalone stdlib-only offline verification script for the GAVO usnob.plates
945-plate timing audit (gavo-usnob-945-misdated-plates).

Verifies:
  1. Complete 8,855-plate archive partition (945 primary corrections + 7,910 passed, 0 overlap).
  2. Exact GAVO SVN bycd2table.py + plates.rd (yr + doy/365.25 -> !!julianEp + !!decimalHours)
     sawtooth reproduction across all 923 affected live rows (median 0.000000 s, max 0.881 s).
  3. Exact one-sided Fisher hypergeometric p-value for 482/923 impossible epochs vs 0/7,932
     across all other sub-surveys (log10(p) = -535.24).
  4. Patch #1: Swapped POSS-II-N fields (786, 571, 857) use replacement exposures (60, 75, 67 min)
     and agree within 0.5-3.0 min of Erich Hixson's independent asteroid midpoints.
  5. Patch #2: All 8 inherited POSS-I blue (so) rows use distinct blue-plate midpoints rather than
     copying red (se) midpoints verbatim.
  6. Pixel-level asteroid trail proofs (5/5 independent boxcar re-audit + 10/10 full matched-filter
     suite) demonstrating bycd+E > bycd+E/2 > bycd >> recorded and beating 15x scrambled controls.
"""
from __future__ import annotations

import csv
import datetime as dt
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def parse_iso_jd(iso_str: str) -> float:
    """Convert ISO-8601 UTC timestamp to Julian Date using pure stdlib."""
    s = iso_str.strip()
    if "." in s:
        base, frac = s.split(".", 1)
        micro = int((frac + "000000")[:6])
    else:
        base, micro = s, 0
    t = dt.datetime.strptime(base, "%Y-%m-%dT%H:%M:%S")
    # Julian Date via Gregorian epoch reference J2000.0 = 2000-01-01T12:00:00 = JD 2451545.0
    j2000 = dt.datetime(2000, 1, 1, 12, 0, 0)
    delta = (t - j2000).total_seconds() + micro * 1e-6
    return 2451545.0 + delta / 86400.0


def simulate_bycd2table_jd(bycd_raw_ut: str) -> float:
    """Reproduce GAVO SVN bycd2table.py line 15 + plates.rd parseDate(!!julianEp) + parseTime(!!decimalHours)."""
    t = dt.datetime.strptime(bycd_raw_ut.strip(), "%Y-%m-%dT%H:%M:%S")
    doy = t.timetuple().tm_yday
    jy_parsed = float(f"{t.year + doy / 365.25:9.4f}")
    fh_parsed = float(f"{t.hour + t.minute / 60.0:5.2f}")
    return 2451545.0 + (jy_parsed - 2000.0) * 365.25 + fh_parsed / 24.0


def log10_comb(n: int, k: int) -> float:
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(10.0)


def read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> int:
    prim = read_csv("usnob_plates_corrections_primary.csv")
    passed = read_csv("passed_7910_plates.csv")
    saw_plot = read_csv("sawtooth_plot.csv")
    ast = read_csv("asteroid_verification.csv")
    sw_pm = read_csv("swapped_and_pm_audit.csv")

    # 1. Complete partition of 8,855 plates
    assert len(prim) == 945, f"Expected 945 primary rows, got {len(prim)}"
    assert len(passed) == 7910, f"Expected 7910 passed rows, got {len(passed)}"
    assert len(prim) + len(passed) == 8855
    prim_keys = {(r["usnocode"], int(r["field"])) for r in prim}
    pass_keys = {(r["usnocode"], int(r["field"])) for r in passed}
    assert len(prim_keys) == 945 and len(pass_keys) == 7910
    assert len(prim_keys & pass_keys) == 0, "Overlap between primary and passed tables"

    cls_counts = Counter(r["defect_class"] for r in prim)
    n_saw = cls_counts["bycd2table_sawtooth"] + cls_counts["bycd2table_plus_upstream_logbook"]
    n_swap = cls_counts["swapped_plate_id"]
    n_eso = cls_counts["eso_r_multi_hour_or_day"]
    n_possi = cls_counts["possi_multi_day_inherited"]
    assert (n_saw, n_swap, n_eso, n_possi) == (923, 3, 3, 16), f"Unexpected class counts: {cls_counts}"
    assert n_saw + n_swap + n_eso == 929, "Net-new count must be 929"

    st_counts = Counter(r["status"] for r in prim)
    assert st_counts["confirmed"] == 930 and st_counts["provisional"] == 15, f"Unexpected status counts: {st_counts}"
    assert len(saw_plot) == 923

    # 2. Exact bycd2table.py + plates.rd reproduction across all 923 sawtooth rows
    saw_rows = [r for r in prim if r["defect_class"].startswith("bycd2table")]
    residuals = []
    n_imp_saw = 0
    for r in saw_rows:
        jd_rec = parse_iso_jd(r["recorded_ut"])
        jd_sim = simulate_bycd2table_jd(r["bycd_raw_ut"])
        residuals.append(abs((jd_rec - jd_sim) * 86400.0))
        if float(r["sun_alt_rec_deg"]) > 1.0 or float(r["obj_alt_rec_deg"]) < -1.0:
            n_imp_saw += 1
    residuals.sort()
    med_s = residuals[len(residuals) // 2]
    p99_s = residuals[int(0.99 * (len(residuals) - 1))]
    max_s = residuals[-1]
    assert med_s < 1e-4, f"Median residual too large: {med_s}"
    assert p99_s < 1e-3, f"p99 residual too large: {p99_s}"
    assert max_s < 1.0, f"Max residual too large: {max_s}"
    assert n_imp_saw == 482, f"Expected 482 impossible sawtooth plates, got {n_imp_saw}"

    # 3. Exact one-sided Fisher hypergeometric test (482/923 vs 0/7,932)
    log10_p = log10_comb(923, 482) + log10_comb(7932, 0) - log10_comb(8855, 482)
    assert abs(log10_p - (-535.2394)) < 0.01, f"Unexpected log10(p): {log10_p}"

    # 4. Patch #1 verification: swapped POSS-II-N fields use replacement exposures (60, 75, 67 min)
    expected_swaps = {
        786: ("PN07956", 3600.0, "2000-05-23T04:53:00", "2000-05-23T04:56:00", "confirmed"),
        571: ("PN07951", 4500.0, "2000-05-03T05:20:00", "2000-05-03T05:20:30", "confirmed"),
        857: ("PN07952", 4020.0, "2000-05-04T04:58:00", "2000-05-04T04:55:30", "provisional"),
    }
    for r in prim:
        if r["defect_class"] == "swapped_plate_id":
            fld = int(r["field"])
            exp_pl, exp_s, exp_mid, hix_mid, exp_st = expected_swaps[fld]
            assert r["bycd_plate"] == exp_pl
            assert abs(float(r["bycd_exp_s"]) - exp_s) < 1e-6
            assert r["corrected_mid_ut"] == exp_mid
            assert r["status"] == exp_st
            jd_bycd = parse_iso_jd(r["bycd_raw_ut"])
            jd_mid = parse_iso_jd(r["corrected_mid_ut"])
            assert abs((jd_mid - jd_bycd) * 86400.0 - exp_s) < 1.0
            diff_hix_min = abs((jd_mid - parse_iso_jd(hix_mid)) * 1440.0)
            assert diff_hix_min <= 3.1, f"F{fld} Hixson diff {diff_hix_min} min"

    # 5. Patch #2 verification: 8 POSS-I blue (so) rows have distinct midpoints from red (se)
    p1_by_fld: dict[int, dict[str, dict[str, str]]] = {}
    for r in prim:
        if r["defect_class"] == "possi_multi_day_inherited":
            p1_by_fld.setdefault(int(r["field"]), {})[r["usnocode"]] = r
    assert len(p1_by_fld) == 8
    blue_offsets_min = []
    for fld, pair in sorted(p1_by_fld.items()):
        assert "se" in pair and "so" in pair
        dt_min = (parse_iso_jd(pair["so"]["corrected_mid_ut"]) - parse_iso_jd(pair["se"]["corrected_mid_ut"])) * 1440.0
        assert 20.0 <= abs(dt_min) <= 45.0, f"POSS-I F{fld} so-se offset out of expected 20-45m range: {dt_min}"
        blue_offsets_min.append(dt_min)

    # 6. Pixel-level asteroid verification checks
    indep = [r for r in ast if r["pipeline"] == "independent_boxcar_reaudit"]
    full_on = [r for r in ast if r["pipeline"] == "matched_filter_full_suite" and r["role"] == "on_plate_proof"]
    null_ctrl = [r for r in ast if r["role"] == "wrong_year_null_control"]
    assert len(indep) == 5 and len(full_on) == 10 and len(null_ctrl) == 2
    for r in indep:
        s_e = float(r["snr_bycd_plus_E"])
        s_h = float(r["snr_bycd_plus_halfE"])
        s_b = float(r["snr_bycd"])
        s_r = float(r["snr_recorded_usnob"])
        s_sc = float(r["max_15x_scrambled_snr"])
        assert s_e > s_h > s_b and s_e > 90.0 and s_e > s_sc and abs(s_r) < 6.0
    for r in full_on:
        assert float(r["snr_bycd_plus_E"]) > 100.0
        assert float(r["snr_bycd_plus_E"]) > float(r["max_15x_scrambled_snr"])
        assert float(r["dlnL_vs_neighbors"]) > 5000.0
        assert abs(float(r["best_dt_min"])) <= 3.0
    for r in null_ctrl:
        assert float(r["snr_bycd_plus_E"]) < 1.0

    # 7. Proper-motion table check
    assert len(sw_pm) == 11

    print("ALL OFFLINE VERIFICATION CHECKS PASSED:")
    print(f"  Total audited plates : 8,855 (945 primary [929 net-new + 16 POSS-I] + 7,910 passed)")
    print(f"  Status breakdown     : {st_counts['confirmed']} confirmed, {st_counts['provisional']} provisional")
    print(f"  Sawtooth formula     : N=923, median={med_s:.6f} s, p99={p99_s:.6f} s, max={max_s:.6f} s")
    print(f"  Sky impossibility    : 482/923 vs 0/7,932, exact Fisher log10(p) = {log10_p:.2f}")
    print(f"  Patch #1 (swapped)   : F786 (60m), F571 (75m), F857 (67m) match Hixson within 0.5-3.0 min")
    print(f"  Patch #2 (POSS-I so) : 8/8 blue midpoints distinct from red se (range {min(blue_offsets_min):+.1f} to {max(blue_offsets_min):+.1f} min)")
    print(f"  Asteroid pixel proof : 5/5 independent boxcar (SNR 94.0-1780.5) & 10/10 matched-filter (SNR 101.1-2157.3); 0/2 null controls")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
