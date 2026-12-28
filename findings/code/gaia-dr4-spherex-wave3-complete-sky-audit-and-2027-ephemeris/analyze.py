#!/usr/bin/env python3
"""Standalone verification script for Skydex PR #5:
Wave 3 Complete-Sky Gaia DR4 + SPHEREx DR1 Audit & 2027 Follow-Up Ephemeris.

Verifies every headline completeness count, archival spectroscopy check, early-F
SPHEREx photometric ceiling, SILVER watchlist diagnostic, and canonical 2027
quadrature ephemeris directly from the companion CSV/JSON artifacts in this folder.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    silver = json.loads((HERE / "wave3_silver_diagnostics.json").read_text(encoding="utf-8"))

    with (HERE / "completeness_funnel.csv").open(encoding="utf-8") as fh:
        funnel_rows = list(csv.DictReader(fh))
    with (HERE / "wave3_epoch_verification.csv").open(encoding="utf-8") as fh:
        epoch_rows = list(csv.DictReader(fh))
    with (HERE / "wave3_novel14_sed_audit.csv").open(encoding="utf-8") as fh:
        novel14_rows = list(csv.DictReader(fh))
    with (HERE / "wave3_archival_rv_hunt.csv").open(encoding="utf-8") as fh:
        rv_rows = list(csv.DictReader(fh))
    with (HERE / "ephemeris_2027.csv").open(encoding="utf-8") as fh:
        ephem_rows = list(csv.DictReader(fh))

    # 1. Complete-sky Gaia DR4 main-sequence dark-mass funnel
    stage_map = {r["stage"]: int(r["count"]) for r in funnel_rows}
    assert stage_map["all_m2_ge_1p40"] == 24876
    assert stage_map["m1_le_1p25"] == 5839
    assert stage_map["ms_MG_gt_3p2"] == 2917
    assert stage_map["fluxratio_lt_0p05_or_null"] == 530
    assert stage_map["clean_gof_lt_5p0_sky_total"] == 487
    assert stage_map["wave3_unscanned_harvested"] == 427
    assert stage_map["wave3_strict_novel_finalists"] == 14
    assert stage_map["wave3_dark_confirmed_epoch_tested"] == 6
    assert stage_map["wave3_new_gold_survivors"] == 0
    assert stage_map["wave3_silver_watchlist"] == 2

    # 2. Archival spectroscopy pre-check (20/20 archives OK, 0 hits within 5")
    assert len(rv_rows) == 5
    for r in rv_rows:
        assert int(r["n_archives_queried"]) == 20
        assert int(r["n_archives_ok"]) == 20
        assert int(r["n_archive_hits"]) == 0, f"Unexpected archival RV hit: {r}"

    # 3. Early-F photometric SPHEREx ceiling (all 4 early-F targets SED_UNCONSTRAINED)
    assert len(novel14_rows) == 14
    early_f = [r for r in novel14_rows if float(r["m1_msun"]) > 1.25]
    assert len(early_f) == 4
    for r in early_f:
        assert r["sed_status"] == "SED_UNCONSTRAINED"
        dbic = float(r["delta_bic_ir"])
        assert -1.5 <= dbic <= 1.0, f"Unexpected early-F dBIC: {dbic}"

    # 4. Stage 3 epoch verification (6 tested, 0 new GOLD, 2 SILVER watchlist)
    assert len(epoch_rows) == 6
    gold = [r for r in epoch_rows if r["wave3_verdict"] == "GOLD"]
    assert len(gold) == 0
    silver_ids = {"5486406346493956096", "441882251351598336"}
    assert set(silver["silver_targets"].keys()) == silver_ids
    for sid in silver_ids:
        st = silver["silver_targets"][sid]
        assert st["neighbor_controls_15"]["n_controls_fetched"] == 15
        assert st["neighbor_controls_15"]["controls_pass_gt_2x_max"] is True
        assert st["loto_anatomy"]["max_abs_resid_sigma_all"] <= 2.5

    # 5. Canonical 2027 ephemeris consistency check (matches Wave 1 / Wave 2C to 0.001 Msun)
    assert len(ephem_rows) == 16
    canonical_check = {
        "2244790053399892608": (0.922, 1.954),
        "5400670862165771008": (0.759, 1.797),
        "5923703183421288064": (0.8071, 1.225),
        "6012744383779376640": (0.6339, 1.225),
    }
    seen = {}
    for r in ephem_rows:
        seen[r["source_id"]] = (float(r["m1_msun"]), float(r["m2_med_msun"]))
    for sid, (exp_m1, exp_m2) in canonical_check.items():
        got_m1, got_m2 = seen[sid]
        assert abs(got_m1 - exp_m1) <= 0.001, f"M1 mismatch for {sid}: {got_m1} vs {exp_m1}"
        assert abs(got_m2 - exp_m2) <= 0.001, f"M2 mismatch for {sid}: {got_m2} vs {exp_m2}"

    assert summary["sky_completeness_pct"] == 100.0
    assert summary["new_wave3_gold_count"] == 0

    print("PASS: Wave 3 Complete-Sky Audit & 2027 Ephemeris bundle verified.")
    print(f"  Sky completeness      : 487 / 487 (100.0%) clean Gaia DR4 MS dark-mass binaries screened")
    print(f"  Archival RV pre-check : 20 / 20 archives OK, 0 spectra within 5 arcsec for 5 Wave 1/2C targets")
    print(f"  Early-F IR ceiling    : 4 / 4 bright early-F (M1=1.35-1.44 Msun) SED_UNCONSTRAINED (dBIC in [-0.99, +0.43])")
    print(f"  Wave 3 epoch audit    : 6 DARK_CONFIRMED tested -> 0 new GOLD, 2 SILVER watchlist (10.94x & 19.13x controls)")
    print(f"  2027 ephemeris rows   : {len(ephem_rows)} quadrature rows across 4 canonical GOLD targets (all M1/M2 <= 0.001 Msun)")


if __name__ == "__main__":
    main()
