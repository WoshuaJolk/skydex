"""Offline test. No archive access required."""

import numpy as np, pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parent
import os

os.chdir(root)
for name in ["2014i", "alternate", "2015VR"]:
    d = pd.read_csv(name + ".csv")
    a = (
        pd.read_csv(name + "-controls.csv")
        .values[:, 2:]
        .T.reshape(len(d), 2, 1, -1)
        .astype("f4")
    )
    assert len(a) == len(d)
    t = np.stack(
        [
            np.nanmean(np.clip(a[d.date.to_numpy() == key], -3.5, 3.5), 0)
            for key in sorted(d.date.unique())
        ]
    )
    good = np.isfinite(t).all(axis=(0, 1, 2)) & (
        np.isfinite(a).all(axis=(1, 2)).mean(0) >= 0.75
    )
    z = np.mean(t, 0)[:, 0, good] * np.sqrt(len(t))
    right = (np.abs(z[:, 1:]) >= np.abs(z[:, :1])).sum(1)
    print(
        name,
        len(d),
        "images",
        len(t),
        "dates",
        good.sum() - 1,
        "controls",
        z[:, 0].round(3),
        "absolute exceedances",
        right,
    )
    if name == "2014i":
        assert right.tolist() == [1, 0] and good.sum() == 617
        assert np.all(a[:, 0, 0, 0] > 0)
    if name == "alternate":
        assert right.tolist() == [0, 0]
d = pd.read_csv("late.csv")
print("Augmented arc (days)", round(d.mjd.max() - d.mjd.min(), 4))
print("Prior arc (days)", round(d.mjd.max() - d.mjd.iloc[2:].min(), 4))
print("Chi squared", np.sum((d.res_e**2 + d.res_n**2) / d.sigma**2))
a = pd.read_csv("2014i-ast.csv")
print("Usable centroids", ((a.snr >= 4) & ~a.limit).sum(), "of", len(a))
assert ((a.snr >= 4) & ~a.limit).sum() == 5
p = pd.read_csv("forecast-tests.csv", dtype={"id": str})
p = p[p.id == "4064105283421045760"].set_index("model")
cross = p.sig / p.earth * 6378.137
np.testing.assert_allclose(cross, p.cross_sd_km)
print(p[["time", "miss", "earth", "cross_sd_km", "time_sd_s"]].round(4))
print("Time change (s)", (p.mjd.late - p.mjd.gct) * 86400)
assert round((p.mjd.late - p.mjd.gct) * 86400) == 281
assert round(cross.late) == 701 and round(cross.gct) == 1093
a = pd.read_csv("omit.csv")
print("Earth intersections after omitting one night", sum(a.inside), "of", len(a))
assert a.inside.all() and len(a) == d.date.nunique() == 23
print(
    "Alternative integrator, largest time difference (s)",
    pd.read_csv("integration.csv").delta_s.abs().max(),
)
for step in [0.5, 0.25]:
    p = pd.read_csv("dyn" + str(step) + "-10000000angles.csv")
    print("3:2 angle, maximum unwrapped range in turns", step, p.max_wind.iloc[0])

import runpy

runpy.run_path("station_test.py")
