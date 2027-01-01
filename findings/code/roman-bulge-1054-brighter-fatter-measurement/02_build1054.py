#!/usr/bin/env python3
"""Build our own 1054 slim (mag 17.0-21.5) for the RULES-frozen exposure
subset, reading only needed L4 _cat.parquet columns by HTTP range requests
from the public bucket. One parquet per (exp,det) in our folder."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, sys
import numpy as np
import pandas as pd
import pyarrow as pa, pyarrow.parquet as pq
sys.path.insert(0, "code/muse_bulgebf")
from l4io import read_remote_parquet_columns  # copied range reader (see file header)

WORK = "work/muse_bulgebf"
OUT = f"{WORK}/cat_slim1054"
os.makedirs(OUT, exist_ok=True)
FIELD_RA = np.array([266.61, 267.55, 267.79, 268.03, 268.27, 268.50])
FIELD_DEC = np.array([-29.20, -30.13, -29.77, -29.42, -29.07, -28.72])
COLS_REQ = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
            "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
            "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
            "aper01_flux", "image_flags", "warning_flags", "psf_flags",
            "segment_area"]  # det comes from the filename (no det column in L4 cats)
OTHER_FILTS = ["F062", "F087", "F106", "F129", "F158", "F184", "F213"]


def field_assign(df):
    dd = np.hypot((df["ra_ref"].to_numpy(float)[:, None] - FIELD_RA[None]) * np.cos(np.radians(-29.4)),
                  df["dec_ref"].to_numpy(float)[:, None] - FIELD_DEC[None])
    df = df.copy()
    df["subfield"] = dd.argmin(1).astype(int)
    df["field_dist"] = dd.min(1)
    return df


def select_exposures():
    ex = pd.read_csv("data/index/exposures_1054.csv", dtype={"exp": str})
    ex = ex[(ex["quality"] == "OK") & (ex["start"] >= "2026-09-29")].copy()
    ex = field_assign(ex)
    sel = []
    # F146 primary: per subfield core-aligned, sorted by start, indices 0,6,12,18
    f146 = ex[(ex["filt"] == "F146") & (ex["field_dist"] < 0.05)].sort_values(["start", "exp"])
    for sf in range(6):
        g = f146[f146["subfield"] == sf].reset_index(drop=True)
        idx = [i for i in (0, 6, 12, 18) if i < len(g)]
        for i in idx:
            r = g.iloc[i]
            sel.append(dict(exp=str(r["exp"]), filt="F146", subfield=int(sf), kind="F146_core_stride6",
                            index_in_sf=int(i), n_sf=int(len(g)), field_dist=float(r["field_dist"]), start=str(r["start"])))
        print(f"F146 sf{sf}: core candidates {len(g)} selected indices {idx}", flush=True)
    # other filters: single exposure nearest sf2 centre, on/after 2026-09-29
    for filt in OTHER_FILTS:
        g = ex[ex["filt"] == filt].copy()
        if not len(g):
            print(filt, "NO candidates", flush=True); continue
        r = g.sort_values("field_dist").iloc[0] if False else None
        # nearest to sf2 centre specifically (not nearest of any centre)
        dd = np.hypot((g["ra_ref"].to_numpy(float) - FIELD_RA[2]) * np.cos(np.radians(-29.4)),
                      g["dec_ref"].to_numpy(float) - FIELD_DEC[2])
        j = int(dd.argmin()); r = g.iloc[j]
        sel.append(dict(exp=str(r["exp"]), filt=filt, subfield=2, kind="otherfilter_sf2nearest",
                        index_in_sf=0, n_sf=int(len(g)), field_dist=float(dd[j]), start=str(r["start"])))
        print(filt, "sf2nearest", r["exp"], f"dist={dd[j]:.3f}", flush=True)
    return pd.DataFrame(sel).sort_values(["start", "exp"]).reset_index(drop=True)


def load_keys():
    sizes = {}
    with open("data/index/keys.tsv") as fh:
        rdr = csv.reader(fh, delimiter="\t")
        for row in rdr:
            if len(row) < 3:
                continue
            k = row[0]
            if k.startswith("roman/public/1054/L4/") and k.endswith("_cat.parquet"):
                sizes[k] = int(row[2])
    return sizes


def main():
    sel = select_exposures()
    sel.to_csv(f"{WORK}/exposures_1054_subset.csv", index=False)
    print(sel.to_string(index=False), flush=True)
    sizes = load_keys()
    print("L4 cat keys in index:", len(sizes), flush=True)
    rows = []
    schema_note = None
    for _, e in sel.iterrows():
        exp, filt, sf = str(e["exp"]), str(e["filt"]), int(e["subfield"])
        fl = filt.lower()
        n_slim_exp = 0
        for det in range(1, 19):
            key = f"roman/public/1054/L4/{exp}_wfi{det:02d}_{fl}_cat.parquet"
            if key not in sizes:
                rows.append(dict(exp=exp, filt=filt, subfield=sf, det=det, status="MISSING_KEY", n_slim=0))
                continue
            cols_req = list(COLS_REQ)
            cols = None
            for _attempt in range(6):
                try:
                    cols, meta, nbytes = read_remote_parquet_columns(key, sizes[key], cols_req)
                    break
                except Exception as ex:
                    # Schema may lack a requested column (det/orientation precedent):
                    # drop the named missing field and retry; it becomes NaN below.
                    msg = str(ex)
                    dropped = None
                    for c in cols_req:
                        if f'"{c}"' in msg or f"'{c}'" in msg:
                            dropped = c; break
                    if dropped is None:
                        rows.append(dict(exp=exp, filt=filt, subfield=sf, det=det, status=f"READ_FAIL:{type(ex).__name__}", n_slim=0))
                        print("READ_FAIL", key, ex, flush=True)
                        cols = None
                        break
                    print(f"schema: dropping missing column {dropped} ({key})", flush=True)
                    cols_req.remove(dropped)
            if cols is None:
                continue
            if schema_note is None:
                schema_note = sorted(cols.keys())
                print("L4 columns read:", schema_note, flush=True)
            df = pd.DataFrame(cols)
            for c in COLS_REQ:
                if c not in df.columns:
                    df[c] = np.nan
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            sub = df.loc[keep, COLS_REQ].copy()
            sub["mag"] = mag[keep]
            sub["prog"] = "1054"; sub["exp"] = exp; sub["filt"] = filt; sub["subfield"] = sf
            sub["det"] = det
            dest = f"{OUT}/{exp}_wfi{det:02d}_{fl}.parquet"
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest + ".tmp")
            os.replace(dest + ".tmp", dest)
            n_slim_exp += int(keep.sum())
            rows.append(dict(exp=exp, filt=filt, subfield=sf, det=det, status="ok", n_slim=int(keep.sum()), nbytes_fetched=int(nbytes)))
        rows.append(dict(exp=exp, filt=filt, subfield=sf, det=0, status="EXP_TOTAL", n_slim=n_slim_exp))
        print(exp, filt, f"sf{sf}", "slim rows", n_slim_exp, flush=True)
    pd.DataFrame(rows).to_csv(f"{WORK}/build1054_log.csv", index=False)
    print("BUILD1054_DONE exposures:", len(sel), "columns_first_file:", schema_note, flush=True)


if __name__ == "__main__":
    main()
