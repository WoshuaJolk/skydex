#!/usr/bin/env python3
"""Counts-only audit (no shape-vs-flux statistics): 1055 exposure index
(stare counts per date), on-disk binaries slim inventory (files/exposures/
rows/mag-bin counts, schema), frozen stride subset expected list, and
catalogue file sizes for the subset from the m13 sizes cache (read-only).
Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, csv
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_m13bf"
os.makedirs(WORK, exist_ok=True)
out = {}

idx = pd.read_csv("data/index/exposures_1055.csv", dtype=str)
stare = idx[(idx["filt"] == "F146") & (idx["dither"] == "NONE") & (idx["quality"] == "OK")].copy()
stare["date"] = np.where(stare["exp"].str.startswith("r0105501001001"), 0,
                         np.where(stare["exp"].str.startswith("r0105502001001"), 1, -1))
out["index_counts"] = {
    "n_rows": int(len(idx)),
    "by_filt": {k: int(v) for k, v in idx["filt"].value_counts().sort_index().items()},
    "stare_F146_NONE_OK": int(len(stare)),
    "stare_by_date": {str(k): int(v) for k, v in stare["date"].value_counts().sort_index().items()},
    "stare_dates_span": {str(d): [str(g["start"].min()), str(g["start"].max())]
                          for d, g in stare.groupby("date")},
}
sel = []
for d in (0, 1):
    exps = sorted(stare.loc[stare["date"] == d, "exp"].tolist())
    chosen = exps[::72]
    sel += chosen
    out[f"date{d}_stride72"] = {"n_stare": len(exps), "chosen": chosen}
out["expected_subset_n_exp"] = len(sel)
pd.DataFrame([dict(exp=e, date=(0 if e.startswith("r0105501001001") else 1)) for e in sel]).to_csv(
    f"{WORK}/exposures_expected.csv", index=False)

# catalogue sizes for subset (m13 read-only sizes cache)
sizes = {}
try:
    for line in open("work/m13/sizes_1055_all.tsv"):
        k, s = line.rstrip("\n").split("\t")[:2]
        sizes[k] = int(s)
except Exception as e:
    out["sizes_cache_error"] = str(e)
tot = 0; missing = 0
for e in sel:
    for det in range(1, 19):
        key = f"roman/public/1055/L4/{e}_wfi{det:02d}_f146_cat.parquet"
        if key in sizes:
            tot += sizes[key]
        else:
            missing += 1
out["subset_cat_bytes_from_cache"] = tot
out["subset_cat_missing_in_cache"] = missing

# binaries slim inventory (counts only)
d = "work/muse_binaries/cat_slim/1055"
files = sorted(glob.glob(os.path.join(d, "*.parquet")))
info = {"dir": d, "nfiles": len(files), "magbin_counts": {}, "exposures": {}}
rows_tot = 0
for f in files:
    t = pq.read_table(f)
    if t.num_rows == 0:
        continue
    if "schema_first" not in info:
        info["schema_first"] = str(t.schema)
    df = t.to_pandas()
    rows_tot += len(df)
    exp = str(df["exp"].iloc[0])
    info["exposures"][exp] = info["exposures"].get(exp, 0) + int(len(df))
    mag = df["mag"].to_numpy(dtype=float) if "mag" in df else np.full(len(df), np.nan)
    bins = np.clip(((mag - 16.0) // 0.5).astype(int), 0, 14)
    for b in range(15):
        c = int((bins == b).sum())
        if c:
            info["magbin_counts"][f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}"] = info["magbin_counts"].get(f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}", 0) + c
info["nrows"] = rows_tot
out["binaries_slim1055"] = info

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(json.dumps({k: v for k, v in out.items() if k != "binaries_slim1055"}, indent=1, default=str))
print("slim1055 files", info["nfiles"], "rows", rows_tot, "exposures", sorted(info["exposures"]))
print("slim magbin counts", info["magbin_counts"])
print("AUDIT_DONE")
