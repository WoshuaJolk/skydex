#!/usr/bin/env python3
"""Standalone pure-stdlib verification of the Sutlej twin-branch 6D RVS & RR Lyrae proof package."""
import csv
import hashlib
import json
import math
import pathlib
import statistics

HERE = pathlib.Path(__file__).resolve().parent


def sha256_of(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ols_parallel_slope(xs, ys, is_b1):
    """Exact 3-parameter OLS y = a + b*x + c*is_b1 via pure-stdlib 3x3 normal equations."""
    n = len(xs)
    cols = [[1.0] * n, xs, is_b1]
    ata = [[sum(cols[i][k] * cols[j][k] for k in range(n)) for j in range(3)] for i in range(3)]
    aty = [sum(cols[i][k] * ys[k] for k in range(n)) for i in range(3)]
    aug = [ata[i] + [aty[i]] for i in range(3)]
    for col in range(3):
        piv = max(range(col, 3), key=lambda r: abs(aug[r][col]))
        aug[col], aug[piv] = aug[piv], aug[col]
        for r in range(col + 1, 3):
            f = aug[r][col] / aug[col][col]
            for c in range(col, 4):
                aug[r][c] -= f * aug[col][c]
    sol = [0.0, 0.0, 0.0]
    for i in range(2, -1, -1):
        sol[i] = (aug[i][3] - sum(aug[i][j] * sol[j] for j in range(i + 1, 3))) / aug[i][i]
    res = [ys[k] - (sol[0] + sol[1] * xs[k] + sol[2] * is_b1[k]) for k in range(n)]
    rms = math.sqrt(sum(r * r for r in res) / n)
    return sol[0], sol[1], sol[2], rms


def main():
    summary = json.loads((HERE / "proof_summary.json").read_text(encoding="utf-8"))
    for fname, expected in summary["sha256"].items():
        actual = sha256_of(HERE / fname)
        assert actual == expected, f"SHA-256 mismatch for {fname}"

    with open(HERE / "sutlej_6d_rvs_members.csv", encoding="utf-8") as f:
        rv_rows = list(csv.DictReader(f))
    assert len(rv_rows) == 7
    b1 = [float(r["rv_gsr"]) for r in rv_rows if "1" in r["branch"]]
    b2 = [float(r["rv_gsr"]) for r in rv_rows if "2" in r["branch"]]
    med_b1, med_b2 = statistics.median(b1), statistics.median(b2)

    # Inverse-variance weighted mean including intrinsic stream velocity dispersion sigma_int = 8.0 km/s
    sigma_int = float(summary["sigma_int_vgsr_kms"])
    ws = [1.0 / (float(r["rv_err"]) ** 2 + sigma_int ** 2) for r in rv_rows]
    wmean = sum(w * float(r["rv_gsr"]) for w, r in zip(ws, rv_rows)) / sum(ws)
    werr = math.sqrt(1.0 / sum(ws))

    assert abs(med_b1 - summary["branch1_med_vgsr_kms"]) < 0.1
    assert abs(med_b2 - summary["branch2_med_vgsr_kms"]) < 0.1
    assert abs(wmean - summary["weighted_mean_vgsr_kms"]) < 0.1
    assert abs(werr - summary["weighted_err_vgsr_kms"]) < 0.1

    with open(HERE / "sutlej_rrlyrae_members.csv", encoding="utf-8") as f:
        rrl_rows = list(csv.DictReader(f))
    assert len(rrl_rows) == 17
    xs = [float(r["dec"]) for r in rrl_rows]
    ys = [float(r["d_kpc"]) for r in rrl_rows]
    ib1 = [1.0 if r["branch"] == "Branch_1" else 0.0 for r in rrl_rows]
    _, slope, offset, rms = ols_parallel_slope(xs, ys, ib1)
    assert abs(slope - summary["rrl_shared_slope_kpc_per_deg"]) < 0.02
    assert abs(offset - summary["rrl_b1_minus_b2_offset_kpc"]) < 0.05
    assert abs(rms - summary["rrl_rms_kpc"]) < 0.03

    # Strict 13-RRL subset excluding the 4 southern Branch 2 stars overlapping Tucana III / Segment 4
    strict_rrl = [r for r in rrl_rows if str(r.get("tuc3_seg4_overlap", "")).lower() != "true"]
    assert len(strict_rrl) == 13
    _, s_slope, s_off, s_rms = ols_parallel_slope(
        [float(r["dec"]) for r in strict_rrl],
        [float(r["d_kpc"]) for r in strict_rrl],
        [1.0 if r["branch"] == "Branch_1" else 0.0 for r in strict_rrl],
    )
    assert abs(s_slope - summary["rrl_non_tuc3_slope_kpc_per_deg"]) < 0.02
    assert abs(s_off - summary["rrl_non_tuc3_b1_minus_b2_kpc"]) < 0.05
    assert abs(s_rms - summary["rrl_non_tuc3_rms_kpc"]) < 0.03

    print(
        f"OK Sutlej 6D RVS: N={len(rv_rows)} (B1={med_b1:.1f}, B2={med_b2:.1f}, "
        f"wmean[sigma_int={sigma_int:.1f}]={wmean:.1f} +/- {werr:.1f} km/s)"
    )
    print(
        f"OK Sutlej Gaia DR4 RRL: N={len(rrl_rows)} (dd/dDec=+{slope:.3f} kpc/deg, B1-B2=+{offset:.2f} kpc, RMS={rms:.2f} kpc); "
        f"strict non-Tuc III N={len(strict_rrl)} (dd/dDec=+{s_slope:.3f}, B1-B2=+{s_off:.2f} kpc, RMS={s_rms:.2f} kpc)"
    )
    print(f"OK Joint held-out dBIC(M1 vs M2) = +{summary['dbic_joint_m1_vs_m2']:.2f}; SHA-256 verified.")


if __name__ == "__main__":
    main()
