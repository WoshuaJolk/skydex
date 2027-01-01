#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, LMC 1018+1006 (frozen RULES.md
2026-12-14). Estimators/controls/gate copied from muse_bfdeepfields
03_measure.py; groups are (prog, filt-group) with 1018 filt=F146E1/F146E2.
Reads our own slim in work/muse_lmcbf/cat_slim (built by 02)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

WORK = "work/muse_lmcbf"
SLIM = f"{WORK}/cat_slim"
WANT = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "sharpness", "nn_distance", "is_extended", "aper01_flux",
        "image_flags", "warning_flags", "psf_flags", "prog", "filt", "exp", "det", "seg"]
OBS = ["lnfwhm", "lnsemi", "lnseminor", "sharpness", "ellipticity",
       "lnaper01ratio", "e1p", "e2p"]
F32 = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
       "orientation_sky", "orientation_pix", "semimajor", "semiminor",
       "fwhm", "sharpness", "nn_distance", "aper01_flux"]


def load():
    files = sorted(glob.glob(os.path.join(SLIM, "*.parquet")))
    if not files:
        raise SystemExit("STOP: no slim files; run 02_build_slim.py first")
    names0 = pq.read_table(files[0]).column_names
    cols = [c for c in WANT if c in names0]
    missing = [c for c in WANT if c not in names0]
    frames, log = [], []
    nrow = 0
    for f in files:
        t = pq.read_table(f, columns=cols)
        nrow += t.num_rows
        df = t.to_pandas()
        if len(df):
            frames.append(df)
    log.append(f"slim files={len(files)} rows={nrow} cols={cols} missing_wanted={missing}")
    out = pd.concat(frames, ignore_index=True)
    for c in ("sharpness", "aper01_flux", "warning_flags", "orientation_pix", "orientation_sky",
              "image_flags", "psf_flags"):
        if c not in out.columns:
            out[c] = np.nan
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["seg"] = out["seg"].astype(str)
    out["det"] = out["det"].astype(int)
    out["exp"] = out["exp"].astype(str)
    flux = out["psf_flux"].to_numpy(dtype=float)
    err = out["psf_flux_err"].to_numpy(dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        sn = flux / err
    out["mag"] = mag
    out["sn"] = sn
    # prefilter to the secondary superset (primary is a tighter mask on this);
    # identical rows, far less memory in the crowded LMC catalogues
    sec_mask = ((mag >= 17.0) & (mag <= 21.5) & (sn > 20)
                & (out["nn_distance"].to_numpy(dtype=float) > 1.0)
                & (~out["is_extended"].fillna(True).to_numpy(dtype=bool))
                & (out["x_psf"].to_numpy(dtype=float) >= 20) & (out["x_psf"].to_numpy(dtype=float) <= 4060)
                & (out["y_psf"].to_numpy(dtype=float) >= 20) & (out["y_psf"].to_numpy(dtype=float) <= 4060)
                & np.isfinite(out["fwhm"].to_numpy(dtype=float)) & (out["fwhm"].to_numpy(dtype=float) > 0)
                & np.isfinite(out["semimajor"].to_numpy(dtype=float)) & (out["semimajor"].to_numpy(dtype=float) > 0)
                & np.isfinite(out["semiminor"].to_numpy(dtype=float)) & (out["semiminor"].to_numpy(dtype=float) > 0))
    out = out.loc[sec_mask].reset_index(drop=True)
    log.append(f"after secondary-superset prefilter rows={len(out)}")
    for c in F32:
        if c in out.columns:
            out[c] = out[c].to_numpy(dtype=np.float32)
    fw = out["fwhm"].to_numpy(dtype=float)
    out["lnfwhm"] = np.log(fw)
    out["lnsemi"] = np.log(out["semimajor"].to_numpy(dtype=float))
    out["lnseminor"] = np.log(out["semiminor"].to_numpy(dtype=float))
    with np.errstate(divide="ignore", invalid="ignore"):
        out["lnaper01ratio"] = np.log(out["aper01_flux"].to_numpy(dtype=float) / np.where(flux[sec_mask] > 0, flux[sec_mask], np.nan)) \
            if "aper01_flux" in cols else np.nan
    ph = np.deg2rad(out["orientation_pix"].to_numpy(dtype=float))
    el = out["ellipticity"].to_numpy(dtype=float)
    out["e1p"] = el * np.cos(2 * ph)
    out["e2p"] = el * np.sin(2 * ph)
    if "sharpness" not in cols:
        out["sharpness"] = np.nan
    out["bx"] = np.clip((out["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    out["by"] = np.clip((out["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    return out, log, cols


def primary_mask(df, snmin=50, magmax=21.0):
    return ((df["mag"].to_numpy(dtype=float) >= 17.0) & (df["mag"].to_numpy(dtype=float) <= magmax)
            & (df["sn"].to_numpy(dtype=float) > snmin))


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
    tmp = pd.DataFrame({k: df[k].to_numpy() for k in keys})
    tmp["_i"] = np.arange(len(df))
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
    df, log, cols_present = load()
    sec = df.copy()
    prim = df[primary_mask(df)].copy().reset_index(drop=True)
    sec = sec.reset_index(drop=True)
    keyscell = ["prog", "filt", "det", "exp"]
    dm = demean(prim, ["mag"] + OBS, keyscell)

    perdet = pooled_slopes(prim, dm, ["prog", "filt", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)
    pool = pooled_slopes(prim, dm, ["prog", "filt"])
    dms = demean(sec, ["mag"] + OBS, keyscell)
    pools = pooled_slopes(sec, dms, ["prog", "filt"])
    pools.insert(0, "sample", "secondary_Sn20_mag21.5")
    pool.insert(0, "sample", "primary_Sn50_mag21")
    extra = []
    for (prog, filt), g in perdet.groupby(["prog", "filt"]):
        r = dict(prog=prog, filt=filt)
        for ob in OBS:
            v = g[f"b_{ob}"].to_numpy(dtype=float)
            r[f"detmed_b_{ob}"] = float(np.nanmedian(v))
            r[f"detq25_b_{ob}"] = float(np.nanpercentile(v, 25))
            r[f"detq75_b_{ob}"] = float(np.nanpercentile(v, 75))
            r[f"detnegfrac_b_{ob}"] = float(np.mean(v < 0))
        extra.append(r)
    extra = pd.DataFrame(extra)
    pool2 = pool.merge(extra, on=["prog", "filt"], how="left")
    pooled_all = pd.concat([pool2, pools], ignore_index=True)
    pooled_all.to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    rel = prim["lnfwhm"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnfwhm"].transform("median").to_numpy(dtype=float)
    rels = prim["lnsemi"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnsemi"].transform("median").to_numpy(dtype=float)
    prim2 = prim.copy(); prim2["rel_lnfwhm"] = rel; prim2["rel_lnsemi"] = rels
    prim2["magbin"] = np.clip(((prim2["mag"].to_numpy(dtype=float) - 17.0) // 1.0).astype(int), 0, 3)
    amp = prim2.groupby(["prog", "filt", "magbin"]).agg(
        n=("rel_lnfwhm", "size"), med_rel_lnfwhm=("rel_lnfwhm", "median"),
        med_rel_lnsemi=("rel_lnsemi", "median")).reset_index()
    amp.to_csv(f"{WORK}/amplitudes_bins.csv", index=False)
    amps = []
    for (prog, filt), g in amp.groupby(["prog", "filt"]):
        d = {int(r.magbin): r for r in g.itertuples()}
        if 0 in d and 3 in d:
            amps.append(dict(prog=prog, filt=filt,
                             A_lnfwhm=float(d[0].med_rel_lnfwhm - d[3].med_rel_lnfwhm),
                             A_lnsemi=float(d[0].med_rel_lnsemi - d[3].med_rel_lnsemi),
                             n_bright=int(d[0].n), n_faint=int(d[3].n)))
    amp_df = pd.DataFrame(amps)
    amp_df.to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []
    groups_sorted = sorted(set(zip(prim["prog"].tolist(), prim["filt"].tolist())))

    # C1 scramble
    cell = (prim["prog"].astype(str) + "|" + prim["filt"].astype(str) + "|" +
            prim["det"].astype(str) + "|" + prim["exp"].astype(str)).to_numpy()
    cells = {}
    for i, c in enumerate(cell):
        cells.setdefault(c, []).append(i)
    cell_idx = [np.asarray(v) for v in cells.values()]
    pf = (prim["prog"].astype(str) + "|" + prim["filt"].astype(str)).to_numpy()
    pf_keys = sorted(set(pf.tolist()))
    pf_idx = {k: np.where(pf == k)[0] for k in pf_keys}
    xdm = dm["mag"]; ydm = dm["lnfwhm"]
    den = {k: float(np.sum(xdm[ii] ** 2)) for k, ii in pf_idx.items()}
    real_b = {k: float(np.sum(xdm[ii] * ydm[ii]) / den[k]) for k, ii in pf_idx.items()}
    scr = {k: [] for k in pf_keys}
    for s in range(4000, 4200):
        rng = np.random.default_rng(s)
        xp = xdm.copy()
        for ii in cell_idx:
            if len(ii) > 1:
                xp[ii] = xdm[ii][rng.permutation(len(ii))]
        for k, ii in pf_idx.items():
            scr[k].append(float(np.sum(xp[ii] * ydm[ii]) / den[k]) if den[k] > 0 else np.nan)
    for k in pf_keys:
        prog, filt = k.split("|")
        v = np.asarray(scr[k], dtype=float)
        controls.append(dict(control="C1_scramble", prog=prog, filt=filt, stat="scramble_sd_b_lnfwhm", value=float(np.nanstd(v))))
        controls.append(dict(control="C1_scramble", prog=prog, filt=filt, stat="scramble_absb_p99", value=float(np.nanpercentile(np.abs(v), 99))))
        controls.append(dict(control="C1_scramble", prog=prog, filt=filt, stat="scramble_absb_p999", value=float(np.nanpercentile(np.abs(v), 99.9))))
        controls.append(dict(control="C1_real", prog=prog, filt=filt, stat="pooled_b_lnfwhm", value=real_b[k]))
        controls.append(dict(control="C1_real", prog=prog, filt=filt, stat="ratio_absb_over_sd", value=float(abs(real_b[k]) / np.nanstd(v)) if np.nanstd(v) > 0 else np.nan))

    # C2 split-half by exposure parity within group
    parity_map = {}
    for (prog, filt), g in prim.groupby(["prog", "filt"], sort=False):
        for i, e in enumerate(sorted(g["exp"].unique().tolist())):
            parity_map[(prog, filt, e)] = i % 2
    half = np.array([parity_map[(p, f, e)] for p, f, e in zip(prim["prog"], prim["filt"], prim["exp"])], dtype=int)
    prog_arr = prim["prog"].to_numpy(); filt_arr = prim["filt"].to_numpy()
    for h in (0, 1):
        m = half == h
        for (prog, filt) in groups_sorted:
            sel = m & (prog_arr == prog) & (filt_arr == filt)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=f"C2_half{h}", prog=prog, filt=filt, stat="b_lnfwhm", value=b))
            controls.append(dict(control=f"C2_half{h}", prog=prog, filt=filt, stat="se_lnfwhm", value=se))
            controls.append(dict(control=f"C2_half{h}", prog=prog, filt=filt, stat="n", value=float(n)))

    # C3 spatial demeaning
    dm3 = demean(prim, ["mag", "lnfwhm"], ["prog", "filt", "det", "exp", "bx", "by"])
    for (prog, filt) in groups_sorted:
        sel = (prog_arr == prog) & (filt_arr == filt)
        b, se, n = slope_se(dm3["mag"][sel], dm3["lnfwhm"][sel])
        controls.append(dict(control="C3_spatial_demean", prog=prog, filt=filt, stat="b_lnfwhm", value=b))
        controls.append(dict(control="C3_spatial_demean", prog=prog, filt=filt, stat="se_lnfwhm", value=se))

    # C4 subranges (primary demeaning kept, slope restricted by mag; bfdeepfields rule)
    mag_arr = prim["mag"].to_numpy(dtype=float)
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (mag_arr >= lo) & (mag_arr < hi)
        for (prog, filt) in groups_sorted:
            sel = m & (prog_arr == prog) & (filt_arr == filt)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=label, prog=prog, filt=filt, stat="b_lnfwhm", value=b))
            controls.append(dict(control=label, prog=prog, filt=filt, stat="se_lnfwhm", value=se))
            controls.append(dict(control=label, prog=prog, filt=filt, stat="n", value=float(n)))
    pd.DataFrame([r for r in controls if r["control"].startswith("C4")]).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C7 aperture ratio (pooled values; NOT_MEASURED if column absent)
    for r in pool2.itertuples():
        controls.append(dict(control="C7_aper01ratio", prog=r.prog, filt=r.filt, stat="b_lnaper01ratio",
                             value=float(r.b_lnaper01ratio) if np.isfinite(r.b_lnaper01ratio) else np.nan))

    # C8 segment consistency (1006): pooled b per (filt, seg); 1018 epochs are the groups themselves
    seg_arr = prim["seg"].astype(str).to_numpy()
    c8rows = []
    for (prog, filt) in groups_sorted:
        if prog != "1006":
            continue
        for sg in sorted(set(seg_arr[(prog_arr == prog) & (filt_arr == filt)].tolist())):
            sel = (prog_arr == prog) & (filt_arr == filt) & (seg_arr == sg)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            c8rows.append(dict(prog=prog, filt=filt, seg=sg, b_lnfwhm=b, se=se, n=n))
            controls.append(dict(control="C8_segment", prog=prog, filt=filt, stat=f"b_lnfwhm_seg{sg}", value=b))
            controls.append(dict(control="C8_segment", prog=prog, filt=filt, stat=f"se_lnfwhm_seg{sg}", value=se))
            controls.append(dict(control="C8_segment", prog=prog, filt=filt, stat=f"n_seg{sg}", value=float(n)))
    pd.DataFrame(c8rows).to_csv(f"{WORK}/segment_slopes.csv", index=False)
    # 1018 epoch difference row (descriptive)
    e1 = real_b.get("1018|F146E1", np.nan); e2 = real_b.get("1018|F146E2", np.nan)
    controls.append(dict(control="C8_epoch", prog="1018", filt="F146E2minusE1", stat="b_lnfwhm_diff_E2minusE1", value=float(e2 - e1)))

    # C5 planted
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(dtype=float) * np.exp(-0.020 * (pl["mag"].to_numpy(dtype=float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(dtype=float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(dtype=float) + 0.010 * (pl["mag"].to_numpy(dtype=float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], keyscell)
    for (prog, filt) in groups_sorted:
        sel = (prog_arr == prog) & (filt_arr == filt)
        bp, _, _ = slope_se(dmp["mag"][sel], dmp["lnfwhm"][sel])
        be, _, _ = slope_se(dmp["mag"][sel], dmp["ellipticity"][sel])
        rb = real_b[f"{prog}|{filt}"]
        breal, _, _ = slope_se(dm["mag"][sel], dm["ellipticity"][sel])
        controls.append(dict(control="C5_planted", prog=prog, filt=filt, stat="recovery_b_lnfwhm_minus_real", value=float(bp - rb)))
        controls.append(dict(control="C5_planted", prog=prog, filt=filt, stat="recovery_b_ellipticity_minus_real", value=float(be - breal)))

    # C6 seeing interaction
    erows = []
    for (prog, filt, exp), g in prim.groupby(["prog", "filt", "exp"], sort=True):
        ii = np.where((prog_arr == prog) & (filt_arr == filt) & (prim["exp"].to_numpy() == exp))[0]
        b, se, n = slope_se(dm["mag"][ii], dm["lnfwhm"][ii])
        faint = g[(g["mag"].to_numpy(dtype=float) >= 20.0) & (g["mag"].to_numpy(dtype=float) <= 21.0)]
        erows.append(dict(prog=prog, filt=filt, exp=exp, b_lnfwhm=b, se=se, n=n,
                          faint_med_fwhm=float(faint["fwhm"].median()) if len(faint) else np.nan,
                          n_faint=int(len(faint))))
    edf = pd.DataFrame(erows)
    edf.to_csv(f"{WORK}/per_exposure_slopes.csv", index=False)
    for (prog, filt), g in edf.groupby(["prog", "filt"]):
        gg = g.dropna(subset=["b_lnfwhm", "faint_med_fwhm"])
        if len(gg) >= 8:
            pr = stats.pearsonr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            sr = stats.spearmanr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="pearson_r_b_vs_faintfwhm", value=float(pr[0])))
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="pearson_p", value=float(pr[1])))
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="spearman_r", value=float(sr[0])))
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="n_exp", value=float(len(gg))))
        else:
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="pearson_r_b_vs_faintfwhm", value=np.nan))
            controls.append(dict(control="C6_seeing", prog=prog, filt=filt, stat="n_exp", value=float(len(gg))))
    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)

    # detection (frozen gate)
    det_rows = []
    piv = cdf.pivot_table(index=["prog", "filt"], columns=["control", "stat"], values="value", aggfunc="first")
    for r in pool.itertuples():
        prog, filt = r.prog, r.filt
        try:
            b = float(r.b_lnfwhm)
            sd = float(piv.loc[(prog, filt), ("C1_scramble", "scramble_sd_b_lnfwhm")])
            p99 = float(piv.loc[(prog, filt), ("C1_scramble", "scramble_absb_p99")])
            b3 = float(piv.loc[(prog, filt), ("C3_spatial_demean", "b_lnfwhm")])
            h0 = float(piv.loc[(prog, filt), ("C2_half0", "b_lnfwhm")])
            h1 = float(piv.loc[(prog, filt), ("C2_half1", "b_lnfwhm")])
            ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > p99)
            ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
            ok2 = (h0 < 0) and (h1 < 0)
            det_rows.append(dict(prog=prog, filt=filt, b_lnfwhm=b, scramble_sd=sd, scramble_p99=p99,
                                 b_spatial=b3, b_half0=h0, b_half1=h1,
                                 pass_scramble=bool(ok1), pass_spatial=bool(ok3), pass_halves=bool(ok2),
                                 BF_SIGNAL=bool(ok1 and ok3 and ok2)))
        except KeyError:
            det_rows.append(dict(prog=prog, filt=filt, b_lnfwhm=float(r.b_lnfwhm), BF_SIGNAL=False))
    detdf = pd.DataFrame(det_rows)
    detdf.to_csv(f"{WORK}/detection.csv", index=False)
    prim.head(20).to_csv(f"{WORK}/primary_rows_head.csv", index=False)

    # flag-bit fractions (primary)
    iflag = prim["image_flags"].to_numpy(dtype=np.int64) if "image_flags" in prim.columns else np.zeros(len(prim), dtype=np.int64)
    bit_lines = []
    for bit in range(32):
        frac = float(np.mean(((iflag >> bit) & 1) == 1)) if len(iflag) else np.nan
        if frac > 0.005:
            bit_lines.append(f"image_flags bit {bit}: {frac:.3f}")
    other_bad = float(np.mean(((iflag >> 30) & 1) == 1)) if len(iflag) else np.nan

    lines = []
    lines.append("load log:")
    lines += log
    lines.append(f"primary rows: {len(prim)} secondary rows: {len(sec)}")
    for (prog, filt), idx in sorted(prim.groupby(["prog", "filt"]).groups.items()):
        gg = prim.loc[idx]
        lines.append(f"{prog} {filt}: n={len(gg)} n_exp={gg['exp'].nunique()} mag_med={gg['mag'].median():.2f}")
    lines.append("")
    lines.append("pooled primary slopes (b_lnfwhm per mag):")
    for r in pool2.itertuples():
        lines.append(f" {r.prog} {r.filt}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} | "
                     f"b_lnsemi={r.b_lnsemi:+.5f} b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} "
                     f"b_lnaper01ratio={r.b_lnaper01ratio:+.5f} detmed_b_lnfwhm={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes A (mag17-18 minus mag20-21 median rel ln):")
    for r in amp_df.itertuples():
        lines.append(f" {r.prog} {r.filt}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("detection (frozen rule):")
    for r in detdf.itertuples():
        lines.append(f" {r.prog} {r.filt}: BF_SIGNAL={r.BF_SIGNAL} b={r.b_lnfwhm:+.5f} sd={getattr(r,'scramble_sd',np.nan):.5f} "
                     f"p99={getattr(r,'scramble_p99',np.nan):.5f} b_spatial={getattr(r,'b_spatial',np.nan):+.5f} "
                     f"halves={getattr(r,'b_half0',np.nan):+.5f}/{getattr(r,'b_half1',np.nan):+.5f}")
    nbf = int(detdf["BF_SIGNAL"].sum()) if "BF_SIGNAL" in detdf else 0
    lines.append(f"BF_SIGNAL groups: {nbf} of {len(detdf)}")
    lines.append("")
    lines.append("image_flags bits >0.5% of primary: " + (", ".join(bit_lines) if bit_lines else "(none)"))
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {other_bad:.4f}")
    lines.append(f"1018 epoch diff b(E2)-b(E1) = {e2-e1:+.5f} (C8 descriptive)")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(f"{WORK}/load_log.txt", "w") as fh:
        fh.write("\n".join(log) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
