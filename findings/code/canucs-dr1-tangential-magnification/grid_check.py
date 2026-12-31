"""Test grid choice, redshift precision and parity separately from the byte audit."""

import argparse
from pathlib import Path

import numpy as np
from catalog import save
from models import LENSES, cluster_data, discrepancy, efficiency, predict
from sample_maps import models

FINER = ("macs0417", "macs1423")


def ordered_samples(pair, method):
    for data in pair:
        if method == "index":
            yield data["values"]
        else:
            dates = data["dates"]
            if len(np.unique(dates)) != len(dates):
                raise ValueError("Ambiguous generation order")
            yield data["values"][np.argsort(dates)]


def diagnostic(d, mask, fit):
    ctrl = discrepancy(fit, d)
    t = d["MU_TAN_16"]
    e50 = abs(fit["MU_TAN_50"] / t - 1)
    e16 = abs(fit["MU_TAN_16"] / t - 1)
    exact = mask & (ctrl < 1e-9)
    both = exact & (e50 < 1e-9)
    return dict(
        n=int(mask.sum()),
        controls=int(exact.sum()),
        joint_p50=int(both.sum()),
        joint_p16=int((exact & (e16 < 1e-9)).sum()),
        joint_p50_p16_diff_gt1pct=int((both & (e16 > 0.01)).sum()),
        p50=int((mask & (e50 < 1e-9)).sum()),
        p16=int((mask & (e16 < 1e-9)).sum()),
        worst_control=f"{ctrl[mask].max():.8g}",
        max_p50_gap=f"{e50[mask].max():.8g}",
        min_p16_gap=f"{e16[mask].min():.8g}",
    )


def cluster(cache, name):
    """Always prefer the inner grid on geometric coverage alone. Use local samples."""
    d, groups, clu = cluster_data(cache, name, False)
    z = np.where(d["Z_SPEC"] > 0, d["Z_SPEC"], d["Z_ML"])
    zl = LENSES[name]
    active = groups["distinct"] & np.isfinite(z) & (z > zl)
    coarse = models(cache, name, d, False, 1, True, 600)
    fine = models(cache, name, d, False, 1, True, 200)
    valid = np.isfinite([a["values"] for a in fine])
    inside = valid.all(axis=(0, 1))
    if np.any(inside != valid.any(axis=(0, 1))):
        raise ValueError("Partial high-resolution coverage")
    for method in ("date", "index"):
        k, g = [
            np.where(inside, x, y)
            for x, y in zip(
                ordered_samples(fine, method), ordered_samples(coarse, method), strict=True
            )
        ]
        if not (np.isfinite(k[:, active]).all() and np.isfinite(g[:, active]).all()):
            raise ValueError("Incomplete coverage")
        for precision, redshift in (("stored", z), ("binary32", z.astype("f4").astype("f8"))):
            beta = efficiency(zl, redshift, active)
            stable, p = predict(k, g, beta)
            den = 1 - beta * (k + g)
            flip = (den.min(axis=0) < 0) & (den.max(axis=0) > 0)
            for key, choose in dict(
                all=active,
                clu=clu,
                ncf=~clu,
                inner=inside,
                outer=~inside,
                spec=d["Z_SPEC"] > 0,
                high=groups["high"],
                all_positive_draws=stable,
                tan_sign_changes=flip,
                tan_negative=den.max(axis=0) < 0,
            ).items():
                use = active & choose
                if use.any():
                    yield dict(
                        cluster=name,
                        order=method,
                        redshift=precision,
                        sample=key,
                        **diagnostic(d, use, p),
                    )


def run(cache, out, clusters=FINER):
    rows = []
    for name in clusters:
        for r in cluster(cache, name):
            rows.append(r)
            if r["sample"] == "all":
                print(
                    name,
                    r["order"],
                    r["redshift"],
                    r["n"],
                    "entries",
                    r["controls"],
                    "controls",
                    r["joint_p50"],
                    "joint p50",
                    r["joint_p16"],
                    "joint p16",
                )
    save(out, "grid_check.csv", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("canucs-cache"))
    parser.add_argument("--out", type=Path, default=Path("canucs-models"))
    parser.add_argument("--cluster", nargs="+", choices=FINER, default=FINER)
    args = parser.parse_args()
    run(args.cache, args.out, args.cluster)
