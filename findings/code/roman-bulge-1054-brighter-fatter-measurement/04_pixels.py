#!/usr/bin/env python3
"""Pixel verification subset P1 (frozen RULES.md): index-0 F146 exposure of
sf0/sf2/sf5, detectors 1/9/18, L2 cal stamps, moment size R vs mag.
Mandatory isolation nn>2 (primary). Downloads L2, deletes each file after
extraction. Run on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import urllib.request
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import asdf
from scipy import stats

WORK = "work/muse_bulgebf"
SLIM = f"{WORK}/cat_slim1054"
BASE = "https://stpubdata.s3.amazonaws.com/roman/public"
SUBFIELDS = [0, 2, 5]
DETS = [1, 9, 18]
HALF = 5
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "fwhm", "nn_distance", "is_extended", "det"]


def download(key, dest):
    req = urllib.request.Request(key, headers={"User-Agent": "muse-bulgebf/1.0"})
    with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
        while True:
            b = r.read(1 << 22)
            if not b:
                break
            f.write(b)


def main():
    os.makedirs(f"{WORK}/l2tmp", exist_ok=True)
    sel = pd.read_csv(f"{WORK}/exposures_1054_subset.csv", dtype={"exp": str})
    rows_all, summary, counts = [], [], []
    for sf in SUBFIELDS:
        cand = sel[(sel["filt"] == "F146") & (sel["subfield"] == sf) & (sel["index_in_sf"] == 0)]
        if not len(cand):
            print(f"sf{sf} no index-0 exposure", flush=True); continue
        exp = str(cand.iloc[0]["exp"])
        print(f"sf{sf} pixel exposure {exp}", flush=True)
        prog_rows = []
        for det in DETS:
            fpath = f"{SLIM}/{exp}_wfi{det:02d}_f146.parquet"
            if not os.path.exists(fpath):
                counts.append(dict(subfield=sf, exp=exp, det=det, n_catalogue=0, n_finite_stamp=0, n_dq_excluded=0, n_kept=0, status="no_slim"))
                continue
            df = pq.read_table(fpath, columns=COLS).to_pandas()
            flux = df["psf_flux"].to_numpy(float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
                sn = flux / df["psf_flux_err"].to_numpy(float)
            m = ((mag >= 17.0) & (mag <= 20.0) & (sn > 50)
                 & (df["nn_distance"].to_numpy(float) > 2.0)
                 & (~df["is_extended"].fillna(True).to_numpy(bool))
                 & (df["x_psf"].to_numpy(float) >= 30) & (df["x_psf"].to_numpy(float) <= 4066)
                 & (df["y_psf"].to_numpy(float) >= 30) & (df["y_psf"].to_numpy(float) <= 4066))
            stars = df.loc[m].copy(); stars["mag_calc"] = mag[m]
            if not len(stars):
                counts.append(dict(subfield=sf, exp=exp, det=det, n_catalogue=0, n_finite_stamp=0, n_dq_excluded=0, n_kept=0, status="no_stars"))
                continue
            key = f"{BASE}/1054/L2/{exp}_wfi{det:02d}_f146_cal.asdf"
            dest = f"{WORK}/l2tmp/{exp}_wfi{det:02d}_f146_cal.asdf"
            try:
                download(key, dest)
            except Exception as e:
                print(f" DOWNLOAD_FAIL sf{sf} {exp} det{det}: {e}", flush=True)
                counts.append(dict(subfield=sf, exp=exp, det=det, n_catalogue=int(len(stars)), n_finite_stamp=0, n_dq_excluded=0, n_kept=0, status="download_fail"))
                continue
            try:
                with asdf.open(dest) as af:
                    ro = af["roman"]
                    data = np.asarray(ro["data"], dtype=float)
                    dq = np.asarray(ro["dq"])
            finally:
                os.remove(dest)
            n_fin = n_dq = n_kept = 0
            for _, s in stars.iterrows():
                xi, yi = int(round(float(s["x_psf"]))), int(round(float(s["y_psf"])))
                stamp = data[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
                dstamp = dq[yi - HALF:yi + HALF + 1, xi - HALF:xi + HALF + 1]
                if stamp.shape != (11, 11) or not np.all(np.isfinite(stamp)):
                    continue
                n_fin += 1
                if np.any(dstamp[3:8, 3:8] != 0):
                    n_dq += 1; continue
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
                prog_rows.append(dict(subfield=sf, exp=exp, filt="F146", det=det,
                                      x_psf=float(s["x_psf"]), y_psf=float(s["y_psf"]),
                                      mag=float(s["mag_calc"]), fwhm_cat=float(s["fwhm"]),
                                      nn_distance=float(s["nn_distance"]),
                                      R_moment=R, peak=pk, bkg=bkg, flux_moment=float(tot)))
            counts.append(dict(subfield=sf, exp=exp, det=det, n_catalogue=int(len(stars)),
                               n_finite_stamp=int(n_fin), n_dq_excluded=int(n_dq), n_kept=int(n_kept), status="ok"))
            print(f" sf{sf} det{det}: kept {n_kept} (catalogue {len(stars)}, dq_excluded {n_dq})", flush=True)
        rows_all += prog_rows
        if len(prog_rows) >= 10:
            p = pd.DataFrame(prog_rows)
            x = p["mag"].to_numpy(float) - p.groupby("det")["mag"].transform("mean").to_numpy(float)
            lnr = np.log(p["R_moment"].to_numpy(float))
            lnr_dm = lnr - p.assign(lnr=lnr).groupby("det")["lnr"].transform("mean").to_numpy(float)
            lnf = np.log(p["fwhm_cat"].to_numpy(float))
            b = float(np.sum(x * lnr_dm) / np.sum(x * x)) if np.sum(x * x) > 0 else np.nan
            sp = stats.spearmanr(lnr, lnf)
            summary.append(dict(subfield=sf, exp=exp, n_stars=len(p), slope_lnR_per_mag=b,
                                spearman_lnR_lnfwhm=float(sp[0]), spearman_p=float(sp[1]),
                                med_R=float(np.median(p["R_moment"])), med_peak=float(np.median(p["peak"]))))
            print(f" sf{sf} P1: n={len(p)} slope_lnR={b:+.5f} spearman={sp[0]:.3f}", flush=True)
        else:
            summary.append(dict(subfield=sf, exp=exp, n_stars=len(prog_rows), slope_lnR_per_mag=np.nan,
                                spearman_lnR_lnfwhm=np.nan, spearman_p=np.nan, med_R=np.nan, med_peak=np.nan))
    pd.DataFrame(counts).to_csv(f"{WORK}/pixel_counts.csv", index=False)
    pd.DataFrame(rows_all).to_csv(f"{WORK}/pixel_subset.csv", index=False)
    pd.DataFrame(summary).to_csv(f"{WORK}/pixel_summary.csv", index=False)
    print(pd.DataFrame(summary).to_string(), flush=True)
    print("PIXELS_DONE", flush=True)


if __name__ == "__main__":
    main()
