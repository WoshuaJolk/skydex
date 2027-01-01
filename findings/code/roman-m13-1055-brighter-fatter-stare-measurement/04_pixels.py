#!/usr/bin/env python3
"""Pixel verification subset P1 (frozen RULES.md): first stride-selected
stare exposure per date, detectors {1,9,18} + core-count detector, L2 cal
stamps, moment size R vs mag. Downloads L2, deletes each file. Kurn only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, urllib.request
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import asdf
from scipy import stats

WORK = "work/muse_m13bf"
SLIM = f"{WORK}/cat_slim1055"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public/1055/L2"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err", "fwhm",
        "nn_distance", "is_extended", "mag", "exp", "filt", "det", "date"]
HALF = 5
CRA, CDEC = 250.4218, 36.4599


def download(key, dest):
    req = urllib.request.Request(key, headers={"User-Agent": "muse-m13bf/1.0"})
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def r_arcsec(ra, dec):
    dra = (ra - CRA) * np.cos(np.deg2rad(CDEC)) * 3600.0
    ddec = (dec - CDEC) * 3600.0
    return np.sqrt(dra ** 2 + ddec ** 2)


def main():
    os.makedirs(f"{WORK}/l2tmp", exist_ok=True)
    # first stride-selected exposure per date from the subset list (exp order in file)
    sub = pd.read_csv(f"{WORK}/exposures_1055_subset.csv")
    exps_by_date = {}
    for d, g in sub.groupby("date"):
        exps_by_date[int(d)] = sorted(g["exp"].unique().tolist())
    rows_all, summary, counts = [], [], []
    for date in (0, 1):
        exp = exps_by_date[date][0]
        # core detector: largest slim count within 60 arcsec of centre (counts only)
        core_det, core_n, det_counts = None, -1, {}
        for det in range(1, 19):
            fpath = f"{SLIM}/{exp}_wfi{det:02d}_f146.parquet"
            if not os.path.exists(fpath):
                det_counts[det] = 0
                continue
            dfc = pq.read_table(fpath, columns=["ra_psf", "dec_psf"]).to_pandas()
            rr = r_arcsec(dfc["ra_psf"].to_numpy(dtype=float), dfc["dec_psf"].to_numpy(dtype=float))
            c = int((rr < 60).sum())
            det_counts[det] = c
            if c > core_n:
                core_n, core_det = c, det
        dets = sorted({1, 9, 18, core_det} - {None})
        print(f"date {date} pixel exposure {exp} core_det={core_det} (n60={core_n}) dets={dets}", flush=True)
        date_rows = []
        for det in dets:
            fpath = f"{SLIM}/{exp}_wfi{det:02d}_f146.parquet"
            if not os.path.exists(fpath):
                print(" missing slim", exp, det, flush=True); continue
            df = pq.read_table(fpath, columns=COLS).to_pandas()
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
                sn = flux / df["psf_flux_err"].to_numpy(dtype=float)
            m = ((mag >= 17.0) & (mag <= 20.0) & (sn > 50)
                 & (df["nn_distance"].to_numpy(dtype=float) > 2.0)
                 & (~df["is_extended"].fillna(True).to_numpy(dtype=bool))
                 & (df["x_psf"].to_numpy(dtype=float) >= 30) & (df["x_psf"].to_numpy(dtype=float) <= 4066)
                 & (df["y_psf"].to_numpy(dtype=float) >= 30) & (df["y_psf"].to_numpy(dtype=float) <= 4066))
            stars = df.loc[m].copy(); stars["mag_calc"] = mag[m]
            stars["r_arcsec"] = r_arcsec(stars["ra_psf"].to_numpy(dtype=float), stars["dec_psf"].to_numpy(dtype=float))
            n_fin = n_dq = n_kept = 0
            if len(stars) == 0:
                counts.append(dict(date=date, exp=exp, det=det, is_core=bool(det == core_det),
                                   n_catalogue=0, n_finite_stamp=0, n_dq_excluded=0, n_kept=0))
                continue
            key = f"{BASE}/{exp}_wfi{det:02d}_f146_cal.asdf"
            dest = f"{WORK}/l2tmp/{exp}_wfi{det:02d}_f146_cal.asdf"
            try:
                download(key, dest)
            except Exception as e:
                print(f" DOWNLOAD_FAIL date{date} det{det}: {e}", flush=True)
                counts.append(dict(date=date, exp=exp, det=det, is_core=bool(det == core_det),
                                   n_catalogue=int(len(stars)), n_finite_stamp=0, n_dq_excluded=0, n_kept=0))
                continue
            try:
                with asdf.open(dest) as af:
                    ro = af["roman"]
                    data = np.asarray(ro["data"], dtype=float)
                    dq = np.asarray(ro["dq"])
            finally:
                os.remove(dest)
            for _, s in stars.iterrows():
                xi, yi = int(round(float(s["x_psf"]))), int(round(float(s["y_psf"])))
                stamp = data[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
                dstamp = dq[yi - HALF:yi + HALF + 1, xi - HALF:yi + HALF + 1]
                if stamp.shape != (11, 11) or not np.all(np.isfinite(stamp)):
                    continue
                n_fin += 1
                if np.any(dstamp[3:8, 3:8] != 0):
                    n_dq += 1
                    continue
                n_kept += 1
                border = np.concatenate([stamp[0, :], stamp[-1, :], stamp[:, 0], stamp[:, -1]])
                bkg = float(np.median(border))
                w = np.clip(stamp - bkg, 0, None)
                pk = float(w.max())
                if pk <= 0:
                    continue
                w = np.where(w > 0.02 * pk, w, 0.0)
                tot = w.sum()
                if tot <= 0:
                    continue
                yy, xx = np.mgrid[0:11, 0:11]
                mxx = float((w * (xx - 5.0) ** 2).sum() / tot)
                myy = float((w * (yy - 5.0) ** 2).sum() / tot)
                R = float(np.sqrt(max(mxx + myy, 0.0)))
                date_rows.append(dict(date=date, exp=exp, det=det, is_core=bool(det == core_det),
                                      x_psf=float(s["x_psf"]), y_psf=float(s["y_psf"]),
                                      mag=float(s["mag_calc"]), fwhm_cat=float(s["fwhm"]),
                                      nn_distance=float(s["nn_distance"]), r_arcsec=float(s["r_arcsec"]),
                                      R_moment=R, peak=pk, bkg=bkg, flux_moment=float(tot)))
            counts.append(dict(date=date, exp=exp, det=det, is_core=bool(det == core_det),
                               n_catalogue=int(len(stars)), n_finite_stamp=int(n_fin),
                               n_dq_excluded=int(n_dq), n_kept=int(n_kept)))
            print(f" date{date} det{det}: kept cumulative {len(date_rows)} (catalogue {len(stars)}, dq {n_dq})", flush=True)
        rows_all += date_rows
        def slope_spearman(p):
            if len(p) < 10:
                return np.nan, np.nan, np.nan
            x = p["mag"].to_numpy(dtype=float) - p.groupby("det")["mag"].transform("mean").to_numpy(dtype=float)
            lnr = np.log(p["R_moment"].to_numpy(dtype=float))
            lnr_dm = lnr - p.assign(lnr=lnr).groupby("det")["lnr"].transform("mean").to_numpy(dtype=float)
            b = float(np.sum(x * lnr_dm) / np.sum(x * x)) if np.sum(x * x) > 0 else np.nan
            sp = stats.spearmanr(lnr, np.log(p["fwhm_cat"].to_numpy(dtype=float)))
            return b, float(sp[0]), float(sp[1])
        if len(date_rows) >= 10:
            p = pd.DataFrame(date_rows)
            b, sp, spp = slope_spearman(p)
            b_in, sp_in, _ = slope_spearman(p[p["r_arcsec"] < 180])
            b_out, sp_out, _ = slope_spearman(p[p["r_arcsec"] >= 180])
            summary.append(dict(date=date, exp=exp, core_det=core_det, n_stars=int(len(p)),
                                slope_lnR_per_mag=b, spearman_lnR_lnfwhm=sp, spearman_p=spp,
                                med_R=float(np.median(p["R_moment"])), med_peak=float(np.median(p["peak"])),
                                n_r_lt180=int((p["r_arcsec"] < 180).sum()), slope_lnR_r_lt180=b_in,
                                n_r_ge180=int((p["r_arcsec"] >= 180).sum()), slope_lnR_r_ge180=b_out))
            print(f" date{date} P1: n={len(p)} slope_lnR={b:+.5f} spearman={sp:.3f} inner={b_in} outer={b_out}", flush=True)
        else:
            summary.append(dict(date=date, exp=exp, core_det=core_det, n_stars=int(len(date_rows)),
                                slope_lnR_per_mag=np.nan, spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan,
                                med_R=np.nan, med_peak=np.nan, n_r_lt180=0, slope_lnR_r_lt180=np.nan,
                                n_r_ge180=0, slope_lnR_r_ge180=np.nan))
    pd.DataFrame(counts).to_csv(f"{WORK}/pixel_counts.csv", index=False)
    pd.DataFrame(rows_all).to_csv(f"{WORK}/pixel_subset.csv", index=False)
    pd.DataFrame(summary).to_csv(f"{WORK}/pixel_summary.csv", index=False)
    print(pd.DataFrame(summary).to_string(), flush=True)
    print("PIXELS_DONE", flush=True)


if __name__ == "__main__":
    main()
