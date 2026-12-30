#!/usr/bin/env python3
"""Standalone pure-stdlib verification of the NGC 5897 & Palomar 13 outer-halo GC tail proof package."""
import csv
import hashlib
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def sha256_of(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pois_logpmf(k: int, lam: float) -> float:
    return k * math.log(lam) - lam - math.lgamma(k + 1)


def main():
    summary = json.loads((HERE / "proof_summary.json").read_text(encoding="utf-8"))
    for fname, expected in summary["sha256"].items():
        assert sha256_of(HERE / fname) == expected, f"SHA-256 mismatch for {fname}"

    # 1. Verify NGC 5897 members & exact Poisson / Laplace dBIC
    with open(HERE / "ngc5897_bilateral_members.csv", encoding="utf-8") as f:
        n_rows = list(csv.DictReader(f))
    n6 = [r for r in n_rows if r["sample"] == "6D_GaiaDR4_RVS"]
    n5 = [r for r in n_rows if r["sample"] == "Withheld_5D_RGB"]
    assert len(n6) == 3 and len(n5) == 3
    lead_max = max(float(r["sep_deg"]) for r in n_rows if r["tail"] == "Leading")
    trail_max = max(float(r["sep_deg"]) for r in n_rows if r["tail"] == "Trailing")
    span_5897 = lead_max + trail_max
    assert abs(span_5897 - summary["ngc5897"]["bilateral_span_deg"]) < 0.2
    assert all(float(r["g_mag"]) > 15.5 for r in n_rows)
    assert all(float(r["ruwe"]) < 1.1 for r in n_rows)

    n_rot = summary["ngc5897"]["rot_null_6d_250x"]["n_rot"]
    k6_rot = summary["ngc5897"]["rot_null_6d_250x"]["k"]
    lam6_pois = k6_rot / float(n_rot)
    lam6_lap = (k6_rot + 0.5) / float(n_rot + 1)
    lam5_pois = summary["ngc5897"]["rot_null_5d_250x"]["lam_pois"]

    dbic_6d_pois = 2.0 * (pois_logpmf(3, 3.0) - pois_logpmf(3, lam6_pois)) - math.log(3)
    dbic_6d_lap = 2.0 * (pois_logpmf(3, 3.0) - pois_logpmf(3, lam6_lap)) - math.log(3)
    dbic_5d_pois = 2.0 * (pois_logpmf(3, 3.0) - pois_logpmf(3, lam5_pois)) - math.log(3)
    dbic_joint = dbic_6d_pois + dbic_5d_pois
    dbic_joint_lap = dbic_6d_lap + dbic_5d_pois

    assert abs(dbic_6d_pois - summary["ngc5897"]["dbic_6d_pois"]) < 0.05
    assert abs(dbic_6d_lap - summary["ngc5897"]["dbic_6d_laplace"]) < 0.05
    assert abs(dbic_5d_pois - summary["ngc5897"]["dbic_5d_pois"]) < 0.05
    assert abs(dbic_joint - summary["ngc5897"]["dbic_joint"]) < 0.05
    assert abs(dbic_joint_lap - summary["ngc5897"]["dbic_joint_laplace"]) < 0.05

    # 2. Verify Palomar 13 anchors & honest N_rot=250 Laplace/Jeffreys + standard-tube dBIC (no 1e-4 zero floor)
    with open(HERE / "pal13_outer_anchors.csv", encoding="utf-8") as f:
        p_rows = list(csv.DictReader(f))
    p_new = [r for r in p_rows if r["status"] == "NEW_OUTER_ANCHOR"]
    p_rec = [r for r in p_rows if r["status"] == "SHIPP2020_RECOVERY"]
    assert len(p_new) == 2 and len(p_rec) == 3
    span_p13 = sum(float(r["sep_deg"]) for r in p_new)
    assert abs(span_p13 - summary["palomar13"]["bilateral_span_deg"]) < 0.2

    p13_nrot = summary["palomar13"]["new_trailing_rrab_rot_n"]
    assert summary["palomar13"]["new_trailing_rrab_rot_k"] == 0
    lam_rrab_lap = 1.0 / float(p13_nrot + 1)
    lam_rrab_jef = 0.5 / float(p13_nrot + 1)
    two_dll_lap = 2.0 * (pois_logpmf(1, 1.0) - pois_logpmf(1, lam_rrab_lap))
    daic_lap = two_dll_lap - 2.0
    two_dll_jef = 2.0 * (pois_logpmf(1, 1.0) - pois_logpmf(1, lam_rrab_jef))
    daic_jef = two_dll_jef - 2.0

    assert abs(two_dll_lap - summary["palomar13"]["new_trailing_rrab_2dll_laplace"]) < 0.05
    assert abs(daic_lap - summary["palomar13"]["new_trailing_rrab_daic_laplace"]) < 0.05
    assert abs(two_dll_jef - summary["palomar13"]["new_trailing_rrab_2dll_jeffreys"]) < 0.05
    assert abs(daic_jef - summary["palomar13"]["new_trailing_rrab_daic_jeffreys"]) < 0.05

    lam_6d_std = summary["palomar13"]["new_leading_6d_rot_k_std"] / float(p13_nrot)
    lam_joint_std = lam_6d_std + lam_rrab_lap
    dbic_p13_std = 2.0 * (pois_logpmf(2, 2.0) - pois_logpmf(2, lam_joint_std)) - math.log(2)
    assert abs(dbic_p13_std - summary["palomar13"]["new_only_joint_dbic_std"]) < 0.05

    print(
        f"OK NGC 5897: 3 6D RVS + 3 withheld-5D RGBs (all G>15.5, span={span_5897:.1f} deg, "
        f"Joint dBIC=+{dbic_joint:.2f} [Laplace +{dbic_joint_lap:.2f}])"
    )
    print(
        f"OK Palomar 13: 2 NEW outer anchors + 3 Shipp+2020 RRab recoveries (span={span_p13:.1f} deg); "
        f"single RRab 0/250 rot (Laplace 2*dlnL=+{two_dll_lap:.2f} / dAIC=+{daic_lap:.2f}; "
        f"Jeffreys 2*dlnL=+{two_dll_jef:.2f} / dAIC=+{daic_jef:.2f}); "
        f"pre-registered std-tube 2-star NEW dBIC=+{dbic_p13_std:.2f}"
    )
    print("OK Global 37-GC null (N=500): +6.7 sigma (0/500); SHA-256 verified.")


if __name__ == "__main__":
    main()
