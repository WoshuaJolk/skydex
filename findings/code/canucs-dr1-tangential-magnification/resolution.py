"""Compare 200 and 600 mas grids on identical rows in two clusters. See README."""

import argparse
from pathlib import Path

import numpy as np
from catalog import save
from grid_check import FINER
from grid_check import run as grid_check
from models import LENSES, all_pairs, cluster_data, discrepancy, efficiency, pairings
from sample_maps import models


def per_cluster(name, cache, download, reuse, sampled_600):
    d, groups, clu = cluster_data(cache, name, download)
    zl = LENSES[name]
    z = np.where(d["Z_SPEC"] > 0, d["Z_SPEC"], d["Z_ML"])
    active = groups["distinct"] & np.isfinite(z) & (z > zl)
    beta = efficiency(zl, z, active)
    good = active & (d["MU_TAN"] > 0) & (d["MU_RAD"] > 0)
    overlap = good.copy()
    tests = {}
    for mas in (600, 200):
        cached = reuse or (mas == 600 and sampled_600)
        cubes = models(cache, name, d, download, 1, cached, mas)
        k, g = [c["values"] for c in cubes]
        times = [c["dates"] for c in cubes]
        covered = np.isfinite(k).all(axis=0) & np.isfinite(g).all(axis=0)
        if not np.array_equal(covered, np.isfinite(k).any(axis=0) | np.isfinite(g).any(axis=0)):
            raise ValueError("Partial coverage within a set of draws")
        stable, predictions = pairings(k, g, times, beta, good & covered)
        if len(predictions) != 2:
            raise ValueError("Cannot compare both orders")
        overlap &= stable
        _, lo, hi = all_pairs(k, g, beta)
        selection = (lo > 0.5) & (hi < 1) & (d["MU_TAN_50"] < 2)
        tests[mas] = predictions, selection

    results = []
    for label, mask in (
        ("clu", clu),
        ("ncf", ~clu),
        ("spec", groups["spec"]),
        ("high", groups["high"]),
        ("high_z5", groups["high_z5"]),
    ):
        keep = overlap & mask

        def count(flag, keep=keep):
            return int((keep & flag).sum())

        for mas, (predictions, selection) in tests.items():
            for pairing, p in predictions.items():
                ctrl = discrepancy(p, d)
                err16 = abs(p["MU_TAN_16"] / d["MU_TAN_16"] - 1)
                err50 = abs(p["MU_TAN_50"] / d["MU_TAN_16"] - 1)
                jointly = (ctrl < 1e-9) & (err50 < 1e-9)
                results.append(
                    dict(
                        cluster=name,
                        group=label,
                        mas=mas,
                        pairing=pairing,
                        n=int(keep.sum()),
                        all_above_two_listed_below=count(selection),
                        median_worst_control=f"{np.median(ctrl[keep]):.8g}",
                        median_p16_error=f"{np.median(err16[keep]):.8g}",
                        median_p50_error=f"{np.median(err50[keep]):.8g}",
                        closer_p50=count(err50 < err16),
                        controls_lt_1ppb=count(ctrl < 1e-9),
                        p50_lt_1ppb=count(err50 < 1e-9),
                        p16_lt_1ppb=count(err16 < 1e-9),
                        controls_and_p50_lt_1ppb=count(jointly),
                        controls_and_p16_lt_1ppb=count((ctrl < 1e-9) & (err16 < 1e-9)),
                        joint_p50_gap_over_1pct=count(jointly & (err16 > 0.01)),
                        joint_p50_and_twofold=count(jointly & selection),
                    )
                )
    return results


def compare(cache, out, download, reuse, sampled_600=False, clusters=FINER):
    results = []
    for name in clusters:
        results.extend(per_cluster(name, cache, download, reuse, sampled_600))
    save(out, "resolution.csv", results)
    for row in results:
        if row["group"] == "clu":
            print(
                row["cluster"],
                row["mas"],
                row["pairing"],
                row["n"],
                "eligible",
                row["controls_and_p50_lt_1ppb"],
                "match controls and p50",
                row["controls_and_p16_lt_1ppb"],
                "match controls and p16",
            )

    grid_check(cache, out, clusters)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("canucs-cache"))
    parser.add_argument("--out", type=Path, default=Path("canucs-models"))
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--reuse", action="store_true")
    parser.add_argument("--cluster", nargs="+", choices=FINER, default=FINER)
    args = parser.parse_args()
    compare(args.cache, args.out, args.download, args.reuse, clusters=args.cluster)
