#!/usr/bin/env python3
"""Pure-stdlib offline verifier for follow-up raw-epoch-rvs-veto-and-blind-cone."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def binomial_cdf_exact(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i)) for i in range(k + 1))


def clopper_pearson_95(k: int, n: int) -> tuple[float, float]:
    """Exact two-sided 95% Clopper-Pearson confidence interval using pure-stdlib bisection."""
    alpha = 0.05
    if k == 0:
        lo = 0.0
    else:
        a, b = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (a + b)
            # P(X >= k) = 1 - P(X <= k - 1) == alpha / 2
            p_ge = 1.0 - binomial_cdf_exact(k - 1, n, mid)
            if p_ge < alpha / 2.0:
                a = mid
            else:
                b = mid
        lo = 0.5 * (a + b)

    if k == n:
        hi = 1.0
    else:
        a, b = 0.0, 1.0
        for _ in range(80):
            mid = 0.5 * (a + b)
            # P(X <= k) == alpha / 2
            p_le = binomial_cdf_exact(k, n, mid)
            if p_le > alpha / 2.0:
                a = mid
            else:
                b = mid
        hi = 0.5 * (a + b)
    return lo, hi


def main() -> None:
    summary = json.loads((HERE / "summary.json").read_text(encoding="utf-8"))
    csv_path = HERE / "audit.csv"
    actual_sha = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    assert actual_sha == summary["sha256_audit_csv"], (
        f"SHA-256 mismatch on audit.csv: {actual_sha} != {summary['sha256_audit_csv']}"
    )

    with csv_path.open(encoding="utf-8", newline="") as fp:
        rows = list(csv.DictReader(fp))
    assert len(rows) == 31, f"Expected 31 audited rows, got {len(rows)}"

    # 1. Verify 46,045 -> 31,714 -> 7 strict non-NSS RVS waterfall & 26/61 SNR>=5 denominator
    wf = summary["gaia_dr4_rvs_waterfall"]
    assert wf["n_rvs_initial_pool"] == 46045
    assert (
        wf["n_rvs_initial_pool"]
        - wf["rej_bad_astrometry_or_blend"]
        - wf["rej_parallax_bias_collapse"]
        == wf["pass_astrometry_and_bias"]
        == 31714
    )
    assert (
        wf["pass_astrometry_and_bias"]
        - wf["rej_rv_single_outlier_prob"]
        - wf["rej_low_rvs_snr"]
        - wf["rej_sb2_or_few_transits"]
        - wf["rej_nss_binary"]
        - wf["rej_qso_galaxy"]
        == wf["strict_non_nss_survivors"]
        == 7
    )
    assert wf["snr5_audit_pool_raw_audited"] + wf["snr5_audit_pool_unstreamed"] == wf["snr5_audit_pool_total"] == 61

    # 2. Verify 26/26 raw-epoch RVS veto (19 + 4 + 3 = 26, 0 real survivors)
    rvs_rows = [r for r in rows if r["channel"].startswith("RVS_")]
    assert len(rvs_rows) == 26
    assert sum(1 for r in rvs_rows if r["channel"] == "RVS_strict") == 8
    assert sum(1 for r in rvs_rows if r["channel"] == "RVS_snr5_other") == 18
    assert sum(1 for r in rvs_rows if r["rvs_rest_confirmed"] == "True") == 0

    modes: dict[str, int] = {}
    for r in rvs_rows:
        modes[r["verdict"]] = modes.get(r["verdict"], 0) + 1
    expected_modes = {
        "M3_rvs_zero_valid_transits": 19,
        "M3_rvs_epoch_scatter_or_sb1": 4,
        "M3_rvs_catastrophic_epoch_mismatch": 3,
    }
    assert modes == expected_modes == summary["raw_epoch_audit"]["failure_modes"], f"Unexpected RVS failure modes: {modes}"
    assert sum(modes.values()) == 26

    # 3. Verify corrected D6-1 / D6-2 / D6-3 Gaia DR4 source IDs & open lead in BOTH CSV and JSON
    expected_d6 = {
        5805243926609660032: ("D6-1", "M4_known_D6-1", 1693.6),
        1798008584396457088: ("D6-2", "M4_known_D6-2", 1014.7),
        2156908318076164224: ("D6-3", "M4_known_D6-3", 2725.2),
    }
    norv_rows = {int(r["source_id"]): r for r in rows if r["channel"] == "NORV_vtan1000"}
    assert len(norv_rows) == 5
    for sid, (_, expected_verdict, expected_vtan) in expected_d6.items():
        assert sid in norv_rows, f"Missing D6 source_id {sid}"
        assert norv_rows[sid]["verdict"] == expected_verdict, (
            f"Wrong D6 label for {sid}: {norv_rows[sid]['verdict']} != {expected_verdict}"
        )
        assert abs(float(norv_rows[sid]["v_tot_corr"]) - expected_vtan) < 0.1

    json_d6 = {int(d["source_id"]): d for d in summary["raw_epoch_audit"]["known_d6_recovered"]}
    assert set(json_d6.keys()) == set(expected_d6.keys())
    for sid, (expected_name, _, expected_vtan) in expected_d6.items():
        assert json_d6[sid]["name"] == expected_name
        assert abs(json_d6[sid]["v_tan_corr_kms"] - expected_vtan) < 0.1

    assert norv_rows[6808422839550344320]["verdict"] == "OPEN_LEAD_NEEDS_SPECTRUM"
    assert norv_rows[6080324938269559552]["verdict"] == "M2_parallax_tail_halo_subdwarf"

    # 4. Verify 50/60 = 83.33% in-box completeness, exact CP95 CIs, 0/111 controls, and Sigma_95 = 8.714e-5 deg^-2
    comp = summary["in_box_completeness_1000_3000"]
    tot_k = sum(b["recovered"] for b in comp["bins"].values())
    tot_n = sum(b["n_trials"] for b in comp["bins"].values())
    assert tot_k == 50 and tot_n == 60
    eff = tot_k / tot_n
    assert abs(eff - comp["mean_completeness"]) < 1e-4
    cp_lo, cp_hi = clopper_pearson_95(50, 60)
    assert abs(cp_lo - comp["cp95_overall"][0]) < 2e-4
    assert abs(cp_hi - comp["cp95_overall"][1]) < 2e-4

    for b in comp["bins"].values():
        blo, bhi = clopper_pearson_95(b["recovered"], b["n_trials"])
        assert abs(blo - b["cp95"][0]) < 2e-4
        assert abs(bhi - b["cp95"][1]) < 2e-4

    ctrl = summary["real_sky_negative_controls"]
    assert ctrl["n_controls"] == 111 and ctrl["false_positives_over1000"] == 0
    clo, chi = clopper_pearson_95(0, 111)
    assert abs(clo - ctrl["cp95"][0]) < 2e-4 and abs(chi - ctrl["cp95"][1]) < 2e-4

    lim = summary["qualified_upper_limit"]
    n95_raw = -math.log(0.05)
    n95_eff = n95_raw / eff
    sig95 = n95_eff / lim["sky_area_deg2"]
    assert abs(n95_raw - lim["n95_poisson_raw"]) < 1e-4
    assert abs(n95_eff - lim["n95_completeness_corrected"]) < 1e-3
    assert abs(sig95 - lim["sigma95_deg2_in_box"]) / sig95 < 5e-4

    # 5. Verify analytic |RV| = 1,000 km/s blind-cone table from first principles
    vis = summary["analytic_rvs_blind_cone_visibility"]
    for v_kms in (1100, 1250, 1500, 2000, 2500, 3000):
        row = vis[f"{v_kms}_kms"]
        f_vtan = math.sqrt(1.0 - (1000.0 / v_kms) ** 2)
        f_le16 = min(1.0, max(1000.0 / v_kms, f_vtan))
        blind = 1.0 - f_le16
        assert abs(row["f_vis_G_le_16_rvs_plus_vtan"] - f_le16) < 2e-4
        assert abs(row["blind_cone_G_le_16"] - blind) < 2e-4
        assert abs(row["f_vis_G_gt_16_vtan_only"] - f_vtan) < 2e-4

    print("VERIFIED follow-up raw-epoch-rvs-veto-and-blind-cone:")
    print(f"  audit.csv SHA-256: {actual_sha}")
    print("  DR4 RVS waterfall: 46,045 -> 31,714 -> 7 strict non-NSS (26/61 SNR>=5 raw-audited)")
    print("  Raw-epoch RVS veto: 26/26 (19 zero-transit + 4 epoch-scatter + 3 cat-vs-epoch mismatch -> 0 survivors)")
    print("  Blind D6 controls: D6-1 (5805243926609660032), D6-2 (1798008584396457088), D6-3 (2156908318076164224)")
    print(f"  In-box completeness: 50/60 = {eff*100:.2f}% (CP95 [{cp_lo*100:.2f}%, {cp_hi*100:.2f}%]); 0/111 real-sky FP")
    print(f"  Qualified 95% CL limit: N_95 < {n95_eff:.3f}, Sigma_95 < {sig95:.3e} deg^-2")
    print("  Analytic |RV|=1,000 km/s blind cone (G<=16): 25.5% at 1,500 km/s, 13.4% at 2,000 km/s")


if __name__ == "__main__":
    main()
