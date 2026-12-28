from compact import load_chips, seed

"""Sensitivity to keeping the single high-background patch at unchanged noise weights."""
from dynamics import base
from refit import heliocentric
import native
import numpy as np, pandas as pd


def compare():
    q = pd.read_csv(base / "final_chips.csv", float_precision="round_trip")
    a = load_chips()
    data = pd.read_csv(base / "astrometry.csv", float_precision="round_trip")
    state = seed()
    model = native.prep(
        "K004",
        q,
        a["im"],
        a["psf"],
        a["J"],
        np.ones(len(q), bool),
        state,
        data,
        include_noisy=True,
    )
    out, z, B, g, cov = native.fit("K004", model, report=False, save=False)
    assert out.use.sum() == 94
    b = pd.read_csv(base / "final_fit.csv")
    bad = b[~b.use]
    assert len(bad) == 1 and bad.tile.iloc[0] == "c4d_171222_030650-15"
    h = heliocentric(z[None])
    h["n"] = int(out.use.sum())
    h["retained"] = bad.tile.iloc[0]
    h["patch_rms"] = np.sqrt(bad.chi_sky.iloc[0])
    ref = pd.read_csv(base / "final_heliocentric.csv").iloc[0]
    h["delta_a"] = h.a - ref.a
    h["delta_q"] = h.q - ref.q
    assert (
        abs(h.delta_a.iloc[0] - pd.read_csv(base / "all94.csv").delta_a.iloc[0])
        < 0.00002
    )
    print(h.round(8).to_string(index=False))


if __name__ == "__main__":
    compare()
