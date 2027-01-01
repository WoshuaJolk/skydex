#!/usr/bin/env python3
"""Audit on-disk program-1007 L4 shape inputs for muse_1007psfspatial.
Counts/schema/exposure-inventory ONLY (no fwhm/ellipticity/shape statistic).
Defines the frozen Tier B stride subset (per filter indices 0,8,...,56 of the
sorted direct-exposure list). Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob
import json
import re

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_1007psfspatial"
os.makedirs(WORK, exist_ok=True)
out = {}

# --- Tier A candidate: muse_1007varnative points_parts (read-only) ---
parts = sorted(glob.glob("work/muse_1007varnative/points_parts/*.parquet"))
done = sorted(glob.glob("work/muse_1007varnative/points_parts/*.parquet.done"))
rows = 0
cols = None
filts, dets, expids = set(), set(), set()
unreadable = []
for f in parts:
    try:
        pf = pq.ParquetFile(f)
        rows += int(pf.metadata.num_rows)
        if cols is None:
            cols = pf.schema_arrow.names
        t = pf.read(columns=["filt", "det", "expid"])
        filts.update(int(v) for v in np.unique(t.column("filt").to_numpy(zero_copy_only=False)))
        dets.update(int(v) for v in np.unique(t.column("det").to_numpy(zero_copy_only=False)))
        expids.update(int(v) for v in np.unique(t.column("expid").to_numpy(zero_copy_only=False)))
    except Exception as e:
        unreadable.append(f"{f}: {e}")
out["tierA_varnative"] = dict(
    dir="work/muse_1007varnative/points_parts (read-only)",
    nparts=len(parts), ndone=len(done), rows=rows, columns=cols,
    filt_codes=sorted(filts), dets=sorted(dets), nexpids=len(expids),
    expid_min=min(expids) if expids else None, expid_max=max(expids) if expids else None,
    unreadable=unreadable,
    note="columns audited 2026-12-13: has fwhm/sharp/ext/flags; NO ellipticity, orientation, semimajor, nn_distance")

# --- sibling caches (schema/counts only) ---
for name, path in (("pmroman_det1007", "work/muse_1007pmroman/det_1007.parquet"),
                   ("orphan_sample1007", "work/muse_1007orphan/sample_1007.parquet")):
    try:
        pf = pq.ParquetFile(path)
        out[name] = dict(path=path, rows=int(pf.metadata.num_rows), columns=pf.schema_arrow.names)
    except Exception as e:
        out[name] = dict(path=path, error=str(e))

# --- exposure/visit inventory (diff1007 exposure_names, read-only) ---
en = pd.read_csv("work/diff1007/exposure_names_1007.csv", dtype={"visit": str, "filt": str})
en["exp"] = en["visit"] + "_" + en["expnum"].astype(int).astype(str).str.zfill(4)
out["exposures1007"] = dict(nrows=len(en), nvisits=int(en["visit"].nunique()),
                            per_filter={k: int(v) for k, v in en.groupby("filt").size().items()},
                            visits=sorted(en["visit"].unique().tolist()))
en.to_csv(f"{WORK}/exposure_names_1007_copy.csv", index=False)

# --- bucket key inventory for 1007 L4 direct cats (keys.tsv; no re-listing) ---
per_filt = {}
pat = re.compile(r"([A-Za-z0-9]+_[0-9]+)_wfi\d\d_(f\d+)_cat\.parquet")
ids_by_filt = {}
with open("data/index/keys.tsv") as fh:
    for line in fh:
        key = line.split("\t")[0].strip()
        if not key.startswith("roman/public/1007/L4/"):
            continue
        name = key.rsplit("/", 1)[-1]
        m = pat.fullmatch(name)
        if m:
            ids_by_filt.setdefault(m.group(2), set()).add(m.group(1))
            per_filt[m.group(2)] = per_filt.get(m.group(2), 0) + 1
subset = []  # frozen: per filter, sorted expids at indices [0,9,18,27,36,45,54,63]
# (step 9, not 8: step 8 over 4-exposure visits would land only on _0001)
idxs = [0, 9, 18, 27, 36, 45, 54, 63]
for filt in sorted(ids_by_filt):
    lst = sorted(ids_by_filt[filt])
    for i in idxs:
        if i < len(lst):
            subset.append(dict(exp=lst[i], filt=filt.upper(), idx_in_filter=i))
out["bucket1007L4"] = dict(det_cats_per_filter=per_filt,
                           exposures_per_filter={k: len(v) for k, v in ids_by_filt.items()},
                           tierB_stride_indices=idxs, tierB_n=len(subset), tierB_subset=subset)
with open(f"{WORK}/exposure_subset_tierB.json", "w") as fh:
    json.dump(subset, fh, indent=1)

# skycell / neighbours: any existing 1007 psfspatial draft on disk?
out["dedup_dirs"] = sorted(glob.glob("skydex/muse_*psfspatial/*"))

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("tierA parts", len(parts), "done", len(done), "rows", rows, "cols ok", cols is not None)
print("tierA filts", sorted(filts), "dets", sorted(dets), "nexpids", len(expids), "unreadable", len(unreadable))
print("exposures1007 rows", len(en), "visits", en["visit"].nunique(), en.groupby("filt").size().to_dict())
print("bucket per_filter cats", per_filt, "tierB n", len(subset))
print("AUDIT_DONE")
