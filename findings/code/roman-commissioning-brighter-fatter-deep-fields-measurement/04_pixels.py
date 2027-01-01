#!/usr/bin/env python3
"""Pixel verification subset P1 (frozen RULES.md): first F158 exposure per
program, detectors 1/9/18, L2 cal stamps, moment size R vs mag; slope sign
and Spearman(lnR, catalogue ln fwhm) per RULES. Downloads L2, deletes each
file after extraction. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, urllib.request
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import asdf
from scipy import stats

WORK = "work/muse_bfdeepfields"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public"
SOURCES = [("1049", "work/muse_binaries/cat_slim/1049"),
           ("1062", "work/muse_psfshape/cat_slim/1062"),
           ("1084", f"{WORK}/cat_slim1084")]
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "fwhm", "nn_distance",
        "is_extended", "mag", "prog", "exp", "filt", "det"]
DETS = [1, 9, 18]
HALF = 5  # 11x11 stamp


def download(key, dest):
    req = urllib.request.Request(key, headers={"User-Agent": "muse-bfdeepfields/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(f"{WORK}/l2tmp", exist_ok=True)
    rows_all = []
    summary = []
    counts = []  # per-detector attempted/finite/dq-excluded/kept (mechanics counter, RULES amendment 2026-12-14)
    for prog, d in SOURCES:
        # first F158 exposure (sorted exp id) among slim files of this prog
        files = sorted(glob.glob(os.path.join(d, "*_f158.parquet")))
        if not files:
            print(prog, "NO F158 slim files", flush=True)
            continue
        df0 = pq.read_table(files[0], columns=COLS).to_pandas()
        exp = str(df0["exp"].iloc[0]); filt = "F158"
        print(f"{prog} pixel exposure {exp}", flush=True)
        prog_rows = []
        for det in DETS:
            fpath = f"{d}/{exp}_wfi{det:02d}_f158.parquet"
            if not os.path.exists(fpath):
                # exp may differ per file naming; find matching
                cands = sorted(glob.glob(os.path.join(d, f"{exp}_wfi{det:02d}_*.parquet")))
                if not cands:
                    print(" missing slim", exp, det, flush=True); continue
                fpath = cands[0]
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
            if len(stars) == 0:
                continue
            key = f"{BASE}/{prog}/L2/{exp}_wfi{det:02d}_f158_cal.asdf"
            dest = f"{WORK}/l2tmp/{exp}_wfi{det:02d}_f158_cal.asdf"
            try:
                download(key, dest)
            except Exception as e:
                print(f" DOWNLOAD_FAIL {prog} {exp} det{det}: {e}", flush=True)
                continue
            try:
                with asdf.open(dest) as af:
                    ro = af["roman"]
                    data = np.asarray(ro["data"], dtype=float)
                    dq = np.asarray(ro["dq"])
            finally:
                os.remove(dest)
            n_fin = n_dq = n_kept_det = 0
            for _, s in stars.iterrows():
                xi, yi = int(round(float(s["x_psf"]))), int(round(float(s["y_psf"])))
                stamp = data[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
                dstamp = dq[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
                if stamp.shape != (11, 11) or not np.all(np.isfinite(stamp)):
                    continue
                n_fin += 1
                if np.any(dstamp[3:8, 3:8] != 0):
                    n_dq += 1
                    continue
                n_kept_det += 1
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
                cx = (w * xx).sum() / tot; cy = (w * yy).sum() / tot
                mxx = float((w * (xx - 5.0) ** 2).sum() / tot)
                myy = float((w * (yy - 5.0) ** 2).sum() / tot)
                R = float(np.sqrt(max(mxx + myy, 0.0)))
                prog_rows.append(dict(prog=prog, exp=exp, filt=filt, det=det,
                                      x_psf=float(s["x_psf"]), y_psf=float(s["y_psf"]),
                                      mag=float(s["mag_calc"]), fwhm_cat=float(s["fwhm"]),
                                      nn_distance=float(s["nn_distance"]),
                                      R_moment=R, peak=pk, bkg=bkg, flux_moment=float(tot)))
            counts.append(dict(prog=prog, exp=exp, filt=filt, det=det, n_catalogue=int(len(stars)),
                               n_finite_stamp=int(n_fin), n_dq_excluded=int(n_dq), n_kept=int(n_kept_det)))
            print(f" {prog} det{det}: stars_done cumulative {len(prog_rows)} (catalogue {len(stars)}, dq_excluded {n_dq})", flush=True)
        rows_all += prog_rows
        if len(prog_rows) >= 10:
            p = pd.DataFrame(prog_rows)
            # det-demeaned slope lnR vs mag + Spearman(lnR, ln fwhm_cat)
            x = p["mag"].to_numpy(dtype=float) - p.groupby("det")["mag"].transform("mean").to_numpy(dtype=float)
            y = np.log(p["R_moment"].to_numpy(dtype=float)) - p.groupby("det")["R_moment"].transform(lambda v: np.log(v).mean()).to_numpy(dtype=float) if False else None
            lnr = np.log(p["R_moment"].to_numpy(dtype=float))
            lnr_dm = lnr - p.assign(lnr=lnr).groupby("det")["lnr"].transform("mean").to_numpy(dtype=float)
            lnf = np.log(p["fwhm_cat"].to_numpy(dtype=float))
            b = float(np.sum(x * lnr_dm) / np.sum(x * x)) if np.sum(x * x) > 0 else np.nan
            sp = stats.spearmanr(lnr, lnf)
            summary.append(dict(prog=prog, exp=exp, n_stars=len(p), slope_lnR_per_mag=b,
                                spearman_lnR_lnfwhm=float(sp[0]), spearman_p=float(sp[1]),
                                med_R=float(np.median(p["R_moment"])), med_peak=float(np.median(p["peak"]))))
            print(f" {prog} P1: n={len(p)} slope_lnR={b:+.5f} spearman={sp[0]:.3f}", flush=True)
        else:
            summary.append(dict(prog=prog, exp=exp, n_stars=len(prog_rows), slope_lnR_per_mag=np.nan,
                                spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan, med_R=np.nan, med_peak=np.nan))
    pd.DataFrame(counts).to_csv(f"{WORK}/pixel_counts.csv", index=False)
    pd.DataFrame(rows_all).to_csv(f"{WORK}/pixel_subset.csv", index=False)
    pd.DataFrame(summary).to_csv(f"{WORK}/pixel_summary.csv", index=False)
    print(pd.DataFrame(summary).to_string(), flush=True)
    print("PIXELS_DONE", flush=True)


if __name__ == "__main__":
    main()
