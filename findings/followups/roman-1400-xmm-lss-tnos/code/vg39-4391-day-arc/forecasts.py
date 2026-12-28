from compact import seed

"""Verify the locked trajectories independently with the packaged integrator."""
import numpy as np, pandas as pd
from dynamics import base, sec, norm, axes, directions, elements
from refit import columns


def main():
    f = base / "forecast"
    d = pd.read_csv(f / "predictions.csv", float_precision="round_trip")
    states = pd.read_csv(f / "models.csv", float_precision="round_trip")
    assert len(d) == 35 * 21 and len(states) == 21
    seeds = seed()
    residuals = []
    for r, (_, a) in zip(
        states.itertuples(index=False), d.groupby("label", sort=False)
    ):
        assert len(a) == 35 and (abs(a["mode"] - r.mode) < 1e-8).all()
        z = np.array([r.x, r.y, r.z, r.vx, r.vy, r.vz])
        if r.mode == -1.2:
            np.testing.assert_allclose(z, seeds["z"], rtol=0.0, atol=1.0e-13)
        residuals.extend(
            norm(directions(z, a) - axes(a.ra.values, a.de.values)[0]) * sec
        )
    assert np.max(residuals) < 0.001
    a = pd.read_csv(f / "extra_refined.csv", float_precision="round_trip")
    z = seed()["pilot"]
    delta = norm(directions(z, a) - axes(a.ra.values, a.de.values)[0]) * sec
    assert np.max(delta) < 0.001
    pil = pd.read_csv(base / "final_chips.csv")
    locked = pil[pil.step.isin(["train", "check", "later"])]
    extra = pil[pil.step.eq("new")]
    assert len(extra) == 6 and not set(extra.date).intersection(locked.date)
    print(
        "Replayed the 735 search forecasts and secondary coordinates. Maximum error in arcsec",
        max(max(residuals), max(delta)),
    )
    print("Six fresh dates are disjoint from prior data.")


if __name__ == "__main__":
    main()
