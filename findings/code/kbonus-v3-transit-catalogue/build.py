"""Rebuild the Skydex tables and optionally render the six figures from the published Kepler Bonus v3 release. Pass the paper.py figures directory as argument 2 for Poppler and cwebp."""
from pathlib import Path
import sys
import hashlib

import subprocess
from tempfile import TemporaryDirectory
import numpy as np
import pandas as pd

out = Path(__file__).resolve().parent
assets = out.parents[1] / "assets" / out.name
assets.mkdir(parents=True, exist_ok=True)
root = Path(sys.argv[1]) / "catalogue/v3"


def load(name, cols=None):
    path = root / (name + ".parquet")
    print(path.name, hashlib.sha256(path.read_bytes()).hexdigest())
    return pd.read_parquet(path, columns=cols)


def save(table, name):
    file = out / (name + ".csv")
    table.to_csv(file, index=False, lineterminator="\n")
    assert file.stat().st_size <= 500000, file
    check = pd.read_csv(file, dtype=str, keep_default_na=False)
    for col in table:
        original = table[col].reset_index(drop=True)
        if original.dtype.kind == "f":
            np.testing.assert_array_equal(check[col].replace("", "nan").astype(original.dtype), original)
        else:
            assert check[col].tolist() == original.astype("string").fillna("").tolist(), col


a = load("candidates")
m = load("boi-members")
sources = load("sources", ["source_id", "kic", "origin_tpf_kic", "ra", "dec", "G"])
assert len(a) == a.boi_id.nunique() == 1408
assert a.source_id.nunique() == 1251 and a.localization.eq("ON_STAR").all()
assert len(m) == 1864 and not m.duplicated(["lane", "signal_id"]).any()
keys = ["boi_id", "source_id", "lane", "signal_id"]
assert len(a.merge(m[m.selected], on=keys, validate="1:1")) == m.selected.sum() == len(a)
assert len(m.merge(a[["boi_id", "source_id"]], validate="m:1")) == len(m)
flags = [col for col in m if col.startswith("flag_")]
review = m.groupby("boi_id")[flags].any()
assert review.any(axis=1).sum() == 54
d = a.merge(sources, how="left", validate="m:1").join(review, on="boi_id")
assert d.ra.between(0, 360).all() and d.dec.between(-90, 90).all()
d["kic"] = d.kic.astype("Int64").replace(0, pd.NA)
d["timing_match"] = d.kepler_signals.fillna("").ne("")
d["confirmed_timing"] = d.kepler_signals.str.contains("CONFIRMED", na=False)
assert (d.timing_match.sum(), d.confirmed_timing.sum()) == (163, 12)
cols = ["boi_id", "source_id", "kic", "origin_tpf_kic", "ra", "dec", "G", "period",
        "t0", "tdur", "depth_ppt", "mes", "num_good_transits", "lane", "lanes",
        "timing_match", "confirmed_timing"] + flags
save(d[cols], "catalog")
save(m, "boi-members")
for i in range(3):
    save(a.iloc[i*480:(i+1)*480], f"candidates-{i+1}")

print(d.lanes.value_counts(), review.sum(), sep="\n")

# The original six PDFs are produced by pipeline/calibration/paper.py figures.
if len(sys.argv) > 2:
    sizes = dict(pipeline=1550, example=1050, localization=1550,
                 periods=1050, efficiency=835, vetting=1550)
    with TemporaryDirectory() as tmp:
        for name, size in sizes.items():
            pdf = Path(sys.argv[2]) / (name + ".pdf")
            webp = assets / (name + ".webp")
            subprocess.run(["pdftoppm", "-scale-to", str(size), "-png", "-singlefile",
                            pdf, Path(tmp) / name], check=True)
            subprocess.run(["cwebp", "-quiet", "-lossless", Path(tmp) / (name + ".png"),
                            "-o", webp], check=True)
            assert webp.stat().st_size <= 150000, webp
