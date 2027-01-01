#!/usr/bin/env python3
"""Audit on-disk slim L4 catalogues for muse_deeppsfspatial. Counts/schema only.
Run from the project root. Inputs are read-only slim products of other searches."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob
import json

import numpy as np
import pyarrow.parquet as pq

SOURCES = [
    ("1049", "work/muse_binaries/cat_slim/1049"),
    ("1062", "work/muse_psfshape/cat_slim/1062"),
    ("1018", "work/muse_psfshape/cat_slim/1018"),
]
NEED = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "sharpness", "nn_distance", "is_extended", "mag",
        "prog", "exp", "filt", "det"]

out = {}
for prog, d in SOURCES:
    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    rows = 0
    magmin, magmax = np.inf, -np.inf
    exps, filts, dets = set(), set(), set()
    schema_ok, missing = True, []
    for f in files:
        names = pq.read_schema(f).names
        for c in NEED:
            if c not in names and c not in missing:
                missing.append(c); schema_ok = False
        t = pq.read_table(f, columns=[c for c in NEED if c in names])
        rows += t.num_rows
        if "mag" in names:
            m = t.column("mag").to_numpy(zero_copy_only=False)
            m = m[np.isfinite(m)]
            if m.size:
                magmin = min(magmin, float(m.min())); magmax = max(magmax, float(m.max()))
        for col, s in (("exp", exps), ("filt", filts), ("det", dets)):
            if col in names:
                s.update(str(v) for v in t.column(col).to_numpy(zero_copy_only=False).tolist() if v is not None)
    out[prog] = dict(dir=d, nfiles=len(files), rows=rows, magmin=magmin, magmax=magmax,
                     nexp=len(exps), exps=sorted(exps), filts=sorted(filts), ndets=len(dets),
                     dets=sorted(dets, key=lambda v: int(v) if v.lstrip("-").isdigit() else v),
                     schema_ok=schema_ok, missing=missing)
    print(prog, {k: v for k, v in out[prog].items() if k not in ("exps", "dets")}, flush=True)

os.makedirs("work/muse_deeppsfspatial", exist_ok=True)
with open("work/muse_deeppsfspatial/audit.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("AUDIT_DONE")
