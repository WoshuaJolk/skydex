#!/usr/bin/env python3
"""Build matched detection table (frozen RULES.md 2026-12-14): Gaia DR4 boxes
propagated to 2026.75, matched to slim-catalogue detections passing the frozen
sample cuts. Stores sep<=0.5 matches (primary sep<=0.10 + isolation derived in
02). Reads other agents' caches read-only. Run on kurn, 1 worker."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

WORK = "work/muse_nonlindeep"
os.makedirs(WORK, exist_ok=True)
EPOCH = 2026.75
SLIMS = [("1049", "work/muse_binaries/cat_slim/1049"),
         ("1062", "work/muse_psfshape/cat_slim/1062"),
         ("1084", "work/muse_bfdeepfields/cat_slim1084")]
COLS = ["ra_psf", "dec_psf", "x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "is_extended", "nn_distance", "image_flags", "psf_flags",
        "prog", "exp", "filt", "det"]
lines = []
def log(s):
    print(s, flush=True); lines.append(s)

allframes = []
for prog, d in SLIMS:
    gaia = pd.read_csv(f"work/muse_gaia4xp/gaia_dr4_box_{prog}.csv",
                       usecols=["source_id", "ra", "dec", "pmra", "pmdec",
                                "phot_g_mean_mag", "bp_rp"])
    ok = (np.isfinite(gaia["ra"]) & np.isfinite(gaia["dec"]) &
          np.isfinite(gaia["pmra"]) & np.isfinite(gaia["pmdec"]) &
          np.isfinite(gaia["phot_g_mean_mag"]) & np.isfinite(gaia["bp_rp"]))
    gaia = gaia[ok].reset_index(drop=True)
    dt = EPOCH - 2017.5
    dec_rad = np.deg2rad(gaia["dec"].to_numpy(float))
    cosd = np.maximum(np.cos(dec_rad), 0.2)
    ra_p = gaia["ra"].to_numpy(float) + gaia["pmra"].to_numpy(float) * dt / 3.6e6 / cosd
    dec_p = gaia["dec"].to_numpy(float) + gaia["pmdec"].to_numpy(float) * dt / 3.6e6
    xy_g = np.column_stack([ra_p * np.cos(np.deg2rad(dec_p)), dec_p])
    tree = cKDTree(xy_g)
    # isolation: distance to nearest OTHER gaia source > 2.5 arcsec
    dd, _ = tree.query(xy_g, k=2)
    isolated = dd[:, 1] * 3600.0 > 2.5
    log(f"{prog} gaia_pool={len(gaia)} isolated={int(isolated.sum())} frac={isolated.mean():.3f}")
    gaia = gaia.assign(ra_p=ra_p, dec_p=dec_p, isolated=isolated)

    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    n0 = ncut = nmatch = 0
    frames = []
    for f in files:
        t = pq.read_table(f, columns=COLS).to_pandas()
        n0 += len(t)
        fl = t["psf_flux"].to_numpy(float)
        with np.errstate(divide="ignore", invalid="ignore"):
            mag = 31.4 - 2.5 * np.log10(np.where(fl > 0, fl, np.nan))
            sn = fl / t["psf_flux_err"].to_numpy(float)
        t["mag"] = mag; t["sn"] = sn
        keep = ((sn > 50) & (mag >= 17.0) & (mag <= 21.5) & np.isfinite(mag)
                & (~t["is_extended"].fillna(True).to_numpy(bool))
                & (t["psf_flags"].to_numpy(int) == 0)
                & ((t["image_flags"].to_numpy(int) & 2) == 0)
                & (t["nn_distance"].to_numpy(float) > 1.0)
                & (t["x_psf"].to_numpy(float) >= 20) & (t["x_psf"].to_numpy(float) <= 4060)
                & (t["y_psf"].to_numpy(float) >= 20) & (t["y_psf"].to_numpy(float) <= 4060)
                & np.isfinite(t["ra_psf"].to_numpy(float)) & np.isfinite(t["dec_psf"].to_numpy(float)))
        k = t[keep].copy()
        ncut += len(k)
        if len(k) == 0:
            continue
        xy = np.column_stack([k["ra_psf"].to_numpy(float) * np.cos(np.deg2rad(k["dec_psf"].to_numpy(float))),
                              k["dec_psf"].to_numpy(float)])
        dist, idx = tree.query(xy)
        sep = dist * 3600.0
        m = sep <= 0.5
        if m.sum() == 0:
            continue
        kk = k[m].copy()
        kk["sep"] = sep[m]
        gsel = gaia.iloc[idx[m]].reset_index(drop=True)
        kk["source_id"] = gsel["source_id"].to_numpy()
        kk["G"] = gsel["phot_g_mean_mag"].to_numpy(float)
        kk["bp_rp"] = gsel["bp_rp"].to_numpy(float)
        kk["isolated"] = gsel["isolated"].to_numpy(bool)
        frames.append(kk)
        nmatch += len(kk)
    fr = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    log(f"{prog} slim_files={len(files)} rows={n0} after_sample_cuts={ncut} matched_sep<=0.5={nmatch}")
    if len(fr):
        fr["prog"] = fr["prog"].astype(str)
        fr["filt"] = fr["filt"].astype(str).str.upper()
        allframes.append(fr)

det = pd.concat(allframes, ignore_index=True)
det = det[["prog", "filt", "det", "exp", "source_id", "G", "bp_rp", "isolated",
           "sep", "mag", "psf_flux", "sn", "nn_distance", "x_psf", "y_psf"]]
det.to_parquet(f"{WORK}/detections_matched.parquet")
log(f"TOTAL matched detections={len(det)} unique_sources={det['source_id'].nunique()}")
for (p, f), g in det.groupby(["prog", "filt"]):
    pr = g[(g["sep"] <= 0.10) & g["isolated"]]
    log(f"PRIMARY {p} {f} detections={len(pr)} sep<=0.05={int(((g['sep']<=0.05)&g['isolated']).sum())} loose(0.10,0.50]={int(((g['sep']>0.10)&(g['sep']<=0.50)).sum())}")
log("BUILD_DONE")
open(f"{WORK}/build_log.txt", "w").write("\n".join(lines) + "\n")
