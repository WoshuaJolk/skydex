#!/usr/bin/env python3
"""Standalone pure-stdlib verification script for roman-p1400-xmm-lss-nuclear-flares-clagn."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    meas = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"))
    for name, expected in meas["sha256"].items():
        target = FIG if name.endswith(".webp") else (HERE / name)
        actual = sha256(target)
        assert actual == expected, f"SHA-256 mismatch on {name}: {actual} != {expected}"

    fb = FIG.read_bytes()
    assert len(fb) <= 150_000 and b"EXIF" not in fb and b"XMP " not in fb

    with open(HERE / "candidates.csv", encoding="utf-8") as fh:
        cands = list(csv.DictReader(fh))
    assert len(cands) == meas["verified_survivors"] == 10

    with open(HERE / "l2_verification.csv", encoding="utf-8") as fh:
        l2_rows = list(csv.DictReader(fh))
    assert len(l2_rows) == meas["l2_exposures_verified"] == 80

    by_id = {r["cand_id"]: r for r in cands}
    # Ensure zero orphaned L2 candidates (all 80 rows belong to the 10 survivors)
    assert {r["cand_id"] for r in l2_rows} == set(by_id.keys())
    # Ensure M2-16 WFI03 bad-DQ dither is properly flagged (not CLEAN)
    m216_bad = [r for r in l2_rows if r["cand_id"] == "M2-16" and r["detector"] == "WFI03" and int(r["n_bad_3x3"]) >= 7]
    assert len(m216_bad) == 1 and m216_bad[0]["notes"] != "CLEAN"

    # Check key physical & catalog integrity assertions
    assert float(by_id["M2-03"]["dks_pix3"]) >= 0.50
    assert float(by_id["M2-03"]["f213_delta_bic"]) > 1000.0
    assert by_id["M2-17"]["f146_core_saturated_caveat"] == "True"
    assert float(by_id["M2-16"]["dks_pix3"]) <= -0.85
    assert by_id["M2-12"]["XID"] == "XMM04729"
    assert by_id["M2-05"]["z_type"] == "spec" and abs(float(by_id["M2-05"]["z_best"]) - 1.81) < 0.01
    assert all(r["z_best"].strip() != "" for r in cands)

    # Verify injection-recovery completeness and joint FPR bound
    inj = meas["injection_recovery"]
    assert inj["n_total"] == 75 and inj["k_joint_phot_and_dbic20"] == 62
    assert abs(inj["joint_completeness"] - 62 / 75) < 1e-3
    assert meas["static_galaxy_phot_null"]["joint_phot_x_morph_fpr_upper95"] < 1e-4

    print("VERIFIED: 10 nuclear flares/CL-AGN, 80 L2 exposures (zero orphans), N=75 injection-recovery, all SHA-256 digests match.")


if __name__ == "__main__":
    main()
