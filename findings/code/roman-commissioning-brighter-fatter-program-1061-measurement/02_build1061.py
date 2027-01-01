#!/usr/bin/env python3
"""Build our own 1061 slim (mag 17.0-21.5) from public L4 cats for the
RULES-frozen stride subset (F062 stride 3, other imaging filters stride 2,
from exposures_1061.csv quality-OK imaging exposures sorted by exp id).
Downloads sequentially, slims, deletes each raw file. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, urllib.request
import numpy as np
import pandas as pd
import pyarrow as pa, pyarrow.parquet as pq

WORK = "work/muse_1061bf"
OUT = f"{WORK}/cat_slim1061"
RAW = f"{WORK}/rawtmp"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public/1061/L4"
STRIDES = {"F062": 3, "F106": 2, "F146": 2, "F158": 2, "F213": 2}
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness",
        "nn_distance", "is_extended", "aper01_flux", "image_flags",
        "warning_flags", "psf_flags"]


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "muse-1061bf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(RAW, exist_ok=True)
    rows_meta = []
    with open("data/index/exposures_1061.csv") as fh:
        for r in csv.DictReader(fh):
            rows_meta.append(r)
    selected = []  # (exp, filt)
    for filt, stride in STRIDES.items():
        exps = sorted(r["exp"] for r in rows_meta
                      if r.get("filt") == filt and r.get("quality") == "OK")
        sel = exps[::stride]
        print(f"{filt}: universe {len(exps)} stride {stride} selected {len(sel)}", flush=True)
        selected += [(e, filt) for e in sel]
    selected.sort()
    print(f"total selected exposures: {len(selected)}", flush=True)
    rows = []
    for exp, filt in selected:
        fl = filt.lower()
        n_in_tot = 0; n_slim_tot = 0; fails = []
        for det in range(1, 19):
            dest_slim = f"{OUT}/{exp}_wfi{det:02d}_{fl}.parquet"
            if os.path.exists(dest_slim):
                continue
            url = f"{BASE}/{exp}_wfi{det:02d}_{fl}_cat.parquet"
            raw = f"{RAW}/{exp}_wfi{det:02d}_{fl}_cat.parquet"
            try:
                download(url, raw)
                t = pq.read_table(raw, columns=COLS)
            except Exception as e:
                fails.append(f"{det}:{e}")
                print(f" FAIL {exp} det{det}: {e}", flush=True)
                continue
            df = t.to_pandas()
            n_in_tot += len(df)
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            sub = df.loc[keep].copy()
            sub["mag"] = mag[keep]
            sub["prog"] = "1061"; sub["exp"] = exp; sub["filt"] = filt
            sub["det"] = det
            n_slim_tot += int(keep.sum())
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest_slim + ".tmp")
            os.replace(dest_slim + ".tmp", dest_slim)
            os.remove(raw)
        rows.append(dict(exp=exp, filt=filt, n_in=n_in_tot, n_slim=n_slim_tot,
                         n_fail=len(fails), fails=";".join(fails)))
        print(exp, filt, n_in_tot, n_slim_tot, "fails", len(fails), flush=True)
    pd.DataFrame(rows).to_csv(f"{WORK}/exposures_1061_subset.csv", index=False)
    print("BUILD1061_DONE selected exposures:", len(rows))


if __name__ == "__main__":
    main()
