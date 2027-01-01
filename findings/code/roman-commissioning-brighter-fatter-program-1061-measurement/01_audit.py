#!/usr/bin/env python3
"""Counts/schema-only audit (no shape-vs-flux statistics): inventories of
on-disk 1061 products (exposures_1061.csv, muse_1061psfspatial slim),
keys.tsv 1061 L4 counts per filter. Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, glob, json, re
from collections import Counter
import pyarrow.parquet as pq

WORK = "work/muse_1061bf"
os.makedirs(WORK, exist_ok=True)
out = {"sources": {}}

# exposures index: counts only (filt, quality, exptime summarised; no shapes)
rows = []
try:
    with open("data/index/exposures_1061.csv") as fh:
        for r in csv.DictReader(fh):
            rows.append(r)
except FileNotFoundError:
    rows = []
out["sources"]["exposures_1061_csv"] = {
    "nrows": len(rows),
    "by_filt": dict(Counter(r.get("filt", "") for r in rows)),
    "by_filt_quality": {f"{k[0]}|{k[1]}": v for k, v in Counter((r.get("filt", ""), r.get("quality", "")) for r in rows).items()},
    "exptime_by_filt": {f: sorted(set(r.get("exptime", "") for r in rows if r.get("filt") == f))
                         for f in sorted(set(r.get("filt", "") for r in rows))},
    "first_last_start": [min((r.get("start", "") for r in rows), default=""),
                         max((r.get("start", "") for r in rows), default="")],
}
with open(f"{WORK}/exposures_all1061.txt", "w") as fh:
    for r in sorted(rows, key=lambda z: z.get("exp", "")):
        fh.write(f"{r.get('exp','')}\t{r.get('filt','')}\t{r.get('quality','')}\t{r.get('start','')}\t{r.get('exptime','')}\n")

# 1061psfspatial slim: file counts/schema only (audit/cross-check input, not primary)
d2 = "work/muse_1061psfspatial/cat_slim"
files2 = sorted(glob.glob(os.path.join(d2, "*.parquet")))
exps2 = sorted(set(os.path.basename(f).rsplit("_wfi", 1)[0] for f in files2))
rows2 = 0
try:
    t2 = pq.read_table(files2[0]) if files2 else None
    cols2 = t2.column_names if t2 is not None else []
except Exception as e:
    cols2 = [f"read_fail: {e}"]
for f in files2:
    try:
        rows2 += pq.ParquetFile(f).metadata.num_rows
    except Exception:
        pass
out["sources"]["1061_psfspatial_slim"] = {
    "dir": d2, "nfiles": len(files2), "n_exposures_meta": len(exps2),
    "rows_metadata_total": int(rows2), "schema_first_file": cols2,
    "first_file": os.path.basename(files2[0]) if files2 else "",
}

# keys.tsv: 1061 L4 cat keys per filter (counts only)
pat = re.compile(r"roman/public/1061/L4/(r\d+_\d+)_wfi\d+_(f\d+)_cat\.parquet")
ncat = 0; expkeys = set(); byf = Counter(); nlines = 0
try:
    with open("data/index/keys.tsv") as fh:
        for line in fh:
            nlines += 1
            m = pat.search(line)
            if m:
                ncat += 1; expkeys.add(m.group(1)); byf[m.group(2)] += 1
except FileNotFoundError:
    print("keys.tsv missing", flush=True)
out["sources"]["keys_tsv_1061_L4"] = {"lines_scanned": nlines, "cat_keys": ncat,
                                      "distinct_exposures": len(expkeys),
                                      "cat_keys_by_filt": dict(byf)}

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:5000], flush=True)
print("AUDIT_DONE")
