#!/usr/bin/env python3
"""Audit for muse_1043psfspatial: counts/schema/inventory only, no shape stats.
Run from project root. Writes work/muse_1043psfspatial/audit.json and
exposures_1043.json (the frozen 96-exposure list used by fetch/measure).

Scope rule (mechanical, from the pre-existing diff1007 sel set): for each of
the three sel dates (2026-09-20, 2026-10-23, 2026-11-15) take the 8 consecutive
filter visits beginning with the sel F062 visit for that date (visit-id segment
s..s+7), 4 repeats (_0001.._0004) each: 32 exposures per epoch, 96 total,
8 filters. The sel F062/F158 visits are exactly the on-disk cat1043 subset."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, glob, json, re
from collections import Counter
import pyarrow.parquet as pq

WORK = "work/muse_1043psfspatial"
EPOCH_DATES = {"2026-09-20": 0, "2026-10-23": 1, "2026-11-15": 2}
out = {}

files = sorted(glob.glob("work/diff1007/cat1043/*.parquet"))
pat = re.compile(r"^(r\S+?)_wfi(\d\d)_(f\d+)_cat\.parquet$")
exps, filts, dets = set(), set(), set()
for f in files:
    m = pat.match(os.path.basename(f))
    if m:
        exps.add(m.group(1)); dets.add(int(m.group(2))); filts.add(m.group(3))
schema = pq.read_schema(files[0]).names if files else []
out["ondisk_cat1043"] = dict(dir="work/diff1007/cat1043", nfiles=len(files),
    nexp=len(exps), exps=sorted(exps), filts=sorted(filts), ndets=len(dets),
    schema_first_file=schema)
print("ondisk", len(files), "files", len(exps), "exp", sorted(filts))
print("schema:", schema)

sel_seg = {}
with open("work/diff1007/exposures_sel.csv") as fh:
    for r in csv.DictReader(fh):
        if r["filt"] == "f062" and r["date"] in EPOCH_DATES:
            sel_seg[r["date"]] = int(r["visit"][-6:-3])
out["sel_f062_segment_by_date"] = sel_seg

rows_by_exp = {}
with open("work/transients/followup/CT1_third_roman_visits.csv") as fh:
    for r in csv.DictReader(fh):
        if r["prog"] != "1043":
            continue
        start = r["start"][:10]
        if start not in EPOCH_DATES:
            continue
        seg = int(r["visit"][-6:-3])
        if not (sel_seg[start] <= seg <= sel_seg[start] + 7):
            continue
        if abs(float(r["target_ra"]) - 294.317) > 0.05 or abs(float(r["target_dec"]) - 46.384) > 0.05:
            continue
        for rep in (1, 2, 3, 4):
            exp = r["visit"] + "_%04d" % rep
            rows_by_exp[exp] = dict(exp=exp, visit=r["visit"], filt=r["filt"].upper(),
                                    filt_file=r["filt"], epoch=EPOCH_DATES[start],
                                    date=start, roll=float(r["roll_ref"]), rep=rep)
rows = sorted(rows_by_exp.values(), key=lambda d: (d["epoch"], d["filt"], d["exp"]))
cnt = Counter((d["date"], d["filt"]) for d in rows)
out["exposure_list_counts"] = {f"{k[0]}_{k[1]}": v for k, v in sorted(cnt.items())}
out["n_exposures"] = len(rows)
out["n_visits"] = len(set(d["visit"] for d in rows))
print("exposures", len(rows), "visits", out["n_visits"])
for k in sorted(cnt):
    print(k, cnt[k])

want = set()
for d in rows:
    for det in range(1, 19):
        want.add("roman/public/1043/L4/%s_wfi%02d_%s_cat.parquet" % (d["exp"], det, d["filt_file"]))
found = set()
with open("data/index/keys.tsv") as fh:
    for line in fh:
        key = line.split("\t", 1)[0]
        if key in want:
            found.add(key)
out["bucket_keys_expected"] = len(want)
out["bucket_keys_found_in_index"] = len(found)
out["bucket_keys_missing_n"] = len(want - found)
out["bucket_keys_missing_sample"] = sorted(want - found)[:20]
print("keys found", len(found), "/", len(want))

hits = []
with open("work/skydex_index/findings.csv") as fh:
    for line in fh:
        if "psf" in line.lower() and "spatial" in line.lower():
            hits.append(line.split(",")[0])
out["skydex_index_psf_spatial_ids"] = hits
out["sibling_psfspatial_code_dirs"] = sorted(os.path.basename(s) for s in glob.glob("code/muse_*psfspatial"))
print("skydex psf-spatial ids:", hits)
print("siblings:", out["sibling_psfspatial_code_dirs"])

os.makedirs(WORK, exist_ok=True)
with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
with open(f"{WORK}/exposures_1043.json", "w") as fh:
    json.dump(rows, fh, indent=1)
print("AUDIT_DONE")
