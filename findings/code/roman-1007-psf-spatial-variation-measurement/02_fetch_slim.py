#!/usr/bin/env python3
"""Fetch + slim Tier B raw L4 cats for muse_1007psfspatial (frozen RULES.md;
subset = work/muse_1007psfspatial/exposure_subset_tierB.json from 01_audit.py).
Sequential (1 worker, gated by run_all). Each raw cat downloaded from the
public bucket via code/s3util.py, slimmed keeping psf_flux>0 rows with
AB mag <= 21.5, raw deleted immediately. Resumable. Run from project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import sys

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

sys.path.insert(0, "code")
from s3util import get  # noqa: E402

WORK = "work/muse_1007psfspatial"
SLIM = f"{WORK}/cat_slim_b"
RAW = f"{WORK}/raw_tmp"
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags"]

os.makedirs(SLIM, exist_ok=True)
os.makedirs(RAW, exist_ok=True)
with open(f"{WORK}/exposure_subset_tierB.json") as fh:
    subset = json.load(fh)  # list of dicts exp/filt/idx_in_filter

log = []
ndone = nskip = nfail = 0
for item in subset:
    exp, filt = item["exp"], item["filt"]
    flow = filt.lower()
    for det in range(1, 19):
        name = f"{exp}_wfi{det:02d}_{flow}_cat.parquet"
        slim_path = os.path.join(SLIM, name)
        if os.path.exists(slim_path) and os.path.getsize(slim_path) > 0:
            nskip += 1
            continue
        key = f"roman/public/1007/L4/{name}"
        raw_path = os.path.join(RAW, name)
        try:
            get(key, raw_path)
            t = pq.read_table(raw_path, columns=COLS)
            df = t.to_pandas()
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & np.isfinite(mag) & (mag <= 21.5)
            sub = df.loc[keep].copy()
            sub["mag"] = mag[keep]
            sub["filt"] = filt
            sub["det"] = det
            sub["exp"] = exp
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), slim_path)
            os.remove(raw_path)
            ndone += 1
        except Exception as e:
            nfail += 1
            log.append(f"FAIL {name}: {e}")
            print(f"FAIL {name}: {e}", flush=True)
            if os.path.exists(raw_path):
                os.remove(raw_path)
    print(f"{exp} {filt}: done={ndone} skip={nskip} fail={nfail}", flush=True)

with open(f"{WORK}/fetch_slim_log.txt", "w") as fh:
    fh.write(f"subset_exposures={len(subset)} done={ndone} skip={nskip} fail={nfail}\n")
    fh.write("\n".join(log) + "\n")
print(f"FETCH_SLIM_DONE done={ndone} skip={nskip} fail={nfail}")
if nfail:
    sys.exit(1)
