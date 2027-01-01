#!/usr/bin/env python3
"""Build our own 1043 slim (mag 17.0-21.5) from public L4 cats for the
RULES-frozen stride-3 exposure subset: within each (epoch,filt) of the
sibling deepvar exposure list, sorted exp ids at indices 0,3,6,...
Epochs: E1 2026-09-20..10-08, E2 10-14..11-06, E3 11-11..12-06.
Downloads sequentially, slims, deletes each raw file. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import urllib.request
import numpy as np
import pandas as pd
import pyarrow as pa, pyarrow.parquet as pq

WORK = "work/muse_1043bf"
OUT = f"{WORK}/cat_slim1043"
RAW = f"{WORK}/rawtmp"
UNIV = "work/muse_1043deepvar/exposures.csv"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public/1043/L4"
STRIDE = 3
EPOCHS = {"E1": ("2026-09-20", "2026-10-08"), "E2": ("2026-10-14", "2026-11-06"),
          "E3": ("2026-11-11", "2026-12-06")}
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness",
        "nn_distance", "is_extended", "aper01_flux", "image_flags",
        "warning_flags", "psf_flags"]


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "muse-1043bf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def epoch_of(date):
    for ep, (d0, d1) in EPOCHS.items():
        if d0 <= str(date) <= d1:
            return ep
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(RAW, exist_ok=True)
    univ = pd.read_csv(UNIV, dtype={"exp": str, "filt": str, "date": str})
    univ["epoch"] = univ["date"].map(epoch_of)
    univ["filt"] = univ["filt"].str.upper()
    assert univ["epoch"].notna().all(), "universe row outside epoch blocks"
    selected = []
    for (ep, filt), g in univ.groupby(["epoch", "filt"], sort=True):
        exps = sorted(g["exp"].unique().tolist())[::STRIDE]
        for i, e in enumerate(exps):
            r = g[g["exp"] == e].iloc[0]
            selected.append(dict(epoch=ep, filt=filt, exp=e, date=str(r["date"]),
                                 stride_index=3 * i))
    sel = pd.DataFrame(selected).sort_values(["epoch", "filt", "exp"]).reset_index(drop=True)
    sel.to_csv(f"{WORK}/exposures_1043_subset.csv", index=False)
    print(f"frozen subset: {len(sel)} exposures", flush=True)
    print(sel.groupby(["epoch", "filt"]).size().to_string(), flush=True)
    rows = []
    for r in sel.itertuples():
        exp, filt, fl = str(r.exp), str(r.filt), str(r.filt).lower()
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
            sub["prog"] = "1043"; sub["exp"] = exp; sub["filt"] = filt
            sub["epoch"] = str(r.epoch)
            sub["det"] = det
            n_slim_tot += int(keep.sum())
            pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest_slim + ".tmp")
            os.replace(dest_slim + ".tmp", dest_slim)
            os.remove(raw)
        rows.append(dict(epoch=str(r.epoch), filt=filt, exp=exp, n_in=n_in_tot,
                         n_slim=n_slim_tot, n_fail=len(fails), fails=";".join(fails)))
        print(r.epoch, filt, exp, n_in_tot, n_slim_tot, "fails", len(fails), flush=True)
    pd.DataFrame(rows).to_csv(f"{WORK}/build_log.csv", index=False)
    print("BUILD1043_DONE selected exposures:", len(rows))


if __name__ == "__main__":
    main()
