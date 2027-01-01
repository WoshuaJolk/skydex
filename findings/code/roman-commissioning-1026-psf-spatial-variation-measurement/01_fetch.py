#!/usr/bin/env python3
"""Fetch+slim the 18 program-1026 F146 L4 catalogues of the ONE exposure
(frozen RULES.md). Sequential single worker. Lists the public bucket once
(verifies exactly one exposure id / 18 detector files before downloading),
downloads each detector file, keeps shape columns for rows
17.0<=mag<=21.5, deletes raw parquet. Resumable: existing slim files skipped.
Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json, re, sys, time
sys.path.insert(0, "code")
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import s3util

WORK = "work/muse_1026psfspatial"
SLIM = f"{WORK}/cat_slim"
os.makedirs(SLIM, exist_ok=True)
EXP = "r0102601001001001001_0001"
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags"]
PAT = re.compile(r"^roman/public/1026/L4/(r[0-9]+_[0-9]+)_wfi([0-9]+)_f146_cat\.parquet$")
META_KEYS = ["roman.meta.exposure.start_time", "roman.meta.exposure.end_time",
             "roman.meta.exposure.exposure_time", "roman.meta.visit.nexposures",
             "roman.meta.program.title", "roman.meta.pointing.target_ra",
             "roman.meta.pointing.target_dec", "roman.meta.instrument.optical_element"]


def main():
    log = []
    t0 = time.time()
    inv_path = f"{WORK}/inventory.json"
    if os.path.exists(inv_path):
        with open(inv_path) as fh:
            inv = json.load(fh)
        log.append("inventory reused from disk (listing not repeated)")
        entries = [(d, inv["keys"][str(d)]) for d in sorted(int(k) for k in inv["keys"])]
    else:
        _, keys = s3util.ls("roman/public/1026/L4/")
        filt_counts = {}
        perdet = {}
        exp_ids = set()
        for k, m, s in keys:
            mm = re.search(r"_([a-z][0-9]+)_cat\.parquet$", k)
            if mm:
                filt_counts[mm.group(1)] = filt_counts.get(mm.group(1), 0) + 1
            mm2 = PAT.match(k)
            if mm2:
                exp_ids.add(mm2.group(1))
                perdet[int(mm2.group(2))] = (k, s)
        log.append(f"listing done in {time.time()-t0:.0f}s; filt counts {filt_counts}; "
                   f"per-detector F146 exposure ids {sorted(exp_ids)}; detector files {len(perdet)}")
        if exp_ids != {EXP} or sorted(perdet) != list(range(1, 19)):
            log.append(f"FATAL: expected one exposure {EXP} with detectors 1..18, got {sorted(exp_ids)} {sorted(perdet)}")
            with open(f"{WORK}/fetch_log.txt", "w") as fh:
                fh.write("\n".join(log) + "\n")
            print("\n".join(log), flush=True)
            sys.exit(1)
        inv = dict(version=1, list_seconds=round(time.time() - t0, 1),
                   filt_cat_counts=filt_counts,
                   exposure_ids=sorted(exp_ids),
                   keys={str(d): perdet[d][0] for d in perdet},
                   key_sizes={str(d): perdet[d][1] for d in perdet},
                   exposure=EXP, filt="F146", n_det_files=len(perdet),
                   note="Program 1026 has exactly one exposure; all maps are single-epoch (101.2 s).")
        with open(inv_path, "w") as fh:
            json.dump(inv, fh, indent=1)
        entries = [(d, perdet[d][0]) for d in sorted(perdet)]

    raw_tmp = f"{WORK}/tmp_raw_cat.parquet"
    n_ok = n_skip = n_err = 0
    header = None
    row_counts = {}
    for det, key in entries:
        dest = f"{SLIM}/{EXP}_{det:02d}_f146.parquet"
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
                inv["header_wfi01"] = header
                with open(inv_path, "w") as fh:
                    json.dump(inv, fh, indent=1)
                log.append(f"header (first file, det {det}): {header}")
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
            log.append(f"ERR det{det}: {repr(e)[:160]}")
            for p in (raw_tmp, raw_tmp + ".part"):
                if os.path.exists(p):
                    os.remove(p)
            continue
    inv["slim_row_counts_raw_total"] = row_counts
    with open(inv_path, "w") as fh:
        json.dump(inv, fh, indent=1)
    log.append(f"FETCH_DONE ok={n_ok} skip={n_skip} err={n_err} elapsed={time.time()-t0:.0f}s")
    with open(f"{WORK}/fetch_log.txt", "w") as fh:
        fh.write("\n".join(log) + "\n")
    print("\n".join(log[-8:]), flush=True)
    if n_err or len(row_counts) != 18:
        sys.exit(1)


if __name__ == "__main__":
    main()
