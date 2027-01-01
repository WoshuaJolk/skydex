#!/usr/bin/env python3
"""Fetch + slim L4 cats for the frozen 96-exposure 1043 list (RULES.md).
F062/F158 exposures are slimmed from the on-disk read-only cats in
work/diff1007/cat1043; the other six filters are downloaded one file at a
time from the public bucket via code/s3util.py, slimmed, and the raw file
deleted immediately. Slim keeps psf_flux>0 rows with finite AB mag in
[17.0, 21.5] and the shape columns. Resumable: existing slim files skip.
Sequential, 1 worker (launched through gated_run.py). Run from root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
sys.path.insert(0, "code")
from s3util import get

WORK = "work/muse_1043psfspatial"
SLIM = f"{WORK}/cat_slim1043"
RAW = f"{WORK}/raw_tmp"
ONDISK = "work/diff1007/cat1043"
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags"]
os.makedirs(SLIM, exist_ok=True); os.makedirs(RAW, exist_ok=True)
with open(f"{WORK}/exposures_1043.json") as fh:
    exposures = json.load(fh)

log = []
ndone = nskip = nfail = nlocal = 0
for d in exposures:
    exp, filt, filt_file, epoch = d["exp"], d["filt"], d["filt_file"], d["epoch"]
    for det in range(1, 19):
        name = f"{exp}_wfi{det:02d}_{filt_file}_cat.parquet"
        slim_path = os.path.join(SLIM, name)
        if os.path.exists(slim_path) and os.path.getsize(slim_path) > 0:
            nskip += 1; continue
        local = os.path.join(ONDISK, name)
        raw_path = None
        try:
            if os.path.exists(local):
                src = local; nlocal += 1
            else:
                raw_path = os.path.join(RAW, name)
                get(f"roman/public/1043/L4/{name}", raw_path)
                src = raw_path
            t = pq.read_table(src, columns=COLS)
            df = t.to_pandas()
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & np.isfinite(mag) & (mag >= 17.0) & (mag <= 21.5)
            sub = df.loc[keep].copy()
            sub["mag"] = mag[keep]
            sub["prog"] = "1043"; sub["exp"] = exp; sub["filt"] = filt
            sub["det"] = det; sub["epoch"] = epoch
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), slim_path)
            ndone += 1
        except Exception as e:
            nfail += 1; log.append(f"FAIL {name}: {e}")
            print(f"FAIL {name}: {e}", flush=True)
        finally:
            if raw_path and os.path.exists(raw_path):
                os.remove(raw_path)
    print(f"{exp} {filt}: done={ndone} skip={nskip} local={nlocal} fail={nfail}", flush=True)

with open(f"{WORK}/fetch_slim_log.txt", "w") as fh:
    fh.write(f"exposures={len(exposures)} done={ndone} skip={nskip} from_ondisk={nlocal} fail={nfail}\n")
    fh.write("\n".join(log) + "\n")
print(f"FETCH_SLIM_DONE done={ndone} skip={nskip} from_ondisk={nlocal} fail={nfail}")
if nfail:
    sys.exit(1)
