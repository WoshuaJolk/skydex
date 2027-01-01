#!/usr/bin/env python3
"""Build our own 1084 slim (mag 17.0-21.5) from the read-only transients
cache, for the RULES-frozen exposure subset (id-based strides only)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, glob, re
import numpy as np
import pandas as pd
import pyarrow as pa, pyarrow.parquet as pq

WORK = "work/muse_bfdeepfields"
OUT = f"{WORK}/cat_slim1084"
STRIDES = {"F158": 12, "F184": 9, "F129": 6, "F106": 4, "F087": 4}
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "semimajor",
        "semiminor", "fwhm", "sharpness", "roundness1", "psf_gof",
        "nn_distance", "is_extended", "aper01_flux", "aper02_flux",
        "aper04_flux", "aper08_flux", "image_flags",
        "warning_flags", "psf_flags", "segment_area", "det"]
pat = re.compile(r"^(r\d+_\d+)_([a-z0-9]+)\.parquet$")

def main():
    os.makedirs(OUT, exist_ok=True)
    meta = {r["exp"]: r for r in csv.DictReader(open("data/index/exposures_1084.csv"))}
    cache = {}
    for f in sorted(glob.glob("work/transients/cat/1084/*.parquet")):
        m = pat.match(os.path.basename(f))
        if m:
            cache[(m.group(1), m.group(2).upper())] = f
    selected = []
    for filt, k in STRIDES.items():
        exps = sorted(e for (e, fl), f in cache.items() if fl == filt and e in meta and meta[e].get("quality", "OK") == "OK")
        sel = exps[::k]
        selected += [(e, filt) for e in sel]
        print(filt, "cached+OK:", len(exps), "selected:", len(sel), flush=True)
    rows = []
    for exp, filt in sorted(selected):
        f = cache[(exp, filt)]
        t = pq.read_table(f, columns=COLS)
        df = t.to_pandas()
        flux = df["psf_flux"].to_numpy(dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
        sub = df.loc[keep].copy()
        sub["mag"] = mag[keep]
        # transients-cache 1084 L4 has no orientation columns (audit schema): NaN, e1p/e2p n/a for 1084
        sub["orientation_sky"] = np.nan
        sub["orientation_pix"] = np.nan
        sub["prog"] = "1084"; sub["exp"] = exp; sub["filt"] = filt
        sub["det"] = sub["det"].astype(int)
        sub["start"] = meta[exp]["start"]; sub["roll_ref"] = float(meta[exp]["roll_ref"])
        for det, g in sub.groupby("det"):
            dest = f"{OUT}/{exp}_wfi{int(det):02d}_{filt.lower()}.parquet"
            pq.write_table(pa.Table.from_pandas(g, preserve_index=False), dest + ".tmp")
            os.replace(dest + ".tmp", dest)
        rows.append(dict(exp=exp, filt=filt, n_in=len(df), n_slim=int(keep.sum())))
        print(exp, filt, len(df), int(keep.sum()), flush=True)
    pd.DataFrame(rows).to_csv(f"{WORK}/exposures_1084_subset.csv", index=False)
    print("BUILD1084_DONE selected exposures:", len(rows))

if __name__ == "__main__":
    main()
