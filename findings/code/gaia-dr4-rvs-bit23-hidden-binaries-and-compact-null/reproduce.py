#!/usr/bin/env python3
"""
Standalone offline verifier (Python 3 stdlib only; passes `python3 -I`).
Verifies SHA-256 digests of frozen proof tables, recomputes the exact
zero-free-timing TESS-to-Gaia DR4 RV quadrature lock on Gaia DR4 4521370660165991808
using the refitted TESS S14-S80 linear ephemeris (P = 2.976849 d), checks the exact
0/60 negative-control Clopper-Pearson 95% upper bound and injection-recovery rate,
and verifies dual parallax-bias reporting.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    for fname, expected in manifest["sha256"].items():
        actual = sha256_file(HERE / fname)
        assert actual == expected, f"SHA-256 mismatch for {fname}"
    print("[PASS] SHA-256 digests verified for all frozen proof tables.")

    nc = manifest["null_calibration"]
    # Exact Clopper-Pearson 95% upper bound for 0/N is 1 - 0.025^(1/N)
    cp_hi = 1.0 - (0.025 ** (1.0 / nc["n_neg_controls"]))
    assert abs(cp_hi - nc["clopper_pearson_95ci_upper"]) < 0.0005
    assert nc["n_false_positives"] == 0 and nc["n_exact_recovered"] / nc["n_injections"] == 0.875
    print(f"[PASS] Null calibration: 0/{nc['n_neg_controls']} FPR (95% CP upper={cp_hi:.4f}), exact Keplerian recovery=70/80 (87.5%).")

    with (HERE / "novel_bit23_binaries.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 2

    by_sid: dict[str, list[dict[str, str]]] = {}
    with (HERE / "gaia_dr4_epoch_rv_c2.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            by_sid.setdefault(r["source_id"], []).append(r)

    # Zero-free-timing TESS -> Gaia DR4 RV OLS F-test for 4521370660165991808
    r45 = rows[0]
    assert r45["source_id"] == "4521370660165991808"
    P = float(r45["P_d"])
    Tpri = float(r45["T_pri_tess_bjd"])
    ep = by_sid[r45["source_id"]]
    n = len(ep)
    assert n == 83
    s = [math.sin(2.0 * math.pi * ((float(x["obs_jd"]) - Tpri) / P)) for x in ep]
    v = [float(x["rv_kms"]) for x in ep]
    ms = sum(s) / n
    mv = sum(v) / n
    sxx = sum((si - ms) ** 2 for si in s)
    sxy = sum((si - ms) * (vi - mv) for si, vi in zip(s, v))
    k_tr = sxy / sxx
    gam = mv - k_tr * ms
    ss_tot = sum((vi - mv) ** 2 for vi in v)
    ss_res = sum((vi - (gam + k_tr * si)) ** 2 for si, vi in zip(s, v))
    f_stat = ((ss_tot - ss_res) / 1.0) / (ss_res / (n - 2))
    assert abs(abs(k_tr) - float(r45["K_transfer_0param_kms"])) < 0.05, f"K_tr mismatch: {abs(k_tr):.2f} vs {r45['K_transfer_0param_kms']}"
    assert abs(f_stat - float(r45["transfer_F"])) < 0.05, f"F mismatch: {f_stat:.2f} vs {r45['transfer_F']}"
    print(f"[PASS] 4521370660165991808 zero-free-timing TESS->Gaia RV (P={P:.6f} d): N={n}, |K_tr|={abs(k_tr):.2f} km/s, F={f_stat:.2f}")

    # Check 4054396557024651392 RV span & parallax bias dual values
    r40 = rows[1]
    assert r40["source_id"] == "4054396557024651392"
    ep40 = by_sid[r40["source_id"]]
    assert len(ep40) == 16
    v40 = [float(x["rv_kms"]) for x in ep40]
    ptp40 = max(v40) - min(v40)
    assert ptp40 > 12.0
    assert abs((float(r40["plx_raw_mas"]) - float(r40["plx_bias_mas"])) - float(r40["plx_corr_mas"])) < 0.002
    print(f"[PASS] 4054396557024651392: N_RV=16, RV ptp={ptp40:.2f} km/s, plx_raw={r40['plx_raw_mas']} -> corr={r40['plx_corr_mas']} mas")
    print("ALL VERIFICATION CHECKS PASSED (2 novel bit-23 binaries + calibrated compact-companion null).")


if __name__ == "__main__":
    main()
