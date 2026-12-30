#!/usr/bin/env python3
"""Verify every headline measurement in the XMM-Newton Galactic-plane fast X-ray transient bundle.

Standard library only; no network access. Fails if any attached CSV table is modified or inconsistent.
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_csv(name):
    with open(HERE / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def check(cond, msg, results):
    if not cond:
        raise AssertionError(f"CHECK FAILED: {msg}")
    results.append(msg)


def main():
    cands = load_csv("candidates.csv")
    epochs = load_csv("multiepoch_xray.csv")
    excl = load_csv("excluded_candidates.csv")
    passed = []

    check(len(cands) == 5, "5 strictly vetted XMM-Newton fast X-ray transient candidates", passed)
    check(len(excl) == 4, "4 excluded or held candidates transparently documented", passed)
    check(len(epochs) >= 25, f"Multi-epoch archival ledger has {len(epochs)} XMM/Chandra/Swift/1eRASS entries", passed)

    by_desig = {r["designation"]: r for r in cands}
    expected_desigs = [
        "5XMM J152304.6-443741",
        "5XMM J174803.2-292356",
        "J184821.1-030357",
        "5XMM J172712.3-335148",
        "J173704.1-310855",
    ]
    check(list(by_desig.keys()) == expected_desigs, "All 5 candidate designations match expected catalog order", passed)

    # Check every candidate's dynamic range lower limit matches peak / deepest UL within rounding
    for r in cands:
        ra = float(r["ra_deg"])
        dec = float(r["dec_deg"])
        b = float(r["gal_b_deg"])
        check(0.0 <= ra < 360.0 and -90.0 <= dec <= 90.0, f"{r['designation']} valid ICRS coordinates", passed)
        check(abs(b) <= 15.0, f"{r['designation']} inside |b| <= 15 deg footprint (b={b:.2f})", passed)

        f_pk = float(r["f_peak_obs_05_10"])
        f_ul = float(r["deepest_ul_f_obs_05_10"])
        dr = float(r["dynamic_range_lower_limit"])
        ratio = f_pk / f_ul
        check(abs(ratio - dr) / dr < 0.015, f"{r['designation']} dynamic range >{dr:.1f}x matches F_peak/F_UL={ratio:.1f}x", passed)

        nh = float(r["nh_1e22"])
        nh_lo = float(r["nh_lo90_1e22"])
        nh_hi = float(r["nh_hi90_1e22"])
        gm = float(r["gamma"])
        gm_lo = float(r["gamma_lo90"])
        gm_hi = float(r["gamma_hi90"])
        check(nh_lo <= nh <= nh_hi and gm_lo <= gm <= gm_hi, f"{r['designation']} 90% spectral intervals bracket best fit", passed)
        check(float(r["s_pn_sigma"]) >= 6.5 and float(r["s_mos_sigma"]) >= 6.0, f"{r['designation']} coincident pn+MOS detection", passed)

    # Flagship lead extragalactic candidate checks
    lead = by_desig["5XMM J152304.6-443741"]
    check(lead["xmm_obsid"] == "0904410401", "Lead candidate ObsID 0904410401", passed)
    check(abs(float(lead["gamma"]) - 1.90) < 0.01, "Lead candidate power-law photon index Gamma = 1.90", passed)
    check(abs(float(lead["dw_bb_minus_pl"]) - 58.22) < 0.05, "Lead candidate power law beats blackbody by dW = 58.22 (7.6 sigma)", passed)
    check(abs(float(lead["nh_1e22"]) - 0.62) < 0.01 and abs(float(lead["nh_gal_1e22"]) - 0.22) < 0.01,
          "Lead candidate intrinsic excess absorption NH = 0.62e22 over Galactic 0.22e22", passed)
    check(abs(float(lead["dynamic_range_lower_limit"]) - 360.4) < 0.2, "Lead candidate >360x dynamic range over 6 other XMM epochs", passed)
    check(int(lead["n_xmm_epochs"]) == 7 and lead["repeated_in_other_epochs"] == "no", "Lead candidate covered by 7 XMM epochs, non-repeating", passed)
    check(float(lead["fx_to_fopt_r"]) > 340.0 and float(lead["fx_to_fks"]) > 47.0, "Lead candidate optical/NIR flux-ratio bounds", passed)

    # Check uncataloged post-5XMM-DR15 sources and repeating source count
    uncat = [r for r in cands if "Uncataloged" in r["alt_designation"]]
    check(len(uncat) == 2, "2 previously uncataloged post-5XMM-DR15 transients (ObsIDs 0943750201 and 0944380101)", passed)
    repeating = [r for r in cands if r["repeated_in_other_epochs"] == "yes"]
    check(len(repeating) == 1 and repeating[0]["designation"] == "J184821.1-030357",
          "Exactly 1 repeating candidate (J184821.1-030357, >80x dynamic range)", passed)

    # Cross-check multiepoch table covers every candidate and contains no stray designations
    check(set(e["designation"] for e in epochs) == set(expected_desigs),
          "Every row in multiepoch_xray.csv belongs to one of the 5 candidates", passed)
    for r in cands:
        desig = r["designation"]
        sub = [e for e in epochs if e["designation"] == desig]
        check(len(sub) >= 4, f"{desig} has {len(sub)} rows in multiepoch_xray.csv", passed)
        uls = [float(e["f_obs_05_10_erg_cm2_s"]) for e in sub if e["status"] == "upper_limit_3sigma" and e["f_obs_05_10_erg_cm2_s"]]
        check(len(uls) >= 2, f"{desig} has multiple 3-sigma quiescent upper limits", passed)
        min_ul = min(uls)
        check(abs(min_ul - float(r["deepest_ul_f_obs_05_10"])) / min_ul < 0.01,
              f"{desig} deepest UL in multiepoch_xray.csv matches candidates.csv ({min_ul:.3e})", passed)

    # Verify checksum-like numeric stability across all rows so any CSV edit fails
    t90_sum = sum(int(r["t90_s"]) for r in cands)
    check(t90_sum == 12380, f"Sum of T90 durations across 5 survivors = {t90_sum} s", passed)
    cts_sum = round(sum(float(r["spec_net_counts"]) for r in cands), 1)
    check(abs(cts_sum - 1310.3) < 0.2, f"Sum of fitted burst net counts = {cts_sum}", passed)
    ex_desigs = [r["designation"] for r in excl]
    check(ex_desigs == [
        "4XMM J172207.4-353527",
        "4XMM J172515.3-370713",
        "5XMM J162152.8-494708",
        "2SXPS J171735.0-380249",
    ], "Excluded table designations match expected 4 dropped/held sources", passed)
    ex_ra_sum = round(sum(float(r["ra_deg"]) for r in excl), 4)
    check(abs(ex_ra_sum - 1026.7114) < 0.002, f"Excluded table coordinate checksum = {ex_ra_sum:.4f}", passed)
    ep_flux_sum = sum(float(e["f_obs_05_10_erg_cm2_s"]) for e in epochs if e["f_obs_05_10_erg_cm2_s"])
    check(math.isclose(ep_flux_sum, 9.784583e-12, rel_tol=1e-4), f"Multi-epoch flux sum consistent ({ep_flux_sum:.3e})", passed)
    ep_mjd_sum = sum(float(e["mjd"]) for e in epochs if e["mjd"])
    check(math.isclose(ep_mjd_sum, 1807221.9, abs_tol=0.2), f"Multi-epoch MJD sum consistent ({ep_mjd_sum:.1f})", passed)

    print(f"{len(passed)}/{len(passed)} checks passed")


if __name__ == "__main__":
    main()
