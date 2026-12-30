#!/usr/bin/env python3
"""Standalone pure-stdlib verification of the outer-halo 6D subhalo kink/gap calibrated null."""
import csv
import hashlib
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
TEST_COLS = [("gap_dbic", "gap_p"), ("kink_dbic", "kink_p"), ("spur_dbic", "spur_p"), ("rv_dbic", "rv_p")]


def sha256_of(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def is_num(val: str) -> bool:
    return bool(val) and val.lower() != "nan"


def ks_stat_uniform(pvals):
    s = sorted(pvals)
    n = len(s)
    d = 0.0
    for i, x in enumerate(s, 1):
        d = max(d, abs(i / n - x), abs(x - (i - 1) / n))
    return d


def main():
    summary = json.loads((HERE / "proof_summary.json").read_text(encoding="utf-8"))
    for fname, expected in summary["sha256"].items():
        assert sha256_of(HERE / fname) == expected, f"SHA-256 mismatch for {fname}"

    with open(HERE / "outer_halo_22stream_audit.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    # 1. Verify positive control benchmark (AAU-ATLAS + Aliqa Uma)
    aau = [r for r in rows if "AAU" in r.get("stream", "")]
    assert len(aau) == 1
    assert abs(float(aau[0]["kink_dbic"]) - summary["benchmark_aau_atlas_au"]["kink_dbic"]) < 0.02
    assert float(aau[0]["kink_p"]) <= 0.011
    assert abs(float(aau[0]["rv_dbic"]) - summary["benchmark_aau_atlas_au"]["rv_dbic"]) < 0.02

    # 2. Partition non-benchmark tracks accurately (excluding benchmark, full composite Cetus-Palca, and Sgr plane-cut diagnostic)
    non_bench = [
        r for r in rows
        if r["stream"] not in {"AAU-ATLAS+AU(GC-bench)", "Cetus-Palca", "Sagittarius-Outer(>35kpc)"}
    ]
    assert len(non_bench) == summary["n_non_benchmark_tracks_tabulated"] == 22

    tested_non_bench = [r for r in non_bench if any(is_num(r[dc]) for dc, _ in TEST_COLS)]
    untested_sparse = [r["stream"] for r in non_bench if not any(is_num(r[dc]) for dc, _ in TEST_COLS)]
    assert len(tested_non_bench) == summary["n_tested_non_benchmark_tracks"] == 20
    assert untested_sparse == summary["sparse_untested_streams"] == ["Scamander", "Phoenix"]

    clean_targets = [r for r in tested_non_bench if r["role"] == "target"]
    assert len(clean_targets) == summary["n_clean_target_tracks_tested"] == 19

    # Unique stream count (collapsing Cetus-Palca-North/South and LMS-1-North/South split arcs)
    def base_stream(name: str) -> str:
        return name.replace("-North", "").replace("-South", "")

    unique_tested_all = {base_stream(r["stream"]) for r in tested_non_bench}
    unique_targets = {base_stream(r["stream"]) for r in clean_targets}
    assert len(unique_tested_all) == summary["n_unique_tested_non_benchmark_streams"] == 18
    assert len(unique_targets) == summary["n_unique_target_streams_tested"] == 17

    # 3. Evaluate ALL 4 perturbation tests (gap, kink, spur, rv)
    target_evals = 0
    target_hits = 0
    target_pvals = []
    max_target_dbic = -999.0
    for r in clean_targets:
        for dc, pc in TEST_COLS:
            if is_num(r[dc]) and is_num(r[pc]):
                dv, pv = float(r[dc]), float(r[pc])
                target_evals += 1
                target_pvals.append(pv)
                max_target_dbic = max(max_target_dbic, dv)
                if dv >= 6.0 and pv <= 0.01:
                    target_hits += 1

    all_non_bench_evals = sum(
        1 for r in tested_non_bench for dc, pc in TEST_COLS if is_num(r[dc]) and is_num(r[pc])
    )
    assert target_evals == summary["n_target_evaluations_4tests"] == 49
    assert all_non_bench_evals == summary["n_all_non_benchmark_evaluations_4tests"] == 53
    assert target_hits == 0, f"Unexpected target hit count: {target_hits}"

    ks_d = ks_stat_uniform(target_pvals)
    assert abs(ks_d - summary["ks_uniform_target_49"]["D"]) < 0.005

    # 4. Verify Euclid DR1 0.70 x 0.70 deg box queries (half_deg = 0.35)
    with open(HERE / "euclid_dr1_coverage.csv", encoding="utf-8") as f:
        eu_rows = list(csv.DictReader(f))
    assert len(eu_rows) == summary["euclid_dr1_boxes_queried"] == 11
    assert all(abs(float(r["half_deg"]) - 0.35) < 1e-6 for r in eu_rows)
    covered = [r for r in eu_rows if r["status"] == "COVERED"]
    assert len(covered) == summary["euclid_dr1_covered_fields"] == 4
    indus_eu = [r for r in covered if r["target"] == "Indus_gap65"][0]
    assert int(indus_eu["n_tot"]) == summary["indus_smc_flag_artifact"]["euclid_dr1_sources"] == 181974

    print(
        f"OK AAU-ATLAS+AU benchmark recovered (kink dBIC=+{float(aau[0]['kink_dbic']):.2f}, "
        f"p={float(aau[0]['kink_p']):.4f}; RV dBIC=+{float(aau[0]['rv_dbic']):.2f})"
    )
    print(
        f"OK Outer-halo audit: {len(tested_non_bench)} tested tracks across {len(unique_tested_all)} unique streams "
        f"({len(clean_targets)} target tracks / {len(unique_targets)} streams + Orphan-Chenab smooth control; "
        f"2 sparse N=10 untested: {', '.join(untested_sparse)})"
    )
    print(
        f"OK All 4 tests (gap/kink/spur/rv): {target_evals} target evals ({all_non_bench_evals} incl. control), "
        f"0 hits >= +6 & p<=0.01 (max target dBIC={max_target_dbic:+.2f}, KS D={ks_d:.3f})"
    )
    print(
        f"OK Euclid DR1 0.70x0.70 deg boxes (half_deg=0.35): {len(covered)}/{len(eu_rows)} covered "
        f"(Indus_gap65: {int(indus_eu['n_tot'])} sources, E(B-V)={float(indus_eu['ebv_mean']):.4f}); SHA-256 verified."
    )


if __name__ == "__main__":
    main()
