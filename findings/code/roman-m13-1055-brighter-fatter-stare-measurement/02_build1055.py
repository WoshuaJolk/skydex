#!/usr/bin/env python3
"""Build our own 1055 slim (mag 14-22) for the RULES-frozen stride-72 stare
subset, downloading each L4 catalogue from the public bucket and deleting
it after extraction. Writes exposures_1055_subset.csv used verbatim later."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import urllib.request
import numpy as np
import pandas as pd
import pyarrow as pa, pyarrow.parquet as pq

WORK = "work/muse_m13bf"
OUT = f"{WORK}/cat_slim1055"
TMP = f"{WORK}/cat_tmp.parquet"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public/1055/L4"
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "roundness1", "psf_gof",
        "nn_distance", "is_extended", "aper01_flux", "aper02_flux",
        "aper04_flux", "aper08_flux", "image_flags",
        "warning_flags", "psf_flags", "segment_area"]


def download(key, dest):
    req = urllib.request.Request(key, headers={"User-Agent": "muse-m13bf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(OUT, exist_ok=True)
    idx = pd.read_csv("data/index/exposures_1055.csv", dtype=str)
    stare = idx[(idx["filt"] == "F146") & (idx["dither"] == "NONE") & (idx["quality"] == "OK")].copy()
    stare["date"] = np.where(stare["exp"].str.startswith("r0105501001001"), 0, 1)
    meta = {r["exp"]: r for _, r in stare.iterrows()}
    selected = []
    for d in (0, 1):
        exps = sorted(stare.loc[stare["date"] == d, "exp"].tolist())
        selected += [(e, d) for e in exps[::72]]
    selected.sort()
    rows = []
    for exp, date in selected:
        n_in_tot = n_slim_tot = 0
        for det in range(1, 19):
            dest = f"{OUT}/{exp}_wfi{det:02d}_f146.parquet"
            if os.path.exists(dest):
                continue
            fn = f"{exp}_wfi{det:02d}_f146_cat.parquet"
            try:
                download(f"{BASE}/{fn}", TMP)
            except Exception as e:
                print(f"DOWNLOAD_FAIL {fn}: {e}", flush=True)
                rows.append(dict(exp=exp, date=date, det=det, n_in=0, n_slim=0, error=str(e)[:120]))
                continue
            try:
                t = pq.read_table(TMP, columns=COLS)
                df = t.to_pandas()
            finally:
                os.remove(TMP)
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & np.isfinite(mag) & (mag >= 14.0) & (mag <= 22.0)
            sub = df.loc[keep].copy()
            sub["mag"] = mag[keep]
            sub["prog"] = "1055"; sub["exp"] = exp; sub["filt"] = "F146"
            sub["det"] = det; sub["date"] = int(date)
            sub["start"] = str(meta[exp]["start"]); sub["roll_ref"] = float(meta[exp]["roll_ref"])
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest + ".tmp")
            os.replace(dest + ".tmp", dest)
            n_in_tot += len(df); n_slim_tot += int(keep.sum())
            rows.append(dict(exp=exp, date=date, det=det, n_in=int(len(df)), n_slim=int(keep.sum()), error=""))
        print(exp, f"date{date}", "in", n_in_tot, "slim", n_slim_tot, flush=True)
    pd.DataFrame(rows).to_csv(f"{WORK}/exposures_1055_subset.csv", index=False)
    print("BUILD1055_DONE selected exposures:", len(selected), "det-rows:", len(rows))
    bad = [r for r in rows if r["error"]]
    print("download failures:", len(bad))


if __name__ == "__main__":
    main()
