"""Recompute differential responses and rotation diagnostics from tabulated contrasts."""

import os, sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)

import numpy as np, pandas as pd
from pathlib import Path


def test(name):
    d = pd.read_csv(name + "-checks.csv")
    a = (
        pd.read_csv(name + "-responses.csv")
        .values[:, 2:]
        .astype(float)
        .reshape(len(d), 2, 360)
    )
    np.testing.assert_allclose(a[:, :, 0], d[["p", "q"]], rtol=2e-4, atol=2e-5)
    out = []
    for sel, m in [
        ("all", np.ones(len(d), dtype=bool)),
        ("bright", np.minimum(d.peak, d.peak2) > 5000),
    ]:
        if name == "primer" and sel == "bright":
            m = d.idx >= 4
            sel = "outside discovery fields"
        x = a[m]
        b = np.median(np.min(x, axis=1), axis=0)
        out.append(
            dict(
                sample=name,
                subset=sel,
                n=len(x),
                both=int(np.sum(np.all(x[:, :, 0] > 0, axis=1))),
                score=float(b[0]),
                max_control=float(b[12:349].max()),
                rotations_ge=int((b[12:349] >= b[0]).sum()),
            )
        )
    return out


if __name__ == "__main__":
    df = pd.DataFrame([row for n in ["train", "hold", "primer"] for row in test(n)])
    print(df.round(3).to_string(index=False))
    pd.testing.assert_frame_equal(
        df, pd.read_csv("summary.csv"), atol=3.0e-5, rtol=2.0e-4, check_dtype=False
    )


def run():

    root = Path(__file__).resolve().parent
    os.chdir(root)

    for name, targets, frames, expected in [
        ("pilot", "targets", "sample", [3, 5]),
        ("test", "screened", "visitlist", [3, 10]),
    ]:
        q = pd.read_csv(targets + ".csv", dtype={"source": str})
        images = pd.read_csv(frames + ".csv", index_col=0)
        images.index = images.index.map(str)
        d = pd.read_csv(name + "-objects.csv", dtype={"star": str})
        print(name, "eligible", len(d), "of", len(q), "targets, exposures", len(images))
        assert set(d.star).issubset(q.source) and not d.star.duplicated().any()
        for j, version in enumerate(["fixed", "adjusted"]):
            v = np.loadtxt(name + "-" + version + ".csv", delimiter=",").reshape(
                len(d), 2, 360
            )
            for mask in [
                np.ones(len(d), bool),
                np.minimum(d.peak, d.peak2).to_numpy() > 5000,
            ]:
                x = v[mask]
                med = np.median(x.min(axis=1), axis=0)
                both = int((x[:, :, 0] > 0).all(axis=1).sum())
                print(
                    name,
                    version,
                    both,
                    "of",
                    len(x),
                    "median",
                    round(med[0], 4),
                    "largest rotated",
                    round(max(med[12:349]), 4),
                )
                if mask.all():
                    assert both == expected[j]
                if version == "adjusted":
                    assert med[0] > max(med[12:349])
        if name == "pilot":
            old = set(images.obs_id)
            stars = set(q.source)
        else:
            assert not old.intersection(images.obs_id) and not stars.intersection(
                q.source
            )


if __name__ == "__main__":
    run()
