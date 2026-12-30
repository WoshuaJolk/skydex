"""Check the reduced audit and the sign counterfactuals. Run from any working directory."""

import pandas as pd, numpy as np
from pathlib import Path

root = Path(__file__).resolve().parent
d = pd.concat(
    [pd.read_csv(root / ("audit" + str(i) + ".csv")) for i in (1, 2)], ignore_index=True
)
q = d[d.sign3 != 0]
flip = q[q.sign3 == -1]
assert (len(d), len(q), len(flip), flip.event.nunique()) == (18403, 8950, 2400, 1226)
assert ((d.base < -5).sum(), ((d.base < -5) & (d.west > 10)).sum()) == (2795, 2773)
assert (q.base < -5).sum() == 1640
assert (np.where(q.sign3 == -1, q.west, q.base) < -5).sum() == 0
assert (flip.base > 0).sum() == 643
assert ((flip.sign2 != 0).sum(), (flip.sign2 == -1).sum()) == (1873, 1871)
flags = pd.read_csv(root / "flags.csv")
q = flags.query("sign3 == -1")
assert len(q) == 2400 and np.max(abs(q.v4_lon + q.v3_lon)) <= 1 / 3600 + 0.000002
a = pd.read_csv(root / "checks.csv")
b = a[a.alt < 0].merge(a[a.sign < 0], on=["event", "obs"])
assert len(b) == 5 and b.mid_km_x.min() > 4500 and b.mid_km_y.max() < 1.7
print(
    "Verified 2,400 sign conflicts in 1,226 events. Five Apophis station comparisons passed."
)
g = pd.read_csv(root / "geography.csv").merge(d, on="row", validate="1:1")
q = g.query("west_only")
print(q.groupby("sign3").size())
assert len(g) == 6404 and len(q) == 2653
assert (
    (q.sign3 == -1).sum() == 1527
    and (q.sign3 == 0).sum() == 1126
    and (q.sign3 == 1).sum() == 0
)
assert ((q.sign3 == 0) & (q.after2005 == 1)).sum() == 1094
assert len(q.merge(b[["event", "obs"]], on=["event", "obs"])) == 5
print(
    "Verified the separate state-code comparison including all five Apophis locations."
)
