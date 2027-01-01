#!/usr/bin/env python3
"""Pixel verification subset P1 (frozen RULES.md): first selected F146
exposure of 1018 E1 and of 1018 E2, first selected F158 seg1 exposure of
1006; detectors 1/9/18; L2 cal stamps, moment size R vs mag; slope sign
and Spearman(lnR, catalogue ln fwhm) per RULES. Downloads L2, deletes
each file after extraction. Run on kurn from project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob, urllib.request
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import asdf
from scipy import stats

WORK = "work/muse_lmcbf"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public"
SLIM = f"{WORK}/cat_slim"
# (label, prog, grp, raw_filt token in L2 key, catalogue group for sign comparison)
TARGETS = [("1018F146E1", "1018", "f146e1", "f146", "F146E1"),
           ("1018F146E2", "1018", "f146e2", "f146", "F146E2"),
           ("1006F158", "1006", "f158", "f158", "F158")]
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "fwhm", "nn_distance",
        "is_extended", "det", "seg"]
DETS = [1, 9, 18]
HALF = 5


def download(key, dest):
    req = urllib.request.Request(key, headers={"User-Agent": "muse-lmcbf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(f"{WORK}/l2tmp", exist_ok=True)
    rows_all, summary, counts = [], [], []
    for label, prog, grp, raw_filt, catgrp in TARGETS:
        files = sorted(glob.glob(os.path.join(SLIM, f"*_wfi01_{grp}.parquet")))
        # 1006 F158: first selected seg1 exposure (seg tag in slim files)
        chosen = None
        for fpath in files:
            t = pq.read_table(fpath, columns=["exp", "seg", "filt", "prog"])
            if prog == "1006" and str(t.column("seg")[0].as_py()) != "1":
                continue
            chosen = (fpath, str(t.column("exp")[0].as_py()))
            break
        if chosen is None:
            print(label, "NO slim files", flush=True)
            summary.append(dict(prog=prog, grp=catgrp, exp="", n_stars=0, slope_lnR_per_mag=np.nan,
                                spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan, med_R=np.nan, med_peak=np.nan))
            continue
        exp = chosen[1]
        print(f"{label} pixel exposure {exp}", flush=True)
        prog_rows = []
        for det in DETS:
            fpath = f"{SLIM}/{exp}_wfi{det:02d}_{grp}.parquet"
            if not os.path.exists(fpath):
                cands = sorted(glob.glob(os.path.join(SLIM, f"{exp}_wfi{det:02d}_*.parquet")))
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
                counts.append(dict(prog=prog, grp=catgrp, exp=exp, det=det, n_catalogue=0,
                                   n_finite_stamp=0, n_dq_excluded=0, n_kept=0))
                continue
            key = f"{BASE}/{prog}/L2/{exp}_wfi{det:02d}_{raw_filt}_cal.asdf"
            dest = f"{WORK}/l2tmp/{exp}_wfi{det:02d}_{raw_filt}_cal.asdf"
            try:
                download(key, dest)
            except Exception as e:
                print(f" DOWNLOAD_FAIL {label} {exp} det{det}: {e}", flush=True)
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
                mxx = float((w * (xx - 5.0) ** 2).sum() / tot)
                myy = float((w * (yy - 5.0) ** 2).sum() / tot)
                R = float(np.sqrt(max(mxx + myy, 0.0)))
                prog_rows.append(dict(prog=prog, grp=catgrp, exp=exp, filt=catgrp, det=det,
                                      x_psf=float(s["x_psf"]), y_psf=float(s["y_psf"]),
                                      mag=float(s["mag_calc"]), fwhm_cat=float(s["fwhm"]),
                                      nn_distance=float(s["nn_distance"]),
                                      R_moment=R, peak=pk, bkg=bkg, flux_moment=float(tot)))
            counts.append(dict(prog=prog, grp=catgrp, exp=exp, det=det, n_catalogue=int(len(stars)),
                               n_finite_stamp=int(n_fin), n_dq_excluded=int(n_dq), n_kept=int(n_kept_det)))
            print(f" {label} det{det}: catalogue {len(stars)} dq_excluded {n_dq} kept_det {n_kept_det}", flush=True)
        rows_all += prog_rows
        if len(prog_rows) >= 10:
            p = pd.DataFrame(prog_rows)
            x = p["mag"].to_numpy(dtype=float) - p.groupby("det")["mag"].transform("mean").to_numpy(dtype=float)
            lnr = np.log(p["R_moment"].to_numpy(dtype=float))
            lnr_dm = lnr - p.assign(lnr=lnr).groupby("det")["lnr"].transform("mean").to_numpy(dtype=float)
            lnf = np.log(p["fwhm_cat"].to_numpy(dtype=float))
            b = float(np.sum(x * lnr_dm) / np.sum(x * x)) if np.sum(x * x) > 0 else np.nan
            sp = stats.spearmanr(lnr, lnf)
            summary.append(dict(prog=prog, grp=catgrp, exp=exp, n_stars=len(p), slope_lnR_per_mag=b,
                                spearman_lnR_lnfwhm=float(sp[0]), spearman_p=float(sp[1]),
                                med_R=float(np.median(p["R_moment"])), med_peak=float(np.median(p["peak"]))))
            print(f" {label} P1: n={len(p)} slope_lnR={b:+.5f} spearman={sp[0]:.3f}", flush=True)
        else:
            summary.append(dict(prog=prog, grp=catgrp, exp=exp, n_stars=len(prog_rows), slope_lnR_per_mag=np.nan,
                                spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan, med_R=np.nan, med_peak=np.nan))
    pd.DataFrame(counts).to_csv(f"{WORK}/pixel_counts.csv", index=False)
    pd.DataFrame(rows_all).to_csv(f"{WORK}/pixel_subset.csv", index=False)
    pd.DataFrame(summary).to_csv(f"{WORK}/pixel_summary.csv", index=False)
    print(pd.DataFrame(summary).to_string(), flush=True)
    print("PIXELS_DONE", flush=True)


if __name__ == "__main__":
    main()
