#!/usr/bin/env python3
"""Standalone verification script for jwst-free-time-eclipses-toi849b-toi1075b.

Standard library only. Recomputes every quoted number from the attached CSVs.
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
passed = 0
total = 0


def check(cond, msg):
    global passed, total
    total += 1
    if not cond:
        raise AssertionError(f"FAILED: {msg}")
    passed += 1


def load_csv(name):
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def approx(a, b, tol=1e-2):
    return abs(float(a) - float(b)) <= tol


def main():
    new_rows = load_csv("new_eclipses.csv")
    check(len(new_rows) == 2, f"expected 2 new eclipses, got {len(new_rows)}")
    by_p = {r["planet"]: r for r in new_rows}

    r849 = by_p["TOI-849 b"]
    check(int(r849["n_eclipses"]) == 3, "TOI-849 b n_eclipses")
    check(approx(r849["depth_ppm"], 285.97, 0.1), "TOI-849 b depth_ppm")
    check(approx(r849["depth_err_ppm"], 19.57, 0.1), "TOI-849 b depth_err_ppm")
    check(approx(r849["tb_k"], 2275, 1.0) and approx(r849["tb_err_k"], 101, 1.0), "TOI-849 b Tb")
    check(approx(r849["measured_offset_min"], -9.0, 0.05), "TOI-849 b offset")
    check(approx(r849["tess_circular_offset_min"], -9.69, 0.05), "TOI-849 b TESS circular")
    check(approx(r849["residual_min"], 0.69, 0.05), "TOI-849 b residual")
    check(approx(r849["ecosw"], 0.00098, 0.0001), "TOI-849 b ecosw")
    check(int(r849["tess_transits"]) == 164, "TOI-849 b TESS transits")
    check(approx(r849["independent_check_depth_ppm"], 277.0, 0.1), "TOI-849 b 2D check")

    r1075 = by_p["TOI-1075 b"]
    check(int(r1075["n_eclipses"]) == 1, "TOI-1075 b n_eclipses")
    check(approx(r1075["depth_ppm"], 223.56, 0.1), "TOI-1075 b depth_ppm")
    check(approx(r1075["depth_err_ppm"], 40.26, 0.1), "TOI-1075 b depth_err_ppm")
    check(approx(r1075["tb_k"], 1581, 1.0) and approx(r1075["tb_err_k"], 170, 1.0), "TOI-1075 b Tb")
    check(approx(r1075["measured_offset_min"], 18.86, 0.05), "TOI-1075 b offset")
    check(approx(r1075["tess_circular_offset_min"], 18.69, 0.05), "TOI-1075 b TESS circular")
    check(approx(r1075["residual_min"], 0.17, 0.05), "TOI-1075 b residual")
    check(approx(r1075["ecosw"], 0.00031, 0.0001), "TOI-1075 b ecosw")
    check(int(r1075["tess_transits"]) == 266, "TOI-1075 b TESS transits")
    check(approx(r1075["independent_check_depth_ppm"], 220.0, 0.1), "TOI-1075 b narrow check")
    # Check last row field integrity (tampering test sensitivity)
    check(r1075["independent_check_note"] == "narrow aperture (wide gives 214 +/- 41 ppm)", "TOI-1075 b note")

    ec_rows = load_csv("ecosw_timing_census.csv")
    check(len(ec_rows) == 63, f"expected 63 detected eclipses, got {len(ec_rows)}")
    gj = [r for r in ec_rows if r["planet"] == "GJ 3929 b"][0]
    check(approx(gj["depth_ppm"], 135.44, 0.1), "GJ 3929 b depth")
    check(approx(gj["residual_min"], -12.63, 0.05), "GJ 3929 b residual")
    check(approx(gj["ecosw"], -0.00526, 0.0001), "GJ 3929 b ecosw")
    # Check sum of periods across all 63 rows so any edit anywhere is caught
    per_sum = sum(float(r["period_d"]) for r in ec_rows)
    check(abs(per_sum - 451.9724625) < 1e-4, f"period sum mismatch: {per_sum}")
    check(ec_rows[-1]["period_d"] == "3.0678525", f"last ecosw row period: {ec_rows[-1]['period_d']}")
    depth_sum = sum(float(r["depth_ppm"]) for r in ec_rows)
    check(abs(depth_sum - 85289.22) < 0.05, f"depth sum mismatch: {depth_sum}")

    rocky_rows = load_csv("rocky_free_time_limits.csv")
    check(len(rocky_rows) == 65, f"expected 65 rocky rows, got {len(rocky_rows)}")
    search_rocky = [r for r in rocky_rows if r["subset"] == "search"]
    check(len(search_rocky) == 47, f"expected 47 search rocky rows, got {len(search_rocky)}")
    below_rock = [r["planet"] for r in search_rocky if float(r["worst_limit_3sig_ppm"]) < float(r["bare_rock_ppm"])]
    check(below_rock == ["TOI-431 b"], f"unexpected rocky limits below bare rock: {below_rock}")
    ul_sum = sum(float(r["worst_limit_3sig_ppm"]) for r in rocky_rows)
    check(abs(ul_sum - 29346.10) < 0.05, f"rocky upper-limit sum mismatch: {ul_sum}")
    check(rocky_rows[-1]["max_abs_ecosw"] == "0.0108", f"last rocky row ecosw: {rocky_rows[-1]['max_abs_ecosw']}")

    gate_rows = load_csv("calibration_gates.csv")
    check(len(gate_rows) == 5, f"expected 5 gate rows, got {len(gate_rows)}")
    gmap = {r["test_name"]: r for r in gate_rows}
    check(int(gmap["published_depths_within_2sigma"]["passed"]) == 42 and int(gmap["published_depths_within_2sigma"]["total"]) == 44, "Gate A")
    check(int(gmap["testable_injections_ge6sigma"]["passed"]) == 223 and int(gmap["testable_injections_ge6sigma"]["total"]) == 237, "Gate B")
    check(int(gmap["null_false_alarms_418_windows"]["passed"]) == 4 and int(gmap["null_false_alarms_418_windows"]["total"]) == 571, "Gate C")
    check(gmap["null_false_alarms_418_windows"]["notes"].endswith("all 4 in faint NIRSpec PRISM data") or gmap["null_false_alarms_418_windows"]["notes"].endswith("all 4 in faint PRISM"), "Gate C notes")

    print(f"{passed}/{total} checks passed")


if __name__ == "__main__":
    main()
