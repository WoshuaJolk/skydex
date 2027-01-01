#!/usr/bin/env python3
"""Counts-only audit (no shape-vs-flux statistics): slim inventories for
1049/1062, transients-cache inventory for 1084, mag-bin COUNTS per
(program,filter), exposure lists. Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, csv, re
import numpy as np
import pyarrow.parquet as pq

WORK = "work/muse_bfdeepfields"
os.makedirs(WORK, exist_ok=True)
out = {"sources": {}}

def slim_audit(name, d):
    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    info = {"dir": d, "nfiles": len(files), "exps": {}, "magbin_counts": {}}
    exps = set()
    for f in files:
        t = pq.read_table(f, columns=["mag", "prog", "filt", "exp", "det"])
        n = t.num_rows
        if n == 0:
            continue
        df = t.to_pandas()
        exps.add((str(df["exp"].iloc[0]), str(df["filt"].iloc[0]).upper()))
        key = f"{df['prog'].iloc[0]}_{str(df['filt'].iloc[0]).upper()}"
        mb = info["magbin_counts"].setdefault(key, {})
        bins = np.clip(((df["mag"].to_numpy(float) - 16.0) // 0.5).astype(int), 0, 14)
        for b in range(15):
            c = int((bins == b).sum())
            if c:
                mb[f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}"] = mb.get(f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}", 0) + c
        info["nfiles_rows"] = info.get("nfiles_rows", 0) + n
    info["exposures"] = sorted([list(e) for e in exps])
    info["n_exposures"] = len(exps)
    out["sources"][name] = info
    return info

slim_audit("1049_binaries_slim", "work/muse_binaries/cat_slim/1049")
slim_audit("1062_psfshape_slim", "work/muse_psfshape/cat_slim/1062")

# 1084 transients cache: inventory only (file names, schema of first, rows per file sample)
d1084 = "work/transients/cat/1084"
files = sorted(glob.glob(os.path.join(d1084, "*.parquet")))
info1084 = {"dir": d1084, "nfiles": len(files), "sample": []}
if files:
    t0 = pq.read_table(files[0])
    info1084["schema_first_file"] = str(t0.schema)
    # exp/filt extracted from filename
    pat = re.compile(r"^(r\d+)_(\d+)_([a-z0-9]+)\.parquet$")
    exps = {}
    for f in files:
        m = pat.match(os.path.basename(f))
        if m:
            exps.setdefault((m.group(1) + "_" + m.group(2), m.group(3).upper()), 0)
            exps[(m.group(1) + "_" + m.group(2), m.group(3).upper())] += 1
    info1084["exposures_in_cache"] = sorted([list(k) + [v] for k, v in exps.items()])
    info1084["n_exposures_in_cache"] = len(exps)
    for f in files[:3]:
        tt = pq.read_table(f, columns=["psf_flux", "det"] if "det" in t0.column_names else ["psf_flux"])
        info1084["sample"].append({"file": os.path.basename(f), "rows": int(tt.num_rows)})
out["sources"]["1084_transients_cache"] = info1084

# exposure index counts (already known, recorded verbatim)
for p in (1049, 1062, 1084):
    rows = list(csv.DictReader(open(f"data/index/exposures_{p}.csv")))
    out[f"exposures_{p}_csv"] = {"n": len(rows),
        "by_filt": {f: sum(1 for r in rows if r["filt"] == f) for f in sorted({r["filt"] for r in rows})}}

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
for k, v in out["sources"].items():
    print(k, {kk: vv for kk, vv in v.items() if kk not in ("exposures", "exposures_in_cache", "schema_first_file", "magbin_counts")})
    if "magbin_counts" in v:
        for kk, vv in sorted(v["magbin_counts"].items()):
            print("  ", kk, vv)
print("1084 cached exposures:", out["sources"]["1084_transients_cache"].get("n_exposures_in_cache"))
print("AUDIT_DONE")
