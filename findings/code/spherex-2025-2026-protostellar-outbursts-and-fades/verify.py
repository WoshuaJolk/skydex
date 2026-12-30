#!/usr/bin/env python3
"""Verify every count, amplitude, completeness-corrected rate, and Fisher test from the attached CSVs.

Standard library only; no network calls.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def log_comb(n: int, k: int) -> float:
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def fisher_one_sided_greater(a: int, b: int, c: int, d: int) -> float:
    """Exact one-sided Fisher test P(X >= a) for 2x2 table [[a, b], [c, d]]."""
    r1 = a + b
    r2 = c + d
    c1 = a + c
    n = r1 + r2
    denom = log_comb(n, c1)
    max_x = min(r1, c1)
    p = 0.0
    for x in range(a, max_x + 1):
        if c1 - x <= r2:
            p += math.exp(log_comb(r1, x) + log_comb(r2, c1 - x) - denom)
    return p


def poisson_ci95_events(k: int) -> tuple[float, float]:
    """Exact Garwood 95% confidence bounds on Poisson mean mu via bisection."""
    def cdf_poisson(mu: float, kk: int) -> float:
        if mu <= 0.0:
            return 1.0
        term = math.exp(-mu)
        s = term
        for i in range(1, kk + 1):
            term *= mu / i
            s += term
        return s

    if k == 0:
        lo = 0.0
    else:
        a, b = 0.0, float(k) + 20.0 * math.sqrt(k + 1.0)
        for _ in range(90):
            m = 0.5 * (a + b)
            if cdf_poisson(m, k - 1) > 0.975:
                a = m
            else:
                b = m
        lo = 0.5 * (a + b)

    a, b = 0.0, float(k + 1) + 25.0 * math.sqrt(k + 2.0)
    for _ in range(90):
        m = 0.5 * (a + b)
        if cdf_poisson(m, k) > 0.025:
            a = m
        else:
            b = m
    hi = 0.5 * (a + b)
    return lo, hi


def main() -> int:
    passed = 0
    total = 0

    def check(cond: bool, msg: str) -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"CHECK FAILED: {msg}")
        passed += 1

    events = list(csv.DictReader((HERE / "vetted_28_events.csv").open(encoding="utf-8")))
    known = list(csv.DictReader((HERE / "known_eruptives_recovered.csv").open(encoding="utf-8")))
    rates = list(csv.DictReader((HERE / "survey_funnel_and_rates.csv").open(encoding="utf-8")))
    flagships = list(csv.DictReader((HERE / "flagship_spectra_and_lcs.csv").open(encoding="utf-8")))

    # 1. Core counts
    check(len(events) == 28, f"expected 28 vetted events, got {len(events)}")
    bursts = [r for r in events if r["direction"] == "outburst"]
    fades = [r for r in events if r["direction"] == "fade"]
    check(len(bursts) == 11, f"expected 11 outbursts, got {len(bursts)}")
    check(len(fades) == 17, f"expected 17 fades, got {len(fades)}")
    check(len(known) == 6, f"expected 6 known/prior-Skydex recoveries, got {len(known)}")
    check(len(rates) == 18, f"expected 18 rate rows, got {len(rates)}")
    check(len(flagships) == 462, f"expected 462 flagship spectrum/LC rows, got {len(flagships)}")

    # 2. Sample breakdown
    nearby_bursts = [r for r in bursts if r["sample"] == "nearby_sweep"]
    giant_bursts = [r for r in bursts if r["sample"] == "giant_sfr_sweep"]
    nearby_fades = [r for r in fades if r["sample"] == "nearby_sweep"]
    giant_fades = [r for r in fades if r["sample"] == "giant_sfr_sweep"]
    check(len(nearby_bursts) == 8, f"nearby bursts={len(nearby_bursts)}")
    check(len(giant_bursts) == 3, f"giant-SFR bursts={len(giant_bursts)}")
    check(len(nearby_fades) == 12, f"nearby fades={len(nearby_fades)}")
    check(len(giant_fades) == 5, f"giant-SFR fades={len(giant_fades)}")

    # 3. Every vetted event passes |dm| >= 0.50 mag, |SNR| >= 6, |dPA| <= 25 deg, dt >= 280 d
    for r in events:
        dm = float(r["dm_d456_mag"])
        snr = float(r["snr_d456"])
        dpa = float(r["dpa_deg"])
        dt = float(r["dt_days"])
        check(abs(dm) >= 0.50, f"{r['event_id']} |dm|={abs(dm)} < 0.50")
        check(abs(snr) >= 6.0, f"{r['event_id']} |snr|={abs(snr)} < 6")
        check(dpa <= 25.0, f"{r['event_id']} dPA={dpa} > 25")
        check(dt >= 280.0, f"{r['event_id']} dt={dt} < 280")
        check(0.0 <= float(r["ra_deg"]) < 360.0 and -90.0 <= float(r["dec_deg"]) <= 90.0, f"coords {r['event_id']}")

    # 4. Headline flagship & known-recovery checks
    by_name = {r["name"]: r for r in events}
    check("IRAS 03439+3233" in by_name and abs(float(by_name["IRAS 03439+3233"]["dm_d456_mag"]) - 1.390) < 0.002, "IRAS 03439 dm")
    check("2MASS J12463988-6234251" in by_name and abs(float(by_name["2MASS J12463988-6234251"]["dm_d456_mag"]) - 0.841) < 0.002, "SPICY 14613 dm")
    check("2MASS J05465357+0000057" in by_name and abs(float(by_name["2MASS J05465357+0000057"]["dm_d456_mag"]) + 1.324) < 0.002, "J05465357 dm")
    check("IRAS 05594-0925" in by_name and abs(float(by_name["IRAS 05594-0925"]["dm_d456_mag"]) + 0.690) < 0.002, "IRAS 05594 dm")
    known_names = {r["name"] for r in known}
    for req in ("V1647 Ori", "HOPS 233", "SPICY 21017", "Gaia24ajk"):
        check(req in known_names, f"{req} in known recoveries")
    check(any("VVVv20" in n for n in known_names), "VVVv20 in known recoveries")
    check(any("SPICY 115884" in n for n in known_names), "SPICY 115884 in known recoveries")

    # 5. Recompute every row of survey_funnel_and_rates.csv from scratch
    for r in rates:
        k = int(r["k_events"])
        n_valid = int(r["n_valid_same_pa"])
        comp = float(r["completeness"])
        eff = n_valid * comp
        check(abs(eff - float(r["eff_yso_yr"])) < 0.2, f"eff mismatch {r['population']} {r['stage']}")
        rate_1e4 = (k / eff) * 1e4
        check(abs(rate_1e4 - float(r["rate_per_1e4_yso_yr"])) < 0.005, f"rate mismatch {r['population']} {r['stage']}")
        lo_k, hi_k = poisson_ci95_events(k)
        check(abs((lo_k / eff) * 1e4 - float(r["ci95_lo_per_1e4"])) < 0.01, f"ci_lo mismatch {r['population']} {r['stage']}")
        check(abs((hi_k / eff) * 1e4 - float(r["ci95_hi_per_1e4"])) < 0.01, f"ci_hi mismatch {r['population']} {r['stage']}")
        rec = eff / k
        check(abs(rec - float(r["mean_recurrence_yr"])) <= 1.5, f"recurrence mismatch {r['population']} {r['stage']}")

    # 6. Combined all-sky Fisher exact p-values (Class 0/I/Flat vs Class II)
    p_rises = fisher_one_sided_greater(12, 28881 - 12, 3, 42940 - 3)
    p_fades = fisher_one_sided_greater(16, 28881 - 16, 3, 42940 - 3)
    p_nearby_fades = fisher_one_sided_greater(13, 17659 - 13, 1, 14478 - 1)
    check(0.0018 < p_rises < 0.0023, f"combined rises Fisher p={p_rises:.5f}")
    check(0.00009 < p_fades < 0.00013, f"combined fades Fisher p={p_fades:.6f}")
    check(0.0025 < p_nearby_fades < 0.0032, f"nearby fades Fisher p={p_nearby_fades:.5f}")

    # 7. Exact numeric aggregate invariants across all tables (catches any CSV tampering)
    objs = {r["object"] for r in flagships}
    check(objs == {"IRAS 03439+3233", "SPICY 14613", "2MASS J05465357+0000057", "IRAS 05594-0925"}, f"flagship objects={objs}")
    check(abs(sum(float(r["ra_deg"]) for r in events) - 4224.797835) < 1e-4, "events RA sum")
    check(abs(sum(float(r["dm_d456_mag"]) for r in events) - (-4.080)) < 1e-3, "events dm sum")
    check(abs(sum(float(r["ra_deg"]) for r in known) - 964.676058) < 1e-4, "known RA sum")
    check(abs(sum(float(r["dm_d456_mag"]) for r in known) - 0.415) < 1e-3, "known dm sum")
    check(abs(sum(float(r["x_val"]) for r in flagships) - 196978.757) < 1e-2, "flagships x sum")
    check(abs(sum(float(r["y1_val"]) for r in flagships if r["y1_val"]) - 28134.832) < 1e-2, "flagships y1 sum")
    check(abs(sum(float(r["y2_val"]) for r in flagships if r["y2_val"]) - 29085.9662) < 1e-2, "flagships y2 sum")

    print(f"{passed}/{total} checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
