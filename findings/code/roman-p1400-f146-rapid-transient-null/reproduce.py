#!/usr/bin/env python3
"""Standalone pure-stdlib verification script for roman-p1400-f146-rapid-transient-null."""
import csv
import hashlib
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = HERE.parent.parent / "assets" / HERE.name / "figure.webp"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    d = json.loads((HERE / "null_limits.json").read_text(encoding="utf-8"))
    for name, expected in d["sha256"].items():
        target = FIG if name.endswith(".webp") else (HERE / name)
        actual = sha256(target)
        assert actual == expected, f"SHA-256 mismatch on {name}: {actual} != {expected}"

    fb = FIG.read_bytes()
    assert len(fb) <= 150_000 and b"EXIF" not in fb and b"XMP " not in fb

    with open(HERE / "l2_spike_proof.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) == d["l2_spike_proof_rows"] == 63

    # Independently recompute Poisson 95% CL upper limit: -ln(0.05) / (area * completeness)
    lim = d["limits"]
    inj = d["injection_recovery"]
    comp = inj["k_recovered"] / inj["n_total"]
    assert inj["k_recovered"] == 69 and inj["n_total"] == 80
    u95 = -math.log(0.05) / (lim["area_deg2"] * comp)
    u95_day = u95 / lim["cadence_baseline_days"]
    assert abs(u95 - lim["completeness_corrected_rate_deg2"]) < 1e-3
    assert abs(u95_day - lim["completeness_corrected_rate_deg2_day"]) < 1e-3
    assert lim["n_novel_l2_verified_survivors"] == 0

    print(f"VERIFIED: 0 novel rapid transients in {lim['n_unique_3pass_sources']:,} sources; 95% CL < {u95:.2f} deg^-2 (< {u95_day:.2f} deg^-2 d^-1); 63 L2 spike-proof rows match.")


if __name__ == "__main__":
    main()
