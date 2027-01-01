#!/usr/bin/env python3
"""Counts-only audit for program 1026 (NO shape-vs-flux statistic):
bucket L4 listing counts per filter (exposure ids, detector files),
exposures_1026.csv counts if present, sibling-inventory cross-check
counts only. Run from project root on kurn, gated."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, json, re, sys
sys.path.insert(0, "code")
import s3util

WORK = "work/muse_1026bf"
os.makedirs(WORK, exist_ok=True)
out = {}

_, keys = s3util.ls("roman/public/1026/L4/")
filt_counts = {}
exp_by_filt = {}
det_files = {}
pat = re.compile(r"^(r[0-9]+_[0-9]+)_wfi([0-9]+)_([a-z][0-9]+)_cat\.parquet$")
for k, m, s in keys:
    base = k.rsplit("/", 1)[-1]
    mm = re.search(r"_([a-z][0-9]+)_cat\.parquet$", base)
    if mm:
        filt_counts[mm.group(1)] = filt_counts.get(mm.group(1), 0) + 1
    mm2 = pat.match(base)
    if mm2:
        filt_counts_key = mm2.group(3)
        exp_by_filt.setdefault(filt_counts_key, set()).add(mm2.group(1))
        if filt_counts_key == "f146":
            det_files.setdefault(mm2.group(1), {})[int(mm2.group(2))] = (k, s)
out["bucket_1026_L4"] = {
    "n_cat_keys": len(keys),
    "filt_cat_counts": filt_counts,
    "exposure_ids_by_filt": {f: sorted(v) for f, v in sorted(exp_by_filt.items())},
    "f146_detectors_by_exp": {e: sorted(d) for e, d in det_files.items()},
    "f146_keys": {e: {str(dd): v[0] for dd, v in sorted(d.items())} for e, d in det_files.items()},
}
print("1026 L4 cat keys:", len(keys), "filt counts:", filt_counts)
for f, v in sorted(exp_by_filt.items()):
    print(f" {f}: {len(v)} exposure(s) {sorted(v)[:5]}")

ep = "data/index/exposures_1026.csv"
if os.path.exists(ep):
    rows = list(csv.DictReader(open(ep)))
    out["exposures_1026_csv"] = {
        "n": len(rows),
        "by_filt": {f: sum(1 for r in rows if r.get("filt") == f) for f in sorted({r.get("filt") for r in rows})},
        "columns": list(rows[0].keys()) if rows else [],
    }
    print("exposures_1026.csv rows:", len(rows), out["exposures_1026_csv"]["by_filt"])
else:
    out["exposures_1026_csv"] = {"n": None, "note": "file absent on this host"}
    print("exposures_1026.csv absent")

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("AUDIT_DONE")
