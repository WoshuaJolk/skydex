"""Write the portable control grids from the DECam measurements."""

from pathlib import Path
import numpy as np
import pandas as pd
import warnings


def save_tables(src, out):
    d = np.load(src / "new-controls.npz")
    alt = np.load(src / "reference.npz")
    m = np.load(src / "motion.npz")
    c = np.load(src / "orbit-compare.npz")
    assert np.array_equal(d["keys"], c["keys"])
    assert np.array_equal([k.split("-")[0] for k in d["keys"]], m["keys"])
    assert np.allclose(d["scores"][:, 0], c["z"][:, 0], equal_nan=True, atol=1.0e-4)
    for data, name in [(d, "first"), (alt, "second")]:
        for i, stat in enumerate(("central", "filter")):
            a = pd.DataFrame(data["scores"][:, i].T, columns=data["keys"])
            a.to_csv(out / f"{name}-{stat}.csv", index=False, float_format="%.6g")
    g = pd.DataFrame(d["shifts"], columns=["east", "north"])

    def means(tab, label, names):
        use = np.isfinite(tab).all(1)
        g[label + "_n"] = use.sum(axis=0)
        z = np.where(use[:, None, :], np.clip(tab, -4, 4), np.nan)
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message="Mean of empty slice")
            g[[label + "_" + t for t in names]] = np.nanmean(z, axis=0).T

    for day in sorted(set(d["days"])):
        means(m["values"][d["days"] == day], day, ["path", "fixed", "reverse"])
    for group in (0, 4, 2, 5):
        means(c["z"][c["group"] == group], "pair" + str(group), ["joint", "ground"])
    g.to_csv(out / "diagnostics.csv", index=False, float_format="%.8g")


if __name__ == "__main__":
    save_tables(Path.cwd(), Path.cwd())
