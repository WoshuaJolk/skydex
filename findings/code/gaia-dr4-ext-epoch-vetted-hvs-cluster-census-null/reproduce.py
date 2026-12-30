#!/usr/bin/env python3
"""Pure-stdlib offline verification script for gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null."""
import csv, hashlib, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent

def main():
    census = json.loads((HERE / "census_summary.json").read_text(encoding="utf-8"))
    cal = json.loads((HERE / "calibration_summary.json").read_text(encoding="utf-8"))
    csv_path = HERE / "finalists_vetted.csv"
    actual_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    assert actual_sha == census["sha256_finalists_csv"], "SHA-256 mismatch on finalists_vetted.csv"

    with csv_path.open(encoding="utf-8", newline="") as fp:
        rows = list(csv.DictReader(fp))
    assert len(rows) == census["gaia_rvs_finalists_vetted"] + census["external_leads_deep_vetted"], f"Unexpected row count: {len(rows)}"

    # Verify symmetric past vs future null ratios
    sym = census["symmetric_past_vs_future"]
    assert sym["sgra_lt1kpc_unbound_past"] == 0 and sym["sgra_lt1kpc_unbound_fut"] == 1
    r_sgra = sym["sgra_lt1kpc_past"] / sym["sgra_lt1kpc_fut"]
    r_gc = sym["gc_lt3rt_past_outside"] / sym["gc_lt3rt_fut_outside"]
    r_oc = sym["oc_lt3rt_past_outside"] / sym["oc_lt3rt_fut_outside"]
    assert 0.90 < r_sgra < 1.15 and 0.95 < r_gc < 1.20 and 0.85 < r_oc < 1.05

    # Verify zero confirmed discoveries & calibrated negative controls
    assert census["confirmed_new_discoveries"] == 0
    assert cal["real_negative_controls"]["n_real_controls"] == 111
    assert cal["real_negative_controls"]["fp_c1_unbound_mcm17"] == 0
    assert cal["real_negative_controls"]["fp_c1_sgra_hvs"] == 0
    n95 = -math.log(0.05)
    assert abs(n95 - census["n95_poisson_raw"]) < 1e-3

    # Verify 500-1000 km/s injection recovery bounds
    for b in ["500-650", "650-800", "800-1000"]:
        rec = cal["injection_recovery_500_1000"][b]
        assert rec["n_trials"] == 20 and 0.65 <= rec["completeness_gaia_only"] <= 0.90

    print("VERIFIED gaia-dr4-ext-epoch-vetted-hvs-cluster-census-null:")
    print(f"  Gaia DR4 RVS: {census['gaia_dr4_rvs_total']:,} total -> {census['gaia_dr4_clean_6d_poe4']:,} clean 6D ({census['gaia_dr4_clean_6d_faint_g155']:,} at G>=15.5)")
    print(f"  External high-RV: {census['external_highrv_harvest_total']:,} -> {census['external_gaia_dr4_matched']:,} DR4 matches ({census['external_novel_clean_6d']:,} novel clean 6D)")
    print(f"  Symmetric past/future ratios: SgrA*={r_sgra:.2f}, GC={r_gc:.2f}, OC={r_oc:.2f}; unbound SgrA* past:fut = 0:1")
    print(f"  Audited finalists: {len(rows)} rows (SHA-256 OK); confirmed new = 0; open leads = {len(census['open_followup_leads'])}")
    print(f"  Controls: 0/{cal['real_negative_controls']['n_real_controls']} FP (95% CP < {cal['real_negative_controls']['fp_c1_unbound_mcm17_cp95'][1]*100:.2f}%); N_95_raw = {n95:.2f}")

if __name__ == "__main__":
    main()
