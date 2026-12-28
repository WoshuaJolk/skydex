"""Recalculate the track ranks and separately report the pilot, replication and later years."""

import pandas as pd, numpy as np
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
q = pd.read_csv("points.csv")
ref = pd.read_csv("summary.csv", dtype={"group": str}).set_index("group")
if Path("controls.csv").exists():
    z = np.loadtxt("controls.csv", delimiter=",")
else:
    z = np.vstack([np.loadtxt(f"grid-{i}.csv", delimiter=",") for i in range(1, 5)])
assert z.shape == (375, 437) and len(q) == q.date.nunique() == 375
np.testing.assert_allclose(z[:, 0], q.s, rtol=1.0e-6)
pilot = q.filefracday.isin(pd.read_csv("first.csv").filefracday).to_numpy()
year = q.date.str[:4].astype(int).to_numpy()
for k, m in [
    ("all", year > 0),
    ("first", pilot),
    ("replicate", (year < 2025) & ~pilot),
    ("late", year >= 2025),
] + [(str(j), year == j) for j in np.unique(year)]:
    n = len(z[m])
    counts = np.isfinite(z[m]).sum(0)
    scores = np.nansum(np.clip(z[m], -3.5, 3.5), 0) / np.sqrt(np.maximum(1, counts))
    ctrl = scores[1:][counts[1:] >= 0.8 * n]
    rank = sum(abs(ctrl) >= abs(scores[0]))
    a = ref.loc[k]
    assert int(a.n) == n and a.beats == rank and abs(a.score - scores[0]) < 0.00001
    print(
        k,
        n,
        "nights, positive",
        int((z[m, 0] > 0).sum()),
        "score",
        round(scores[0], 3),
        "absolute control maximum",
        round(abs(ctrl).max(), 3),
        "exceedances",
        rank,
        len(ctrl),
    )
print(
    ref.loc[
        "late",
        ["start", "end", "e", "n_offset", "sep", "sigma_e", "sigma_n", "nsc_sep"],
    ]
)
d = pd.read_csv("science-dates.csv")
a = np.loadtxt("science-grid.csv", delimiter=",")
assert a.shape == (66, 437)
assert list(d.date) == list(q.date[year >= 2025])
np.testing.assert_allclose(a[:, 0], d.score, rtol=1.0e-6)
for r in pd.read_csv("science-summary.csv", dtype={"group": str}).itertuples():
    m = (
        np.ones(len(d), bool)
        if r.group == "all"
        else d.date.str.startswith(r.group).to_numpy()
    )
    count = np.isfinite(a[m]).sum(0)
    hh = np.nansum(np.clip(a[m], -3.5, 3.5), axis=0) / np.sqrt(np.maximum(count, 1))
    v = hh[1:][count[1:] >= 0.8 * m.sum()]
    np.testing.assert_allclose(
        [m.sum(), sum(a[m, 0] > 0), hh[0], max(abs(v)), sum(abs(v) >= abs(hh[0]))],
        [r.n, r.positive, r.score, r.max_abs, r.beats],
        rtol=1e-6,
    )
    print(
        "science",
        r.group,
        r.n,
        r.positive,
        round(r.score, 3),
        round(r.max_abs, 3),
        r.beats,
    )
