#!/usr/bin/env python3
"""Audit on-disk Kepler 1087 inputs for muse_keplerpsfspatial. Counts/schema
and the frozen Tier B exposure list only (no shape statistics).
Run from the project root. Tier A input is read-only pm slim product."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob
import json
import re

import numpy as np
import pyarrow.parquet as pq

WORK = "work/muse_keplerpsfspatial"
TIER_A_DIR = "work/pm/kepler1087/roman"
NEED_A = ["x_psf", "y_psf", "fwhm", "psf_flux", "psf_flux_err", "nn_distance",
          "is_extended", "det", "image_flags"]

files = sorted(glob.glob(os.path.join(TIER_A_DIR, "*.parquet")))
rows = 0
exps, dets = set(), set()
missing = []
for f in files:
    names = pq.read_schema(f).names
    for c in NEED_A:
        if c not in names and c not in missing:
            missing.append(c)
    t = pq.read_table(f, columns=[c for c in NEED_A if c in names])
    rows += t.num_rows
    base = os.path.basename(f)
    exps.add("_".join(base.split("_")[:2]))
    if "det" in names:
        dets.update(str(v) for v in t.column("det").to_numpy(zero_copy_only=False).tolist() if v is not None)

# Tier B frozen stride list from the release-wide key index:
# direct per-exposure cats only (5-token <expid>_wfiNN_f146_cat.parquet under 1087/L4).
expids = set()
with open("data/index/keys.tsv") as fh:
    for line in fh:
        key = line.split("\t")[0].strip()
        if not key.startswith("roman/public/1087/L4/"):
            continue
        name = key.rsplit("/", 1)[-1]
        m = re.fullmatch(r"([A-Za-z0-9]+_[0-9]+)_wfi\d\d_f146_cat\.parquet", name)
        if m:
            expids.add(m.group(1))
expids = sorted(expids)
subset = expids[::40]

out = {
    "tierA": dict(dir=TIER_A_DIR, nfiles=len(files), rows=rows, nexp=len(exps),
                  exps_sorted_firstlast=[sorted(exps)[0], sorted(exps)[-1]] if exps else [],
                  ndets=len(dets), dets=sorted(dets), missing=missing,
                  note="pm slim product: no ellipticity/orientation/semimajor columns (schema-audited)"),
    "tierB_keys": dict(n_direct_exposures=len(expids), stride=40, n_subset=len(subset),
                      subset=subset),
}
os.makedirs(WORK, exist_ok=True)
with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
with open(f"{WORK}/exposure_subset_tierB.json", "w") as fh:
    json.dump(subset, fh, indent=1)
print("tierA files", len(files), "rows", rows, "nexp", len(exps), "dets", sorted(dets), "missing", missing)
print("tierB direct exposures", len(expids), "subset", len(subset), subset[:3], "...", subset[-3:])
print("AUDIT_DONE")
