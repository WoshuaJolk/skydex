#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, M13 stare (frozen RULES.md).
Primary: exposure-demeaned slope of ln fwhm vs mag per (date,det) and pooled
per date; controls C1 scramble, C2 halves, C3 spatial, C4 subranges,
C5 planted, C6 seeing, C7 aperture ratio, C8 radial/isolation crowding.
Reads our own slim work/muse_m13bf/cat_slim1055 (02_build1055.py)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

WORK = "work/muse_m13bf"
SLIM = f"{WORK}/cat_slim1055"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags",
        "mag", "prog", "exp", "filt", "det", "date"]
OBS = ["lnfwhm", "lnsemi", "lnseminor", "sharpness", "ellipticity",
       "lnaper01ratio", "e1p", "e2p"]
CRA, CDEC = 250.4218, 36.4599


def load():
    frames, log = [], []
    files = sorted(glob.glob(os.path.join(SLIM, "*.parquet")))
    nrow = 0
    for f in files:
        try:
            t = pq.read_table(f, columns=COLS)
        except Exception as e:
            log.append(f"UNREADABLE {f}: {e}")
            continue
        nrow += t.num_rows
        df = t.to_pandas()
        if len(df):
            frames.append(df)
    out = pd.concat(frames, ignore_index=True)
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["date"] = out["date"].astype(int)
    out["exp"] = out["exp"].astype(str)
    flux = out["psf_flux"].to_numpy(dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        out["mag"] = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        out["sn"] = flux / out["psf_flux_err"].to_numpy(dtype=float)
    out["lnfwhm"] = np.log(out["fwhm"].to_numpy(dtype=float))
    out["lnsemi"] = np.log(out["semimajor"].to_numpy(dtype=float))
    out["lnseminor"] = np.log(out["semiminor"].to_numpy(dtype=float))
    with np.errstate(divide="ignore", invalid="ignore"):
        out["lnaper01ratio"] = np.log(out["aper01_flux"].to_numpy(dtype=float) / np.where(flux > 0, flux, np.nan))
    ph = np.deg2rad(out["orientation_pix"].to_numpy(dtype=float))
    out["e1p"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * ph)
    out["e2p"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * ph)
    out["bx"] = np.clip((out["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    out["by"] = np.clip((out["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    dra = (out["ra_psf"].to_numpy(dtype=float) - CRA) * np.cos(np.deg2rad(CDEC)) * 3600.0
    ddec = (out["dec_psf"].to_numpy(dtype=float) - CDEC) * 3600.0
    out["r_arcsec"] = np.sqrt(dra ** 2 + ddec ** 2)
    log.append(f"1055 stare slim: files={len(files)} rows={nrow}")
    return out, log


def primary_mask(df, snmin=50, magmax=21.0):
    return ((df["mag"] >= 17.0) & (df["mag"] <= magmax) & (df["sn"] > snmin)
            & (df["nn_distance"].to_numpy(dtype=float) > 1.0)
            & (~df["is_extended"].fillna(True).to_numpy(dtype=bool))
            & (df["x_psf"].to_numpy(dtype=float) >= 20) & (df["x_psf"].to_numpy(dtype=float) <= 4060)
            & (df["y_psf"].to_numpy(dtype=float) >= 20) & (df["y_psf"].to_numpy(dtype=float) <= 4060)
            & np.isfinite(df["fwhm"].to_numpy(dtype=float)) & (df["fwhm"].to_numpy(dtype=float) > 0)
            & np.isfinite(df["semimajor"].to_numpy(dtype=float)) & (df["semimajor"].to_numpy(dtype=float) > 0)
            & np.isfinite(df["semiminor"].to_numpy(dtype=float)) & (df["semiminor"].to_numpy(dtype=float) > 0))


def demean(df, cols, by):
    g = df.groupby(by, sort=False)
    out = {}
    for c in cols:
        out[c] = df[c].to_numpy(dtype=float) - g[c].transform("mean").to_numpy(dtype=float)
    return out


def slope_se(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    if len(x) < 10 or np.sum(x * x) == 0:
        return np.nan, np.nan, int(len(x))
    b = float(np.sum(x * y) / np.sum(x * x))
    r = y - b * x
    dof = max(len(x) - 2, 1)
    se = float(np.sqrt(np.sum(r * r) / dof / np.sum(x * x)))
    return b, se, int(len(x))


def pooled_slopes(df, dm, keys):
    rows = []
    idxall = np.arange(len(df))
    tmp = pd.DataFrame({k: df[k].to_numpy() for k in keys})
    tmp["_i"] = idxall
    for keyvals, g in tmp.groupby(list(keys), sort=True):
        if not isinstance(keyvals, tuple):
            keyvals = (keyvals,)
        ii = g["_i"].to_numpy()
        row = dict(zip(keys, keyvals)); row["n"] = int(len(ii))
        for ob in OBS:
            b, se, _ = slope_se(dm["mag"][ii], dm[ob][ii])
            row[f"b_{ob}"] = b; row[f"se_{ob}"] = se
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    os.makedirs(WORK, exist_ok=True)
    df, log = load()
    prim = df[primary_mask(df)].copy().reset_index(drop=True)
    sec = df[primary_mask(df, snmin=20, magmax=21.5)].copy().reset_index(drop=True)
    keyscell = ["date", "det", "exp"]
    dm = demean(prim, ["mag"] + OBS, keyscell)

    perdet = pooled_slopes(prim, dm, ["date", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)
    pool = pooled_slopes(prim, dm, ["date"])
    dms = demean(sec, ["mag"] + OBS, keyscell)
    pools = pooled_slopes(sec, dms, ["date"])
    pools.insert(0, "sample", "secondary_Sn20_mag21.5")
    pool.insert(0, "sample", "primary_Sn50_mag21")
    extra = []
    for date, g in perdet.groupby("date"):
        r = dict(date=date)
        for ob in OBS:
            v = g[f"b_{ob}"].to_numpy(dtype=float)
            r[f"detmed_b_{ob}"] = float(np.nanmedian(v))
            r[f"detq25_b_{ob}"] = float(np.nanpercentile(v, 25))
            r[f"detq75_b_{ob}"] = float(np.nanpercentile(v, 75))
            r[f"detnegfrac_b_{ob}"] = float(np.mean(v < 0))
        extra.append(r)
    extra = pd.DataFrame(extra)
    pool2 = pool.merge(extra, on=["date"], how="left")
    pooled_all = pd.concat([pool2, pools], ignore_index=True)
    pooled_all.to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    rel = prim["lnfwhm"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnfwhm"].transform("median").to_numpy(dtype=float)
    rels = prim["lnsemi"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnsemi"].transform("median").to_numpy(dtype=float)
    prim2 = prim.copy(); prim2["rel_lnfwhm"] = rel; prim2["rel_lnsemi"] = rels
    prim2["magbin"] = np.clip(((prim2["mag"] - 17.0) // 1.0).astype(int), 0, 3)
    amp = prim2.groupby(["date", "magbin"]).agg(
        n=("rel_lnfwhm", "size"), med_rel_lnfwhm=("rel_lnfwhm", "median"),
        med_rel_lnsemi=("rel_lnsemi", "median")).reset_index()
    amp.to_csv(f"{WORK}/amplitudes_bins.csv", index=False)
    amps = []
    for date, g in amp.groupby("date"):
        d = {int(r.magbin): r for r in g.itertuples()}
        if 0 in d and 3 in d:
            amps.append(dict(date=date,
                             A_lnfwhm=float(d[0].med_rel_lnfwhm - d[3].med_rel_lnfwhm),
                             A_lnsemi=float(d[0].med_rel_lnsemi - d[3].med_rel_lnsemi),
                             n_bright=int(d[0].n), n_faint=int(d[3].n)))
    pd.DataFrame(amps).to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []
    dates = sorted(prim["date"].unique().tolist())
    date_arr = prim["date"].to_numpy()

    # C1 scramble within (date,det,exp)
    cell = (prim["date"].astype(str) + "|" + prim["det"].astype(str) + "|" + prim["exp"].astype(str)).to_numpy()
    cells = {}
    for i, c in enumerate(cell):
        cells.setdefault(c, []).append(i)
    cell_idx = [np.asarray(v) for v in cells.values()]
    d_idx = {}
    for d in dates:
        d_idx[d] = np.where(date_arr == d)[0]
    xdm = dm["mag"]; ydm = dm["lnfwhm"]
    den = {d: float(np.sum(xdm[ii] ** 2)) for d, ii in d_idx.items()}
    real_b = {d: float(np.sum(xdm[ii] * ydm[ii]) / den[d]) for d, ii in d_idx.items()}
    scr = {d: [] for d in dates}
    for s in range(4000, 4200):
        rng = np.random.default_rng(s)
        xp = xdm.copy()
        for ii in cell_idx:
            if len(ii) > 1:
                xp[ii] = xdm[ii][rng.permutation(len(ii))]
        for d, ii in d_idx.items():
            scr[d].append(float(np.sum(xp[ii] * ydm[ii]) / den[d]) if den[d] > 0 else np.nan)
    for d in dates:
        v = np.asarray(scr[d], dtype=float)
        controls.append(dict(control="C1_scramble", date=d, stat="scramble_sd_b_lnfwhm", value=float(np.nanstd(v))))
        controls.append(dict(control="C1_scramble", date=d, stat="scramble_absb_p99", value=float(np.nanpercentile(np.abs(v), 99))))
        controls.append(dict(control="C1_real", date=d, stat="pooled_b_lnfwhm", value=real_b[d]))
        controls.append(dict(control="C1_real", date=d, stat="ratio_absb_over_sd", value=float(abs(real_b[d]) / np.nanstd(v)) if np.nanstd(v) > 0 else np.nan))

    # C2 split-half by exposure parity within date
    half = np.zeros(len(prim), dtype=int)
    for d, idx in prim.groupby("date", sort=False).groups.items():
        exps_sorted = sorted(prim.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[prim.index.get_indexer(idx)] = prim.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    for h in (0, 1):
        m = half == h
        for d in dates:
            sel = m & (date_arr == d)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=f"C2_half{h}", date=d, stat="b_lnfwhm", value=b))
            controls.append(dict(control=f"C2_half{h}", date=d, stat="se_lnfwhm", value=se))
            controls.append(dict(control=f"C2_half{h}", date=d, stat="n", value=float(n)))

    # C3 spatial demeaning
    dm3 = demean(prim, ["mag", "lnfwhm"], ["date", "det", "exp", "bx", "by"])
    for d in dates:
        sel = date_arr == d
        b, se, n = slope_se(dm3["mag"][sel], dm3["lnfwhm"][sel])
        controls.append(dict(control="C3_spatial_demean", date=d, stat="b_lnfwhm", value=b))
        controls.append(dict(control="C3_spatial_demean", date=d, stat="se_lnfwhm", value=se))

    # C4 subranges
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (prim["mag"].to_numpy(dtype=float) >= lo) & (prim["mag"].to_numpy(dtype=float) < hi)
        for d in dates:
            sel = m & (date_arr == d)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=label, date=d, stat="b_lnfwhm", value=b))
            controls.append(dict(control=label, date=d, stat="se_lnfwhm", value=se))
            controls.append(dict(control=label, date=d, stat="n", value=float(n)))
    pd.DataFrame([r for r in controls if r["control"].startswith("C4")]).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C5 planted
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(dtype=float) * np.exp(-0.020 * (pl["mag"].to_numpy(dtype=float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(dtype=float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(dtype=float) + 0.010 * (pl["mag"].to_numpy(dtype=float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], keyscell)
    for d in dates:
        sel = date_arr == d
        bp, _, _ = slope_se(dmp["mag"][sel], dmp["lnfwhm"][sel])
        be, _, _ = slope_se(dmp["mag"][sel], dmp["ellipticity"][sel])
        breal, _, _ = slope_se(dm["mag"][sel], dm["ellipticity"][sel])
        controls.append(dict(control="C5_planted", date=d, stat="recovery_b_lnfwhm_minus_real", value=float(bp - real_b[d])))
        controls.append(dict(control="C5_planted", date=d, stat="recovery_b_ellipticity_minus_real", value=float(be - breal)))

    # C6 seeing interaction
    dm6 = demean(prim, ["mag", "lnfwhm"], ["date", "det", "exp"])
    erows = []
    for (d, exp), g in prim.groupby(["date", "exp"], sort=True):
        ii = g.index.to_numpy()
        b, se, n = slope_se(dm6["mag"][ii], dm6["lnfwhm"][ii])
        faint = g[(g["mag"] >= 20.0) & (g["mag"] <= 21.0)]
        erows.append(dict(date=d, exp=exp, b_lnfwhm=b, se=se, n=n,
                          faint_med_fwhm=float(faint["fwhm"].median()) if len(faint) else np.nan,
                          n_faint=int(len(faint))))
    edf = pd.DataFrame(erows)
    edf.to_csv(f"{WORK}/per_exposure_slopes.csv", index=False)
    for d, g in edf.groupby("date"):
        gg = g.dropna(subset=["b_lnfwhm", "faint_med_fwhm"])
        if len(gg) >= 8:
            pr = stats.pearsonr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            sr = stats.spearmanr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            controls.append(dict(control="C6_seeing", date=d, stat="pearson_r_b_vs_faintfwhm", value=float(pr[0])))
            controls.append(dict(control="C6_seeing", date=d, stat="pearson_p", value=float(pr[1])))
            controls.append(dict(control="C6_seeing", date=d, stat="spearman_r", value=float(sr[0])))
            controls.append(dict(control="C6_seeing", date=d, stat="n_exp", value=float(len(gg))))
        else:
            controls.append(dict(control="C6_seeing", date=d, stat="pearson_r_b_vs_faintfwhm", value=np.nan))
            controls.append(dict(control="C6_seeing", date=d, stat="n_exp", value=float(len(gg))))

    # C8 radial / isolation crowding splits (detector-exposure demeaned arrays)
    r_arr = prim["r_arcsec"].to_numpy(dtype=float)
    nn_arr = prim["nn_distance"].to_numpy(dtype=float)
    crowd_defs = [
        ("r_core60", (r_arr >= 0) & (r_arr < 60)),
        ("r_inner60_180", (r_arr >= 60) & (r_arr < 180)),
        ("r_mid180_540", (r_arr >= 180) & (r_arr < 540)),
        ("r_outer540p", r_arr >= 540),
        ("r_ge180", r_arr >= 180),
        ("nn_1_2", (nn_arr > 1.0) & (nn_arr <= 2.0)),
        ("nn_2_3", (nn_arr > 2.0) & (nn_arr <= 3.0)),
        ("nn_3_5", (nn_arr > 3.0) & (nn_arr <= 5.0)),
        ("nn_gt5", nn_arr > 5.0),
        ("isolated_nn_gt3", nn_arr > 3.0),
        ("isolated_and_rge180", (nn_arr > 3.0) & (r_arr >= 180)),
        ("core_and_nnle2", (r_arr < 180) & (nn_arr <= 2.0)),
    ]
    crows = []
    for label, m in crowd_defs:
        for d in dates:
            sel = m & (date_arr == d)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            b2, se2, _ = slope_se(dm["mag"][sel], dm["lnsemi"][sel])
            crows.append(dict(split=label, date=d, n=int(n), b_lnfwhm=b, se_lnfwhm=se, b_lnsemi=b2, se_lnsemi=se2))
            if label in ("isolated_nn_gt3", "r_ge180"):
                controls.append(dict(control=f"C8_{label}", date=d, stat="b_lnfwhm", value=b))
    cdf_crowd = pd.DataFrame(crows)
    cdf_crowd.to_csv(f"{WORK}/radial_isolation.csv", index=False)

    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)

    # Detection rule (frozen, per date)
    det_rows = []
    def get(control, stat, d):
        s = cdf[(cdf["control"] == control) & (cdf["stat"] == stat) & (cdf["date"] == d)]["value"]
        return float(s.iloc[0]) if len(s) else np.nan
    for d in dates:
        b = real_b[d]
        sd = get("C1_scramble", "scramble_sd_b_lnfwhm", d)
        p99 = get("C1_scramble", "scramble_absb_p99", d)
        b3 = get("C3_spatial_demean", "b_lnfwhm", d)
        h0 = get("C2_half0", "b_lnfwhm", d); h1 = get("C2_half1", "b_lnfwhm", d)
        biso = float(cdf_crowd[(cdf_crowd["split"] == "isolated_nn_gt3") & (cdf_crowd["date"] == d)]["b_lnfwhm"].iloc[0])
        bout = float(cdf_crowd[(cdf_crowd["split"] == "r_ge180") & (cdf_crowd["date"] == d)]["b_lnfwhm"].iloc[0])
        ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > p99)
        ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
        ok2 = (h0 < 0) and (h1 < 0)
        ok8 = (biso < 0) and (bout < 0)
        det_rows.append(dict(date=d, b_lnfwhm=b, scramble_sd=sd, scramble_p99=p99,
                             b_spatial=b3, b_half0=h0, b_half1=h1, b_isolated=biso, b_rge180=bout,
                             pass_scramble=bool(ok1), pass_spatial=bool(ok3), pass_halves=bool(ok2),
                             pass_crowding=bool(ok8), BF_SIGNAL=bool(ok1 and ok3 and ok2 and ok8)))
    detdf = pd.DataFrame(det_rows)
    detdf.to_csv(f"{WORK}/detection.csv", index=False)

    lines = []
    lines.append(f"primary rows: {len(prim)} secondary rows: {len(sec)} slim rows: {len(df)}")
    for d, g in sorted(prim.groupby("date")):
        lines.append(f"date {d}: n={len(g)} n_exp={g['exp'].nunique()} mag_med={g['mag'].median():.2f} r_med={g['r_arcsec'].median():.1f} nn_med={g['nn_distance'].median():.2f}")
    lines.append("")
    lines.append("pooled primary slopes (b_lnfwhm per mag):")
    for r in pool2.itertuples():
        lines.append(f" date {r.date}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} | "
                     f"b_lnsemi={r.b_lnsemi:+.5f} b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} "
                     f"b_lnaper01ratio={r.b_lnaper01ratio:+.5f} detmed_b_lnfwhm={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes A (mag17-18 minus mag20-21 median rel ln):")
    for r in pd.DataFrame(amps).itertuples():
        lines.append(f" date {r.date}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("crowding splits C8 (b_lnfwhm per mag, detector-exposure demeaned):")
    for r in cdf_crowd.itertuples():
        lines.append(f" {r.split} date {r.date}: n={r.n} b={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f}")
    lines.append("")
    lines.append("detection (frozen rule, per date):")
    for r in detdf.itertuples():
        lines.append(f" date {r.date}: BF_SIGNAL={r.BF_SIGNAL} b={r.b_lnfwhm:+.5f} sd={r.scramble_sd:.5f} p99={r.scramble_p99:.5f} b_spatial={r.b_spatial:+.5f} halves={r.b_half0:+.5f}/{r.b_half1:+.5f} b_iso={r.b_isolated:+.5f} b_rge180={r.b_rge180:+.5f}")
    lines.append(f"BF_SIGNAL dates: {int(detdf['BF_SIGNAL'].sum()) if 'BF_SIGNAL' in detdf else 0} of {len(detdf)}")
    flags = prim["image_flags"].to_numpy(dtype=np.int64)
    bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
    lines.append("image_flags bits >0.5% of primary: " + (", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none"))
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    lines.append("load log:"); lines.extend(log)
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    prim[["date", "det", "exp", "mag", "x_psf", "y_psf", "fwhm", "r_arcsec", "nn_distance"]].to_csv(f"{WORK}/primary_rows_head.csv", index=False)
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
