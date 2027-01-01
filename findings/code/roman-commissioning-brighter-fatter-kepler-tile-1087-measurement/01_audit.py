#!/usr/bin/env python3
"""Counts/schema-only audit (no shape-vs-flux statistics): inventories of
on-disk 1087 products (pm Tier-A slim exposure list, keplerpsfspatial
Tier-B slim), keys.tsv 1087 L4 counts, schema of one cached full L4 cat.
Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, re
import numpy as np
import pyarrow.parquet as pq

WORK = "work/muse_kepbf"
os.makedirs(WORK, exist_ok=True)
out = {"sources": {}}

# Tier A: pm slim, one file per exposure (all detectors), schema limited
d = "work/pm/kepler1087/roman"
files = sorted(glob.glob(os.path.join(d, "*.parquet")))
exps = sorted(set(re.sub(r"_f146\.parquet$", "", os.path.basename(f)) for f in files))
rows_total = 0
for f in files:
    rows_total += pq.ParquetFile(f).metadata.num_rows
t0 = pq.read_table(files[0]) if files else None
out["sources"]["1087_pm_tierA"] = {
    "dir": d, "nfiles": len(files), "n_exposures": len(exps),
    "exposures_first_last": [exps[0], exps[-1]] if exps else [],
    "rows_metadata_total": int(rows_total),
    "schema_first_file": t0.column_names if t0 is not None else [],
}
with open(f"{WORK}/exposures_all1087.txt", "w") as fh:
    fh.write("\n".join(exps) + "\n")

# Tier B: keplerpsfspatial slim_b (stride-40 subset, 25 exp x 18 det)
d2 = "work/muse_keplerpsfspatial/cat_slim_b"
files2 = sorted(glob.glob(os.path.join(d2, "*.parquet")))
exps2 = sorted(set(os.path.basename(f).rsplit("_wfi", 1)[0] for f in files2))
rows2 = 0
mb = {}
for f in files2:
    rows2 += pq.ParquetFile(f).metadata.num_rows
    try:
        t = pq.read_table(f, columns=["mag"])
        mags = t.column("mag").to_numpy(zero_copy_only=False)
        bins = np.clip(((mags - 16.0) // 0.5).astype(int), 0, 14)
        for b in range(15):
            c = int((bins == b).sum())
            if c:
                k = f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}"
                mb[k] = mb.get(k, 0) + c
    except Exception as e:
        print("tierB mag read fail", f, e, flush=True)
t2 = pq.read_table(files2[0]) if files2 else None
out["sources"]["1087_keplerpsfspatial_tierB"] = {
    "dir": d2, "nfiles": len(files2), "n_exposures": len(exps2),
    "rows_metadata_total": int(rows2),
    "schema_first_file": t2.column_names if t2 is not None else [],
    "magbin_counts_slim_window": mb,
}

# keys.tsv: 1087 L4 cat keys (counts only)
ncat = 0; expkeys = set()
pat = re.compile(r"roman/public/1087/L4/(r\d+_\d+)_wfi\d+_f146_cat\.parquet")
nlines = 0
try:
    with open("data/index/keys.tsv") as fh:
        for line in fh:
            nlines += 1
            m = pat.search(line)
            if m:
                ncat += 1; expkeys.add(m.group(1))
except FileNotFoundError:
    print("keys.tsv missing", flush=True)
out["sources"]["keys_tsv_1087_L4"] = {"lines_scanned": nlines, "cat_keys": ncat,
                                      "distinct_exposures": len(expkeys)}

# one cached full L4 cat: schema + exposure time metadata only
full = sorted(glob.glob("work/dyson/chanA/l4/*_f146_cat.parquet"))
fin = {}
if full:
    pf = pq.ParquetFile(full[0])
    fin = {"file": os.path.basename(full[0]), "nrows": pf.metadata.num_rows,
           "columns": pf.schema_arrow.names}
    md = pf.metadata.metadata or {}
    for k in (b"roman.meta.exposure.exposure_time", b"roman.meta.exposure.effective_exposure_time",
              b"roman.meta.observation.exposure"):
        if k in md:
            fin[k.decode()] = md[k].decode(errors="ignore")
out["sources"]["cached_full_L4_example"] = fin

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1)[:4000], flush=True)
print("AUDIT_DONE")
