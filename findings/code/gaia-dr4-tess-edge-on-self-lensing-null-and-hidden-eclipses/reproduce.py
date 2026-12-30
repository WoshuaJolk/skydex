#!/usr/bin/env python3
"""Standalone pure-stdlib verification of Gaia DR4 edge-on x TESS self-lensing audit."""
import csv, hashlib, json, math
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(65536), b""):
            h.update(b)
    return h.hexdigest()

def main():
    checksums = json.loads((DATA / "checksums.json").read_text(encoding="utf-8"))
    for rel, expected in checksums.items():
        p = BASE / rel
        if not p.exists() and rel == "figure.webp":
            alt = BASE.parents[1] / "assets" / BASE.name / rel
            if alt.exists():
                p = alt
        actual = sha256(p)
        assert actual == expected, f"Checksum mismatch for {rel}: {actual} != {expected}"
    print(f"SHA-256 verification passed ({len(checksums)} files).")

    with open(DATA / "edge_on_tess_audit.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n_tot = len(rows)
    counts = {}
    bh_counts = {}
    nss_counts = {}
    sum_pb_noneb = 0.0
    sum_pb_quiet = 0.0
    for r in rows:
        v = r["verdict"]
        counts[v] = counts.get(v, 0) + 1
        is_bh = str(r["is_bh_table"]).lower() == "true"
        d = bh_counts if is_bh else nss_counts
        d[v] = d.get(v, 0) + 1
        pb = float(r["p_b_le_1_mc"]) if r["p_b_le_1_mc"] else 0.0
        if v != "M2_LUMINOUS_ECLIPSE":
            sum_pb_noneb += pb
        if v == "M4_NULL_UPPER_LIMIT":
            sum_pb_quiet += pb

    assert n_tot == 91, f"Expected 91 covered orbits, got {n_tot}"
    assert counts.get("M1_SL_CANDIDATE", 0) == 0
    assert counts["M2_LUMINOUS_ECLIPSE"] == 23
    assert counts["M3_FLARE_OR_ARTIFACT"] == 25
    assert counts["M4_NULL_UPPER_LIMIT"] == 43
    assert bh_counts.get("M2_LUMINOUS_ECLIPSE", 0) == 1
    assert nss_counts.get("M2_LUMINOUS_ECLIPSE", 0) == 22

    inj = json.loads((DATA / "injection_recovery_summary.json").read_text(encoding="utf-8"))
    c10 = inj["by_amplitude"]["10000"]["k"] / inj["by_amplitude"]["10000"]["n"]
    c3 = inj["by_amplitude"]["3000"]["k"] / inj["by_amplitude"]["3000"]["n"]
    cq10 = inj["quiet_m4_subset_10000ppm"]["k"] / inj["quiet_m4_subset_10000ppm"]["n"]
    n_noneb = n_tot - counts["M2_LUMINOUS_ECLIPSE"]
    n_quiet = counts["M4_NULL_UPPER_LIMIT"]

    ul95_cat_10k = 2.995732273553991 / (n_noneb * c10)
    ul95_cat_3k = 2.995732273553991 / (n_noneb * c3)
    ul95_quiet_10k = 2.995732273553991 / (n_quiet * cq10)
    ul95_trans_noneb = 2.995732273553991 / (sum_pb_noneb * c10)
    ul95_trans_quiet = 2.995732273553991 / (sum_pb_quiet * cq10)

    print(f"Covered orbits: {n_tot} (BhTwoBodyOrbit={sum(bh_counts.values())}, NssTwoBodyOrbit={sum(nss_counts.values())})")
    print(f"Verdicts: M1={counts.get('M1_SL_CANDIDATE',0)}, M2={counts['M2_LUMINOUS_ECLIPSE']} ({100*counts['M2_LUMINOUS_ECLIPSE']/n_tot:.1f}%), M3={counts['M3_FLARE_OR_ARTIFACT']}, M4={n_quiet}")
    print(f"Injection completeness (N=200): 10,000 ppm = {100*c10:.1f}%, 3,000 ppm = {100*c3:.1f}%")
    print(f"95% CL UL per catalog star (N={n_noneb} non-EB): 10,000 ppm < {100*ul95_cat_10k:.2f}%, 3,000 ppm < {100*ul95_cat_3k:.2f}%")
    print(f"95% CL UL per quiet M4 star (N={n_quiet}): 10,000 ppm < {100*ul95_quiet_10k:.2f}%")
    print(f"Posterior sum P(b<=1): non-EB={sum_pb_noneb:.2f}, quiet M4={sum_pb_quiet:.2f}")
    print(f"95% CL intrinsic transiting (b<=1) UL (10,000 ppm): non-EB < {100*ul95_trans_noneb:.1f}%, quiet M4 < {100*ul95_trans_quiet:.1f}%")
    print("ALL VERIFICATIONS PASSED.")

if __name__ == "__main__":
    main()
