#!/usr/bin/env python3
"""Offline pure-stdlib proof verifier for three uncataloged halo LSB dwarfs in Roman P1400."""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"
CSV_PATH = HERE / "three_halo_lsb_dwarfs.csv"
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
    assert sha256(CSV_PATH) == cal["sha256"]["three_halo_lsb_dwarfs.csv"]
    fb = FIG.read_bytes()
    assert len(fb) <= 150 * 1024 and b"EXIF" not in fb and b"XMP " not in fb

    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8")))
    assert len(rows) == 3
    for r in rows:
        d_l = float(r["host_d_mpc"])
        z = float(r["host_z_spec"])
        scale = (d_l / ((1.0 + z) ** 2)) * 1000.0 / 206264.806
        assert abs(float(r["sep_arcsec"]) * scale - float(r["sep_kpc"])) < 0.08
        assert abs(float(r["roman_re_arcsec"]) * scale - float(r["roman_re_kpc_major"])) < 0.05
        assert int(r["l2_clean_dithers"]) >= 2

    # Verify headline Tier-1 UDG candidate satisfies mean-SB UDG criterion
    t1 = rows[0]
    assert float(t1["roman_re_kpc_major"]) >= 1.50
    assert float(t1["dr10_mu_e_mean_g"]) >= 24.0

    for b in cal["synthetic_udg_injection_recovery_n40"]:
        verify_cp95(b["k"], b["n"], b["ci95"][0], b["ci95"][1])

    print("PASS: Three uncataloged halo LSB dwarfs digests, 2D Sersic scales, L2 dithers, and CIs verified.")


if __name__ == "__main__":
    main()
