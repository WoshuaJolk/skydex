"""Offline checks of the coverage accounting and available sky solutions."""

from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent


def table(name):
    return pd.read_csv(root / (name + ".csv"))


m = table("images")
c = table("detectors")
f = table("latitude")
a = table("repeats")
t = table("sensitivity").set_index("selection")
out = table("outside")
keys = ["sec", "cam", "ccd"]
assert m.name.is_unique and len(m[m.epoch == "middle"]) == 352
assert m.groupby(keys).use.sum().eq(1).all()
assert len(c) == 352 and c[keys].drop_duplicates().shape[0] == 352
assert (c.hits >= c.cells).all() and c.cells.min() > 0
assert c.edge_deg.max() < 10 and c.camera_deg.max() < 20
assert m[m.use == 1].ctype.str.startswith("RA").all()
bad = m[~m.ctype.str.startswith("RA")]
assert bad.epoch.eq("middle").all()
fixed = c[c.epoch != "middle"]
assert len(fixed) == len(bad)
assert fixed.merge(bad, on=keys).shape[0] == len(fixed)
assert len(m) == 352 + 2 * len(bad)
assert ((f.selected >= f.in30) & (f.in30 >= f.in20) & (f.in20 >= f.on_detector)).all()
assert f.selected.sum() == a.ids.sum() == 166287
assert a.groupby("Type").ids.sum().to_dict() == {"G": 166265, "Q": 22}
assert f.on_detector.sum() == a[a.hits > 0].ids.sum() == t.loc["all_hits", "unique_ID"]
assert c.hits.sum() == t.loc["all_hits", "hits"]
assert c.cells.sum() == t.loc["cell_0", "hits"]
assert c.loc[c.sec.isin([22, 23]), "cells"].sum() == t.loc["cell_0", "pilot"]
assert c.loc[c.epoch == "middle", "cells"].sum() == t.loc["cell_0_mid", "hits"]
assert out.offset.min() > 30 and out["GLADE+"].is_unique
print("Catalogue and sky counts:", f.sum().to_dict())
print("Smallest CCD at S42-44:", c[c.sec.between(42, 44)].cells.min())
print("Missing middle solutions and recovered cells:", len(bad), fixed.cells.sum())
print("Largest sampled offset from camera axis (deg):", c.camera_deg.max())
print("Repeated visits counted separately:")
print(t.to_string())
print(
    "Per-object counts by catalogue type:",
    a[a.hits > 0].groupby("Type").ids.sum().to_dict(),
)
