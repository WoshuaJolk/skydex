#!/usr/bin/env python3
"""Offline pure-stdlib proof verifier for NASA Roman P1400 XMM-LSS 5-band outer-halo UFD limits."""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"
CSV_PATH = HERE / "ufd_completeness_grid_n240.csv"
CAL_PATH = HERE / "calibration_summary.json"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_cp95(k: int, n: int, lo: float, hi: float) -> None:
    def pmf(i: int, m: int, p: float) -> float:
        return math.comb(m, i) * (p ** i) * ((1.0 - p) ** (m - i))
    if k > 0:
        assert abs(sum(pmf(i, n, lo) for i in range(k, n + 1)) - 0.025) < 5e-3
    if k < n:
        assert abs(sum(pmf(i, n, hi) for i in range(0, k + 1)) - 0.025) < 5e-3


def main() -> None:
    cal = json.loads(CAL_PATH.read_text(encoding="utf-8"))
    assert sha256(FIG) == cal["sha256"]["figure.webp"]
    assert sha256(CSV_PATH) == cal["sha256"]["ufd_completeness_grid_n240.csv"]
    fb = FIG.read_bytes()
    assert len(fb) <= 150 * 1024 and b"EXIF" not in fb and b"XMP " not in fb

    # 1. Verify exact area subtraction and exact 95% Poisson upper limit (-ln(0.05) / Area)
    m = cal["mosaic"]
    net = m["gross_area_deg2"] - m["bright_star_mask_deg2"] - m["prior_claim_mask_deg2"]
    assert abs(net - m["exact_unmasked_area_deg2"]) < 2e-5
    ul95 = -math.log(0.05) / m["exact_unmasked_area_deg2"]
    assert abs(ul95 - cal["injection_recovery_summary"]["poisson_95_upper_limit_deg2"]) < 1e-3

    # 2. Verify N=240 injection grid totals & 96/96 completeness for M_V <= -4.0 at 50-200 kpc
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    assert len(rows) == 30
    tot_n = sum(int(r["n_injected"]) for r in rows)
    tot_k5 = sum(int(r["n_recovered_5sigma"]) for r in rows)
    tot_k45 = sum(int(r["n_recovered_4p5sigma"]) for r in rows)
    assert tot_n == 240 and tot_k5 == 181 and tot_k45 == 196
    bright_rows = [r for r in rows if float(r["M_V"]) <= -4.0 and float(r["d_kpc"]) <= 200.0]
    assert sum(int(r["n_injected"]) for r in bright_rows) == 96
    assert sum(int(r["n_recovered_5sigma"]) for r in bright_rows) == 96
    for r in rows:
        verify_cp95(int(r["n_recovered_5sigma"]), int(r["n_injected"]), float(r["cp95_lo_5sigma"]), float(r["cp95_hi_5sigma"]))
    for key in ("overall_5sigma", "overall_4p5sigma", "mv_le_m4_50_200kpc"):
        d = cal["injection_recovery_summary"][key]
        verify_cp95(d["k"], d["n"], d["ci95"][0], d["ci95"][1])

    # 3. Verify null verdict consistency
    nl = cal["look_elsewhere_null_n50"]
    assert nl["n_genuine_discoveries"] == 0
    assert nl["max_observed_s_lima"] < nl["combined_p95"]

    print("PASS: XMM-LSS 5-band outer-halo UFD null limit digests, Poisson UL95, and N=240 CIs verified.")


if __name__ == "__main__":
    main()
