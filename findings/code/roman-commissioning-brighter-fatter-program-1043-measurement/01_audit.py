#!/usr/bin/env python3
"""Counts/schema-only audit (no shape-vs-flux statistics): inventories of
on-disk 1043 products (sibling deepvar/colvar exposure lists, keys.tsv 1043
L4 counts per filter, schema of cached compact cats, Skydex index grep for
brighter/fatter). Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, re
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_1043bf"
os.makedirs(WORK, exist_ok=True)
out = {"sources": {}}
EPOCHS = {"E1": ("2026-09-20", "2026-10-08"), "E2": ("2026-10-14", "2026-11-06"),
          "E3": ("2026-11-11", "2026-12-06")}

for name, path in (("deepvar", "work/muse_1043deepvar/exposures.csv"),
                   ("colvar213", "work/muse_1043colvar213/exposures.csv")):
    info = {"path": path, "exists": os.path.exists(path)}
    if info["exists"]:
        df = pd.read_csv(path, dtype={"exp": str, "filt": str, "date": str})
        info["n_rows"] = int(len(df))
        info["filt_counts"] = {str(k): int(v) for k, v in df["filt"].value_counts().items()}
        info["date_min_max"] = [str(df["date"].min()), str(df["date"].max())]
        per = {}
        for ep, (d0, d1) in EPOCHS.items():
            g = df[(df["date"] >= d0) & (df["date"] <= d1)]
            per[ep] = {str(k): int(v) for k, v in g["filt"].value_counts().items()}
            per[ep]["_total"] = int(len(g))
            per[ep]["_dates"] = sorted(g["date"].unique().tolist())
        info["epoch_filt_counts"] = per
    out["sources"][name] = info

# keys.tsv: 1043 L4 cat keys per filter (counts only)
nlines = 0
per_filt = {}
pat = re.compile(r"roman/public/1043/L4/(r\d+_\d+)_wfi\d+_([a-z0-9]+)_cat\.parquet")
try:
    with open("data/index/keys.tsv") as fh:
        for line in fh:
            nlines += 1
            m = pat.search(line)
            if m:
                filt = m.group(2).upper()
                d = per_filt.setdefault(filt, {"cat_keys": 0, "exps": set()})
                d["cat_keys"] += 1
                d["exps"].add(m.group(1))
except FileNotFoundError:
    print("keys.tsv missing", flush=True)
out["sources"]["keys_tsv_1043_L4"] = {
    "lines_scanned": nlines,
    "per_filt": {k: {"cat_keys": v["cat_keys"], "distinct_exposures": len(v["exps"])}
                 for k, v in sorted(per_filt.items())},
}

# schema + row-count metadata of cached compact cats (no statistic)
for name, pattern in (("deepvar_catcompact", "work/muse_1043deepvar/cache/catcompact/*.parquet"),
                      ("colvar213_cache", "work/muse_1043colvar213/cache/catcompact/*.parquet")):
    files = sorted(glob.glob(pattern))
    entry = {"pattern": pattern, "nfiles": len(files)}
    if files:
        pf = pq.ParquetFile(files[0])
        entry["example_file"] = os.path.basename(files[0])
        entry["schema_first_file"] = pf.schema_arrow.names
        entry["nrows_first_file"] = int(pf.metadata.num_rows)
    out["sources"][name] = entry

# Skydex index grep (dedup only): lines mentioning brighter/fatter
hits = []
idx = "work/skydex_index/findings.csv"
if os.path.exists(idx):
    with open(idx, errors="ignore") as fh:
        for i, line in enumerate(fh):
            if re.search(r"brighter|fatter", line, re.I):
                hits.append(line.strip()[:300])
out["sources"]["skydex_index_brighter_fatter"] = {"path": idx, "n_hit_lines": len(hits), "hits_sample": hits[:10]}

# bf-folder inventory (names only)
out["sources"]["bf_folders"] = {
    "code": sorted(os.path.basename(p) for p in glob.glob("code/muse_*bf*")),
    "work": sorted(os.path.basename(p) for p in glob.glob("work/muse_*bf*")),
    "skydex": sorted(os.path.basename(p) for p in glob.glob("skydex/muse_*bf*")),
}

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1)[:6000], flush=True)
print("AUDIT_DONE")
