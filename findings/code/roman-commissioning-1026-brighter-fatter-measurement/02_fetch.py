#!/usr/bin/env python3
"""Fetch+slim the 18 program-1026 F146 L4 catalogues of the ONE exposure
(frozen RULES.md). Verifies from audit.json that there is exactly one
F146 exposure id with detectors 1..18; downloads each detector file
sequentially, keeps shape columns for rows 17.0<=mag<=21.5, deletes raw.
Run from project root on kurn, gated."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, sys, time
sys.path.insert(0, "code")
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import s3util

WORK = "work/muse_1026bf"
SLIM = f"{WORK}/cat_slim"
os.makedirs(SLIM, exist_ok=True)
EXP = "r0102601001001001001_0001"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags"]
META_KEYS = ["roman.meta.exposure.start_time", "roman.meta.exposure.end_time",
             "roman.meta.exposure.exposure_time", "roman.meta.visit.nexposures",
             "roman.meta.program.title", "roman.meta.pointing.target_ra",
             "roman.meta.pointing.target_dec", "roman.meta.instrument.optical_element"]


def main():
    log = []
    t0 = time.time()
    aud = json.load(open(f"{WORK}/audit.json"))
    f146 = aud["bucket_1026_L4"]["f146_keys"]
    if sorted(f146) != [EXP]:
        log.append(f"FATAL: expected exactly one F146 exposure {EXP}, audit has {sorted(f146)}")
        print("\n".join(log), flush=True)
        sys.exit(1)
    keys = {int(d): k for d, k in f146[EXP].items()}
    if sorted(keys) != list(range(1, 19)):
        log.append(f"FATAL: detectors {sorted(keys)} != 1..18")
        print("\n".join(log), flush=True)
        sys.exit(1)
    log.append(f"verified one exposure {EXP}, 18 detectors")
    raw_tmp = f"{WORK}/tmp_raw_cat.parquet"
    n_ok = n_skip = n_err = 0
    header = None
    row_counts = {}
    for det in range(1, 19):
        key = keys[det]
        dest = f"{SLIM}/{EXP}_wfi{det:02d}_f146.parquet"
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            n_skip += 1
            row_counts[str(det)] = pq.ParquetFile(dest).metadata.num_rows
            continue
        try:
            s3util.get(key, raw_tmp)
            t = pq.read_table(raw_tmp, columns=COLS)
            if header is None:
                md = t.schema.metadata or {}
                header = {k: md.get(k.encode(), b"").decode() for k in META_KEYS}
                log.append(f"header (det {det}): {header}")
            df = t.to_pandas()
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            sub = df.loc[keep].copy()
            sub["mag"] = mag[keep]
            sub["prog"] = "1026"
            sub["exp"] = EXP
            sub["filt"] = "F146"
            sub["det"] = det
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest + ".tmp")
            os.replace(dest + ".tmp", dest)
            os.remove(raw_tmp)
            n_ok += 1
            row_counts[str(det)] = int(t.num_rows)
            log.append(f"det {det:02d}: raw rows {t.num_rows} slim rows {len(sub)}")
        except Exception as e:
            n_err += 1
            log.append(f"ERR det{det}: {repr(e)[:200]}")
            for p in (raw_tmp, raw_tmp + ".part"):
                if os.path.exists(p):
                    os.remove(p)
            continue
    inv = dict(exposure=EXP, filt="F146", detectors=list(range(1, 19)),
               header_first_file=header, slim_row_counts_raw_total=row_counts,
               audit_file="audit.json")
    with open(f"{WORK}/inventory.json", "w") as fh:
        json.dump(inv, fh, indent=1)
    log.append(f"FETCH_DONE ok={n_ok} skip={n_skip} err={n_err} elapsed={time.time()-t0:.0f}s")
    with open(f"{WORK}/fetch_log.txt", "w") as fh:
        fh.write("\n".join(log) + "\n")
    print("\n".join(log), flush=True)
    if n_err or len(row_counts) != 18:
        sys.exit(1)


if __name__ == "__main__":
    main()
