#!/usr/bin/env python3
"""Counts-only audit (no shape-vs-flux statistic): slim inventory for 1054,
schema, mag-bin and nn_distance-bin COUNTS, exposure/subfield inventory from
data/index/exposures_1054.csv, Skydex-index dedup counts. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, json, csv
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_bulgebf"
os.makedirs(WORK, exist_ok=True)
SLIM = "work/muse_binaries/cat_slim/1054"
FIELD_RA = np.array([266.61, 267.55, 267.79, 268.03, 268.27, 268.50])
FIELD_DEC = np.array([-29.20, -30.13, -29.77, -29.42, -29.07, -28.72])

out = {"slim_dir": SLIM}
files = sorted(glob.glob(os.path.join(SLIM, "*.parquet")))
out["nfiles"] = len(files)
out["schema_first_file"] = None
exp_rows = []
magbin = {}
nnbin = {}
total = 0
for f in files:
    t = pq.read_table(f, columns=["mag", "prog", "filt", "exp", "det", "nn_distance", "psf_flux"])
    if out["schema_first_file"] is None:
        out["schema_first_file"] = str(pq.read_table(f).schema)
    df = t.to_pandas()
    total += len(df)
    exp = str(df["exp"].iloc[0]) if len(df) else os.path.basename(f).split("_wfi")[0]
    det = int(df["det"].iloc[0]) if len(df) else int(os.path.basename(f).split("_wfi")[1][:2])
    exp_rows.append(dict(exp=exp, det=det, filt=str(df["filt"].iloc[0]).upper() if len(df) else "?", n=int(len(df))))
    if len(df):
        bins = np.clip(((df["mag"].to_numpy(float) - 16.0) // 0.5).astype(int), 0, 14)
        for b in range(15):
            c = int((bins == b).sum())
            if c:
                k = f"{16+0.5*b:.1f}-{16.5+0.5*b:.1f}"
                magbin[k] = magbin.get(k, 0) + c
        nn = df["nn_distance"].to_numpy(float)
        for lo, hi, lab in [(0, 0.5, "nn<0.5"), (0.5, 1.0, "0.5-1"), (1.0, 1.5, "1-1.5"),
                            (1.5, 2.0, "1.5-2"), (2.0, 3.0, "2-3"), (3.0, 5.0, "3-5"), (5.0, np.inf, ">5")]:
            nnbin[lab] = nnbin.get(lab, 0) + int(((nn >= lo) & (nn < hi)).sum())
out["total_rows"] = total
out["magbin_counts"] = magbin
out["nnbin_counts"] = nnbin
out["exposures_in_slim"] = sorted({r["exp"] for r in exp_rows})
out["detexp_rows"] = exp_rows

# exposure index: counts by filt, subfield assignment (nearest of 6 field centres)
rows = list(csv.DictReader(open("data/index/exposures_1054.csv")))
meta = {r["exp"]: r for r in rows}
def subfield_of(exp):
    r = meta.get(exp)
    if r is None:
        return None
    dd = np.hypot((float(r["ra_ref"]) - FIELD_RA) * np.cos(np.radians(-29.4)),
                  float(r["dec_ref"]) - FIELD_DEC)
    j = int(dd.argmin())
    return dict(subfield=j, dist_deg=float(dd[j]), filt=r["filt"], start=r["start"], quality=r["quality"])
out["slim_exposure_meta"] = {e: subfield_of(e) for e in out["exposures_in_slim"]}
out["exposures_1054_by_filt"] = {}
for r in rows:
    out["exposures_1054_by_filt"][r["filt"]] = out["exposures_1054_by_filt"].get(r["filt"], 0) + 1

# dedup counts in skydex index (1054 + brighter/fatter)
ded = {}
idx = "work/skydex_index/findings.csv"
if os.path.exists(idx):
    txt = open(idx, errors="replace").read()
    low = txt.lower()
    ded["index_lines"] = txt.count("\n")
    ded["brighter_fatter_hits"] = low.count("brighter-fatter") + low.count("brighter fatter")
    ded["flux_dependent_psf_hits"] = low.count("flux-dependent") + low.count("flux dependent")
    ded["1054_hits"] = low.count("1054")
else:
    ded["index"] = "absent"
out["dedup_index"] = ded

with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("files", len(files), "total_rows", total)
print("exposures:", out["exposures_in_slim"])
for e in out["exposures_in_slim"]:
    print(" ", e, out["slim_exposure_meta"][e])
print("magbin", magbin)
print("nnbin", nnbin)
print("by_filt_1054", out["exposures_1054_by_filt"])
print("dedup", ded)
print("AUDIT_DONE")
