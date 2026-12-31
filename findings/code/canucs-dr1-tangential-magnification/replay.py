"""Small, offline arithmetic check. Use models.py to resample the original FITS files."""

import csv
from math import fsum, isclose, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def distance(z, n=4096):
    # Composite Simpson rule. c/H0 cancels in the distance ratio.
    def integrand(i):
        return 1 / sqrt(0.3 * (1 + z * i / n) ** 3 + 0.7)

    interior = fsum((2 + 2 * (i % 2)) * integrand(i) for i in range(1, n))
    return z * (integrand(0) + interior + integrand(n)) / (3 * n)


def percentile(values, q):
    a = sorted(values)
    i, r = divmod((len(a) - 1) * q, 100)
    return a[i] + r / 100 * (a[i + 1] - a[i])


def compare(a, b):
    if not isclose(a, float(b), rel_tol=5e-8):
        raise ValueError(f"Derived value {a} does not reproduce {b}")


def check_selection():
    """Recount the spectroscopic cuts directly from the exported extrema."""
    sample = rows("map_selection.csv")
    bounds = {r["SOURCE"] for r in rows("bound_selection.csv")}
    if len(sample) != len({r["SOURCE"] for r in sample}):
        raise ValueError("Nonunique spectroscopic IDs")
    for r in sample:
        lo, hi = float(r["min_scaled_sum"]), float(r["max_scaled_sum"])
        if not lo <= hi or not float(r["T50"]) < 2 or not float(r["Z_SPEC"]) > float(r["lens_z"]):
            raise ValueError("Invalid selection inputs")
        if int(r["all_pairs_above_two"]) != int(lo > 0.5 and hi < 1):
            raise ValueError("Extrema and twofold flag disagree")
    for name in ("high", "high_z5"):
        sub = [
            r for r in sample if int(r["Z_Q"]) == 3 and (name == "high" or float(r["Z_SPEC"]) >= 5)
        ]
        passes = [r for r in sub if int(r["all_pairs_above_two"])]
        nbound = sum(r["SOURCE"] in bounds for r in passes)
        nscale = sum(
            0.98 * float(r["min_scaled_sum"]) > 0.5 and 1.02 * float(r["max_scaled_sum"]) < 1
            for r in passes
        )
        summary = next(
            r for r in rows("map_counts.csv") if r["cluster"] == "ALL" and r["sample"] == name
        )
        expected = [
            int(summary[k])
            for k in (
                "T50_below_two",
                "all_pairs_above_two",
                "also_total_radial_bound",
                "all_pairs_2pct_scale",
            )
        ]
        if [len(sub), len(passes), nbound, nscale] != expected:
            raise ValueError(f"Incorrect reported totals for {name}")
        print(
            name,
            len(passes),
            "of",
            len(sub),
            "above two in every pairing,",
            nbound,
            "also bound,",
            nscale,
            "after scale change",
        )


def check():
    check_selection()
    published = {r["SOURCE"]: r for r in rows("example.csv")}
    samples = rows("sampled_values.csv")
    cases = rows("map_examples.csv")
    if len(cases) != 3 or {r["SOURCE"] for r in cases} != set(published):
        raise ValueError("Unexpected example set")
    for case in cases:
        sid = case["SOURCE"]
        d = published[sid]
        arr = [r for r in samples if r["SOURCE"] == sid]
        if sorted(int(a["hdu"]) for a in arr) != list(range(1, 101)):
            raise ValueError("Draws missing")
        z = float(d["Z_SPEC"])
        b = 1 - distance(float(case["lens_z"])) / distance(z)
        compare(b, case["beta"])
        for q in ("50", "84"):
            if float(d["MU_TAN_" + q]) != float(d["MU_RAD_" + q]):
                raise ValueError("Published pair not equal")
        total_low = float(d["MU_16"]) / float(d["MU_RAD_84"])
        total_high = float(d["MU_84"]) / float(d["MU_RAD_16"])
        compare(total_low, d["abs_median_low"])
        compare(total_high, d["abs_median_high"])
        all_t = [1 / (1 - b * (float(a["kappa"]) + float(g["gamma"]))) for a in arr for g in arr]
        compare(min(all_t), case["all_min"])
        compare(max(all_t), case["all_max"])
        print(f"{sid}   z={z:.4f}   listed T16={d['MU_TAN_16']}   T50={d['MU_TAN_50']}")
        print(f"  all 10,000 combinations  {min(all_t):.6f} to {max(all_t):.6f}")
        print(f"  conditional median |T|  {total_low:.6f} to {total_high:.6f}")
        for order in ("index", "date"):

            def ordered(key, arr=arr, order=order):
                def rank(a):
                    return a[key + "_DATE"] if order == "date" else int(a["hdu"])

                return [float(a[key]) for a in sorted(arr, key=rank)]

            kg = list(zip(ordered("kappa"), ordered("gamma"), strict=True))
            t = [1 / (1 - b * (k + g)) for k, g in kg]
            r = [1 / (1 - b * (k - g)) for k, g in kg]
            m = [abs(x * y) for x, y in zip(t, r, strict=True)]
            for q in (16, 50, 84):
                compare(percentile(t, q), case[order + "_" + str(q)])
            err = max(
                abs(percentile(vals, q) / float(d[f"{key}_{q}"]) - 1)
                for key, vals in (("MU", m), ("MU_RAD", r))
                for q in (16, 50, 84)
            )
            if sid == "1202834" and order == "date":
                e = float(d["MU_TAN_16"])
                if (
                    err >= 1e-9
                    or abs(percentile(t, 50) / e - 1) >= 1e-9
                    or abs(percentile(t, 16) / e - 1) <= 0.01
                ):
                    raise ValueError("Lower-column interpretation did not reproduce")
            print(
                f"  {order:5}   p16={percentile(t, 16):.9f}   p50={percentile(t, 50):.9f}"
                f"   p84={percentile(t, 84):.9f}   worst control error={err:.3g}"
            )
        if sid == "1202834":
            # Sensitivity only. Earlier redshift in Willott et al. 2024 (doi:10.3847/1538-4357/ad35bc).
            alternate = 1 - distance(float(case["lens_z"])) / distance(7.8968)
            by_date = [
                (float(r["kappa"]), float(s["gamma"]))
                for r, s in zip(
                    sorted(arr, key=lambda a: a["kappa_DATE"]),
                    sorted(arr, key=lambda a: a["gamma_DATE"]),
                    strict=True,
                )
            ]
            alt = [1 / (1 - alternate * (k + g)) for k, g in by_date]
            print(
                f"  earlier z=7.8968 by date   p16={percentile(alt, 16):.9f}"
                f"   p50={percentile(alt, 50):.9f}"
            )


if __name__ == "__main__":
    check()
