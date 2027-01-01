#!/usr/bin/env python3
"""Pixel verification subset P1 (frozen RULES.md): the single F146 exposure,
detectors 1/9/18, L2 cal stamps, moment size R vs mag; slope sign and
Spearman(lnR, catalogue ln fwhm) per RULES. Downloads L2, deletes each
file after extraction. Run on kurn, gated."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import urllib.request
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import asdf
from scipy import stats

WORK = "work/muse_1026bf"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public"
EXP = "r0102601001001001001_0001"
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "fwhm", "nn_distance",
        "is_extended", "mag", "prog", "exp", "filt", "det"]
DETS = [1, 9, 18]
HALF = 5


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "muse-1026bf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(f"{WORK}/l2tmp", exist_ok=True)
    rows_all, counts = [], []
    for det in DETS:
        fpath = f"{WORK}/cat_slim/{EXP}_wfi{det:02d}_f146.parquet"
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
        n_fin = n_dq = n_kept = 0
        prog_rows = []
        if len(stars):
            key = f"{BASE}/1026/L2/{EXP}_wfi{det:02d}_f146_cal.asdf"
            dest = f"{WORK}/l2tmp/{EXP}_wfi{det:02d}_f146_cal.asdf"
            try:
                download(key, dest)
            except Exception as e:
                print(f" DOWNLOAD_FAIL det{det}: {e}", flush=True)
                counts.append(dict(prog="1026", exp=EXP, filt="F146", det=det, n_catalogue=int(len(stars)),
                                   n_finite_stamp=0, n_dq_excluded=0, n_kept=0, note=f"download failed: {e}"))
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
                dstamp = dq[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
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
                prog_rows.append(dict(prog="1026", exp=EXP, filt="F146", det=det,
                                      x_psf=float(s["x_psf"]), y_psf=float(s["y_psf"]),
                                      mag=float(s["mag_calc"]), fwhm_cat=float(s["fwhm"]),
                                      nn_distance=float(s["nn_distance"]),
                                      R_moment=R, peak=pk, bkg=bkg, flux_moment=float(tot)))
        counts.append(dict(prog="1026", exp=EXP, filt="F146", det=det, n_catalogue=int(len(stars)),
                           n_finite_stamp=int(n_fin), n_dq_excluded=int(n_dq), n_kept=int(len(prog_rows))))
        rows_all += prog_rows
        print(f" det{det}: catalogue {len(stars)} finite {n_fin} dq_excluded {n_dq} kept_rows {len(prog_rows)}", flush=True)
    pd.DataFrame(counts).to_csv(f"{WORK}/pixel_counts.csv", index=False)
    pd.DataFrame(rows_all).to_csv(f"{WORK}/pixel_subset.csv", index=False)
    if len(rows_all) >= 10:
        p = pd.DataFrame(rows_all)
        x = p["mag"].to_numpy(dtype=float) - p.groupby("det")["mag"].transform("mean").to_numpy(dtype=float)
        lnr = np.log(p["R_moment"].to_numpy(dtype=float))
        lnr_dm = lnr - p.assign(lnr=lnr).groupby("det")["lnr"].transform("mean").to_numpy(dtype=float)
        lnf = np.log(p["fwhm_cat"].to_numpy(dtype=float))
        b = float(np.sum(x * lnr_dm) / np.sum(x * x)) if np.sum(x * x) > 0 else np.nan
        sp = stats.spearmanr(lnr, lnf)
        summ = [dict(prog="1026", exp=EXP, filt="F146", n_stars=len(p), slope_lnR_per_mag=b,
                     spearman_lnR_lnfwhm=float(sp[0]), spearman_p=float(sp[1]),
                     med_R=float(np.median(p["R_moment"])), med_peak=float(np.median(p["peak"])))]
    else:
        summ = [dict(prog="1026", exp=EXP, filt="F146", n_stars=len(rows_all), slope_lnR_per_mag=np.nan,
                     spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan, med_R=np.nan, med_peak=np.nan)]
    pd.DataFrame(summ).to_csv(f"{WORK}/pixel_summary.csv", index=False)
    print(pd.DataFrame(summ).to_string(), flush=True)
    print("PIXELS_DONE", flush=True)


if __name__ == "__main__":
    main()
