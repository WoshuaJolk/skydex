#!/usr/bin/env python3
"""Counts/schema audit only (no residual/curvature statistic): slim schemas,
Gaia box G-bin counts, exposure MJD ranges, match counts at frozen-ish sep
thresholds, image_flags bit2 saturation fraction by mag bin. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, csv
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

WORK = "work/muse_nonlindeep"
os.makedirs(WORK, exist_ok=True)
lines = []

def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True); lines.append(s)

SLIMS = [("1049", "work/muse_binaries/cat_slim/1049"),
         ("1062", "work/muse_psfshape/cat_slim/1062"),
         ("1084", f"{WORK}/cat_slim1084")]
bf1084 = "work/muse_bfdeepfields/cat_slim1084"
if os.path.isdir(bf1084) and not os.path.isdir(SLIMS[2][1]):
    SLIMS[2] = ("1084", bf1084)
    log("1084 slim source = bfdeepfields built slim (read-only reuse candidate)")

for prog, d in SLIMS:
    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    log(f"SLIM {prog} dir={d} nfiles={len(files)}")
    if not files:
        continue
    t0 = pq.read_table(files[0])
    log(f"  schema_first: {t0.column_names}")
    gaia = pd.read_csv(f"work/muse_gaia4xp/gaia_dr4_box_{prog}.csv")
    g = gaia["phot_g_mean_mag"].to_numpy(float)
    bins = [(10, 15), (15, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22)]
    log("  GAIA G counts:", {f"{a}-{b}": int(((g >= a) & (g < b)).sum()) for a, b in bins},
        "finite_pm:", int(np.isfinite(gaia["pmra"]).sum()), "finite_bprp:", int(np.isfinite(gaia["bp_rp"]).sum()))

# exposure MJD ranges from index csvs
for prog in ("1049", "1062", "1084"):
    p = f"data/index/exposures_{prog}.csv"
    if os.path.exists(p):
        rows = list(csv.DictReader(open(p)))
        mj = [float(r["mjd_mid"]) for r in rows if r.get("mjd_mid")]
        log(f"EXPOSURES {prog} n={len(rows)} mjd_mid_min={min(mj):.2f} max={max(mj):.2f} cols={list(rows[0])}")

# match counts + saturation fractions on slim subsets (counts only)
for prog, d in SLIMS:
    files = sorted(glob.glob(os.path.join(d, "*.parquet")))
    if not files:
        continue
    t0 = pq.read_table(files[0])
    if "ra_psf" not in t0.column_names:
        log(f"MATCH {prog} NO ra_psf columns={t0.column_names}"); continue
    gaia = pd.read_csv(f"work/muse_gaia4xp/gaia_dr4_box_{prog}.csv",
                        usecols=["ra", "dec", "pmra", "pmdec", "phot_g_mean_mag", "bp_rp"])
    ok = np.isfinite(gaia["ra"]) & np.isfinite(gaia["dec"]) & np.isfinite(gaia["pmra"]) & np.isfinite(gaia["pmdec"])
    gaia = gaia[ok].reset_index(drop=True)
    # propagate to 2026.75 (MJD ~608?? use decimal year); dt from 2017.5
    dt = 2026.75 - 2017.5
    ra = gaia["ra"].to_numpy(float) + gaia["pmra"].to_numpy(float) * dt / 3600000.0 / np.maximum(np.cos(np.deg2rad(gaia["dec"].to_numpy(float))), 0.2)
    dec = gaia["dec"].to_numpy(float) + gaia["pmdec"].to_numpy(float) * dt / 3600000.0
    tree = cKDTree(np.column_stack([ra * np.cos(np.deg2rad(dec)), dec]))
    tot = {0.05: 0, 0.10: 0, 0.50: 0}
    satfrac = {}
    nrows = 0
    for f in files[:60]:  # audit sample only
        t = pq.read_table(f, columns=["ra_psf", "dec_psf", "psf_flux", "image_flags"] if "image_flags" in t0.column_names else ["ra_psf", "dec_psf", "psf_flux"]).to_pandas()
        nrows += len(t)
        if len(t) == 0:
            continue
        fin = np.isfinite(t["ra_psf"].to_numpy(float)) & np.isfinite(t["dec_psf"].to_numpy(float))
        t = t[fin]
        if len(t) == 0:
            continue
        xy = np.column_stack([t["ra_psf"].to_numpy(float) * np.cos(np.deg2rad(t["dec_psf"].to_numpy(float))), t["dec_psf"].to_numpy(float)])
        dist, _ = tree.query(xy)
        sep = dist * 3600.0
        for th in tot:
            tot[th] += int((sep <= th).sum())
        if "image_flags" in t:
            mag = 31.4 - 2.5 * np.log10(np.where(t["psf_flux"].to_numpy(float) > 0, t["psf_flux"].to_numpy(float), np.nan))
            bit2 = ((t["image_flags"].to_numpy(int) >> 2) & 1).astype(bool)
            for a, b in [(17, 18), (18, 19), (19, 20), (20, 21.5)]:
                m = (mag >= a) & (mag < b)
                if m.sum():
                    k = f"{a}-{b}"
                    prev = satfrac.get(k, [0, 0]); prev[0] += int(bit2[m].sum()); prev[1] += int(m.sum()); satfrac[k] = prev
    log(f"MATCH {prog} audit_files=60 rows={nrows} sep_counts={tot}")
    log(f"  image_flags_bit2(sat?) frac by magbin:", {k: round(v[0] / max(v[1], 1), 4) for k, v in sorted(satfrac.items())}, satfrac)

open(f"{WORK}/audit.txt", "w").write("\n".join(lines) + "\n")
log("AUDIT_DONE")
