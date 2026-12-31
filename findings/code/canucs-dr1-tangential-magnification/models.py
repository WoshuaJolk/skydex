"""Reconstruct DR1 lens stretches at fixed redshift. See README for assumptions."""

import argparse
from pathlib import Path

import numpy as np
from astropy.cosmology import FlatLambdaCDM
from catalog import EXAMPLES, FORM, QUANTITIES, bounds, cohorts, field_data, save
from ranks import percentile_bounds
from sample_maps import models

LENSES = dict(a370=0.375, macs0416=0.396, macs0417=0.443, macs1149=0.543, macs1423=0.545)
COSMO = FlatLambdaCDM(H0=70, Om0=0.3)
PERCENTILES = (16, 50, 84)


def cluster_data(cache, name, download):
    fields = [field_data(cache, name + "-" + r, download) for r in ("clu", "ncf")]
    is_clu = np.arange(sum(len(t[0]["SOURCE"]) for t in fields)) < len(fields[0][0]["SOURCE"])
    d, b = [{k: np.concatenate([f[i][k] for f in fields]) for k in FORM} for i in (0, 1)]
    return d, cohorts(d, b), is_clu


def efficiency(z_lens, z, active):
    ds = COSMO.comoving_distance(np.where(active, z, 1.0)).value
    return np.where(active, 1 - COSMO.comoving_distance(z_lens).value / ds, np.nan)


def predict(kappa, gamma, beta):
    with np.errstate(invalid="ignore", divide="ignore"):
        radial = 1 / (1 - beta * (kappa - gamma))
        tan = 1 / (1 - beta * (kappa + gamma))
    stable = ((tan > 0) & (radial > 0) & np.isfinite(radial) & np.isfinite(tan)).all(axis=0)
    result = {}
    for key, field in zip(QUANTITIES, (abs(tan * radial), radial, tan), strict=True):
        for pct, values in zip(
            PERCENTILES,
            np.percentile(field, PERCENTILES, axis=0, method="linear"),
            strict=True,
        ):
            result[key + "_" + str(pct)] = values
    return stable, result


def pairings(k, g, times, beta, base):
    orders = {}
    if all(len(np.unique(t)) == len(t) for t in times):
        orders["date"] = tuple(np.argsort(t) for t in times)
    else:
        print("Ambiguous DATE ranks. Skipping date comparison.")
    orders["index"] = (np.arange(len(k)), np.arange(len(g)))
    stable = base.copy()
    predictions = {}
    for label, (ki, gi) in orders.items():
        keep, p = predict(k[ki], g[gi], beta)
        stable &= keep
        predictions[label] = p
    return stable, predictions


def discrepancy(p, d):
    return np.maximum.reduce([abs(p[key] / d[key] - 1) for key in p if "TAN" not in key])


def diagnostic(header, d, predictions, masks):
    for label, p in predictions.items():
        control = discrepancy(p, d)
        for name, keep in masks.items():
            if not np.any(keep):
                continue

            def median(x, keep=keep):
                return f"{np.median(x[keep]):.8g}"

            row = dict(
                **header,
                pairing=label,
                subset=name,
                n=int(keep.sum()),
                median_worst_control=median(control),
                controls_under_1pct=int((control[keep] < 0.01).sum()),
            )
            # Strict audit prompted by the very small MACS0417 NCF residuals.
            t16 = abs(p["MU_TAN_16"] / d["MU_TAN_16"] - 1)
            t50 = abs(p["MU_TAN_50"] / d["MU_TAN_16"] - 1)
            exact = keep & (control < 1e-9)
            joint = exact & (t50 < 1e-9)
            row.update(
                controls_lt_1ppb=int(exact.sum()),
                t16_matches_p50_lt_1ppb=int((keep & (t50 < 1e-9)).sum()),
                t16_matches_p16_lt_1ppb=int((keep & (t16 < 1e-9)).sum()),
                controls_and_p50_lt_1ppb=int(joint.sum()),
                controls_and_p16_lt_1ppb=int((exact & (t16 < 1e-9)).sum()),
                joint_p50_with_sep_gt_0p001=int((joint & (t16 > 0.001)).sum()),
            )
            for key in QUANTITIES:
                a = abs(p[key + "_16"] / d[key + "_16"] - 1)
                b = abs(p[key + "_50"] / d[key + "_16"] - 1)
                row[key + "_16_closer_to_50"] = int((a[keep] > b[keep]).sum())
                row[key + "_16_error_at_16"] = median(a)
                row[key + "_16_error_at_50"] = median(b)
            yield row


def all_pairs(k, g, beta):
    # beta > 0. These extrema cover every pair, including impossible physical pairs.
    lo = beta * (k.min(axis=0) + g.min(axis=0))
    hi = beta * (k.max(axis=0) + g.max(axis=0))
    branch = (hi < 1) & (beta * (k.max(axis=0) - g.min(axis=0)) < 1)
    return branch, lo, hi


def count_masks(header, d, groups, active, stable, branch, lo, hi, k, g, beta):
    # No presumed order of the samples for these tests.
    keep = active & branch & (d["MU_TAN"] > 0) & (d["MU_RAD"] > 0)
    e = beta[keep]
    low, _ = bounds(d)
    r = d["MU_RAD_16"][keep]
    t = d["MU_TAN_16"][keep]
    kl, gl = k[:, keep], g[:, keep]
    tlo, thi = percentile_bounds(kl, gl, e, 16)
    mlo, mhi = percentile_bounds(kl, gl, e, 50)
    rlo, rhi = percentile_bounds(kl, -gl, e, 16)
    for key in ("distinct", "clean", "spec", "high_any_sign", "high", "high_z5"):
        sample = active & groups[key]
        eligible = sample & (d["MU_TAN_50"] < 2)
        every = eligible & (lo > 0.5) & (hi < 1)
        sub = groups[key][keep]

        def n(mask):
            return int(mask.sum())

        yield dict(
            **header,
            sample=key,
            active=n(sample),
            positive_both_orders=n(sample & stable),
            T50_below_two=n(eligible),
            all_pairs_above_two=n(every),
            also_total_radial_bound=n(every & (low > 2)),
            all_pairs_2pct_scale=n(eligible & (lo * 0.98 > 0.5) & (hi * 1.02 < 1)),
            positive_all_pairs=n(sub),
            T16_outside_p16=n(sub & ((t < tlo) | (t > thi))),
            T16_outside_p50=n(sub & ((t < mlo) | (t > mhi))),
            R16_outside_p16=n(sub & ((r < rlo) | (r > rhi))),
            T16_above_p16_by_1pct=n(sub & (t > thi * 1.01)),
            R16_above_p16_by_1pct=n(sub & (r > rhi * 1.01)),
        )


def examples(header, d, k, g, beta, dates, predictions, outside, selected, draws):
    for i in np.flatnonzero(selected):
        entry = dict(
            **header,
            SOURCE=int(d["SOURCE"][i]),
            Z_SPEC=d["Z_SPEC"][i],
            Z_Q=int(d["Z_Q"][i]),
            beta=f"{beta[i]:.12g}",
            T16=d["MU_TAN_16"][i],
            T50=d["MU_TAN_50"][i],
            T84=d["MU_TAN_84"][i],
        )
        if outside[i]:
            raise ValueError("Example outside positive branch")
        # Enumerate the entire Cartesian product separately from the extrema test.
        x = 1 / (1 - beta[i] * (k[:, i, None] + g[None, :, i]))
        entry.update(all_min=f"{x.min():.9g}", all_max=f"{x.max():.9g}")
        for pct in (16, 50):
            a, b = percentile_bounds(k[:, i], g[:, i], beta[i], pct)
            entry[f"p{pct}_lower"] = f"{a:.9g}"
            entry[f"p{pct}_upper"] = f"{b:.9g}"
        for label in ("date", "index"):
            for pct in PERCENTILES:
                key = f"MU_TAN_{pct}"
                entry[f"{label}_{pct}"] = (
                    f"{predictions[label][key][i]:.9g}" if label in predictions else ""
                )
        for j in range(len(k)):
            draws.append(
                dict(
                    SOURCE=entry["SOURCE"],
                    hdu=j + 1,
                    kappa=f"{k[j, i]:.15g}",
                    kappa_DATE=dates[0][j],
                    gamma=f"{g[j, i]:.15g}",
                    gamma_DATE=dates[1][j],
                )
            )
        yield entry


def run(args):
    controls, counts, cases, draws, decisions = [], [], [], [], []
    for name in args.cluster:
        print("Checking", name, flush=True)
        d, groups, clu = cluster_data(args.cache, name, args.download)
        samples = models(args.cache, name, d, args.download, args.order, args.reuse)
        k, g = [p["values"] for p in samples]
        times = [p["dates"] for p in samples]
        z_lens = 0.395 if args.table_z and name == "macs0416" else LENSES[name]
        header = dict(cluster=name, lens_z=z_lens, interpolation_order=args.order)
        spec = d["Z_SPEC"] > 0
        z = np.where(spec, d["Z_SPEC"], d["Z_ML"])
        active = groups["distinct"] & np.isfinite(z) & (z > z_lens)
        if not (np.isfinite(k[:, active]).all() and np.isfinite(g[:, active]).all()):
            raise ValueError("Nonfinite lens samples on active rows")
        beta = efficiency(z_lens, z, active)
        stable, predictions = pairings(
            k, g, times, beta, active & (d["MU_TAN"] > 0) & (d["MU_RAD"] > 0)
        )
        branch, lo, hi = all_pairs(k, g, beta)
        masks = dict(
            clu_all=active & clu,
            ncf_all=active & ~clu,
            clu=stable & clu,
            ncf=stable & ~clu,
            spec=stable & spec,
            high=stable & groups["high"],
            away=stable & (hi < 0.9),
        )
        controls.extend(diagnostic(header, d, predictions, masks))
        counts.extend(count_masks(header, d, groups, active, stable, branch, lo, hi, k, g, beta))
        cases.extend(
            examples(
                header,
                d,
                k,
                g,
                beta,
                times,
                predictions,
                ~branch,
                np.isin(d["SOURCE"], EXAMPLES),
                draws,
            )
        )
        use = active & groups["spec"] & (d["MU_TAN_50"] < 2)
        for i in np.flatnonzero(use):
            decisions.append(
                dict(
                    **header,
                    SOURCE=int(d["SOURCE"][i]),
                    Z_SPEC=d["Z_SPEC"][i],
                    Z_Q=int(d["Z_Q"][i]),
                    T50=d["MU_TAN_50"][i],
                    min_scaled_sum=f"{lo[i]:.11g}",
                    max_scaled_sum=f"{hi[i]:.11g}",
                    all_pairs_above_two=int(lo[i] > 0.5 and hi[i] < 1),
                )
            )
        print("High-quality redshift rows passing all pairs", counts[-2]["all_pairs_above_two"])
    if len(set(args.cluster)) != len(args.cluster):
        raise ValueError("Request each cluster only once")
    if len(args.cluster) > 1:
        for label in dict.fromkeys(row["sample"] for row in counts):
            matches = [row for row in counts if row["sample"] == label]
            sums = {
                key: sum(row[key] for row in matches)
                for key in matches[0]
                if key not in {"cluster", "lens_z", "interpolation_order", "sample"}
            }
            counts.append(
                dict(
                    cluster="ALL", lens_z="", interpolation_order=args.order, sample=label, **sums
                )
            )
            if label in ("high", "high_z5"):
                print(
                    label,
                    sums["all_pairs_above_two"],
                    "of",
                    sums["T50_below_two"],
                    "pass for every combination",
                )
    for file, data in (
        ("map_controls.csv", controls),
        ("map_counts.csv", counts),
        ("map_selection.csv", decisions),
        ("map_examples.csv", cases),
        ("sampled_values.csv", draws),
    ):
        if data:
            save(args.out, file, data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("canucs-cache"))
    parser.add_argument("--out", type=Path, default=Path("canucs-models"))
    parser.add_argument("--download", action="store_true", help="Stream missing cubes from MAST")
    parser.add_argument(
        "--reuse", action="store_true", help="Trust your own cached interpolations"
    )
    parser.add_argument("--cluster", nargs="+", choices=list(LENSES), default=list(LENSES))
    parser.add_argument("--order", choices=[0, 1, 3], type=int, default=1)
    parser.add_argument("--table-z", action="store_true", help="Use 0.395 for MACS0416")
    run(parser.parse_args())
