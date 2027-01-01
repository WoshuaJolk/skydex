#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, program 1026 single exposure
(frozen RULES.md). Cell = detector (prog/filt/exp constant). Primary:
detector-demeaned slope of ln fwhm vs mag pooled and per detector;
controls C1 scramble (within detector), C2 random row split-half within
the exposure, C3 spatial (det,bx,by) demeaning, C4 subranges, C5 planted,
C6 seeing NOT_MEASURED (n_exp=1), C7 aperture ratio in observables.
Reads own slim (02_fetch). Run on kurn, gated."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_1026bf"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags",
        "mag", "prog", "exp", "filt", "det"]
OBS = ["lnfwhm", "lnsemi", "lnseminor", "sharpness", "ellipticity",
       "lnaper01ratio", "e1p", "e2p"]


def load():
    files = sorted(glob.glob(f"{WORK}/cat_slim/*.parquet"))
    frames = []
    for f in files:
        frames.append(pq.read_table(f, columns=COLS).to_pandas())
    out = pd.concat(frames, ignore_index=True)
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["exp"] = out["exp"].astype(str)
    flux = out["psf_flux"].to_numpy(dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        out["mag_calc"] = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        out["sn"] = flux / out["psf_flux_err"].to_numpy(dtype=float)
    out["mag"] = out["mag_calc"]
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
    return out, f"files={len(files)} rows={len(out)}"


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
    return {c: df[c].to_numpy(dtype=float) - g[c].transform("mean").to_numpy(dtype=float) for c in cols}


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


def slopes_for(df, dm, keys):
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
    cell = ["det"]  # single exposure/filter: detector is the cell (RULES)
    dm = demean(prim, ["mag"] + OBS, cell)

    perdet = slopes_for(prim, dm, ["prog", "filt", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)
    pool = slopes_for(prim, dm, ["prog", "filt"])
    dms = demean(sec, ["mag"] + OBS, cell)
    pools = slopes_for(sec, dms, ["prog", "filt"])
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
    pool2 = pool.merge(pd.DataFrame(extra), on=["prog", "filt"], how="left")
    pd.concat([pool2, pools], ignore_index=True).to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    # amplitudes
    prim2 = prim.copy()
    prim2["rel_lnfwhm"] = prim["lnfwhm"].to_numpy(dtype=float) - prim.groupby(cell, sort=False)["lnfwhm"].transform("median").to_numpy(dtype=float)
    prim2["rel_lnsemi"] = prim["lnsemi"].to_numpy(dtype=float) - prim.groupby(cell, sort=False)["lnsemi"].transform("median").to_numpy(dtype=float)
    prim2["magbin"] = np.clip(((prim2["mag"] - 17.0) // 1.0).astype(int), 0, 3)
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
    pd.DataFrame(amps).to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []
    xdm, ydm = dm["mag"], dm["lnfwhm"]
    den = float(np.sum(xdm ** 2))
    real_b = float(np.sum(xdm * ydm) / den) if den > 0 else np.nan
    det_idx = [np.where(prim["det"].to_numpy() == d)[0] for d in sorted(prim["det"].unique())]
    scr = []
    for s in range(4000, 4200):
        rng = np.random.default_rng(s)
        xp = xdm.copy()
        for ii in det_idx:
            if len(ii) > 1:
                xp[ii] = xdm[ii][rng.permutation(len(ii))]
        scr.append(float(np.sum(xp * ydm) / den) if den > 0 else np.nan)
    scr = np.asarray(scr)
    for stat, val in (("scramble_sd_b_lnfwhm", float(np.nanstd(scr))),
                      ("scramble_absb_p99", float(np.nanpercentile(np.abs(scr), 99))),
                      ("scramble_absb_p999", float(np.nanpercentile(np.abs(scr), 99.9)))):
        controls.append(dict(control="C1_scramble", prog="1026", filt="F146", stat=stat, value=val))
    controls.append(dict(control="C1_real", prog="1026", filt="F146", stat="pooled_b_lnfwhm", value=real_b))
    sd = float(np.nanstd(scr))
    controls.append(dict(control="C1_real", prog="1026", filt="F146", stat="ratio_absb_over_sd",
                         value=float(abs(real_b) / sd) if sd > 0 else np.nan))

    # C2 random row split-half within the single exposure (seed frozen; NOT an exposure split)
    rng = np.random.default_rng(20261214)
    half = rng.integers(0, 2, size=len(prim))
    for h in (0, 1):
        m = half == h
        b, se, n = slope_se(xdm[m], ydm[m])
        controls.append(dict(control=f"C2_half{h}", prog="1026", filt="F146", stat="b_lnfwhm", value=b))
        controls.append(dict(control=f"C2_half{h}", prog="1026", filt="F146", stat="se_lnfwhm", value=se))
        controls.append(dict(control=f"C2_half{h}", prog="1026", filt="F146", stat="n", value=float(n)))

    # C3 spatial demeaning by (det,bx,by)
    dm3 = demean(prim, ["mag", "lnfwhm"], ["det", "bx", "by"])
    b3, se3, _ = slope_se(dm3["mag"], dm3["lnfwhm"])
    controls.append(dict(control="C3_spatial_demean", prog="1026", filt="F146", stat="b_lnfwhm", value=b3))
    controls.append(dict(control="C3_spatial_demean", prog="1026", filt="F146", stat="se_lnfwhm", value=se3))

    # C4 subranges
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (prim["mag"].to_numpy(dtype=float) >= lo) & (prim["mag"].to_numpy(dtype=float) < hi)
        b, se, n = slope_se(xdm[m], ydm[m])
        controls.append(dict(control=label, prog="1026", filt="F146", stat="b_lnfwhm", value=b))
        controls.append(dict(control=label, prog="1026", filt="F146", stat="se_lnfwhm", value=se))
        controls.append(dict(control=label, prog="1026", filt="F146", stat="n", value=float(n)))
    pd.DataFrame([r for r in controls if r["control"].startswith("C4")]).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C5 planted
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(dtype=float) * np.exp(-0.020 * (pl["mag"].to_numpy(dtype=float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(dtype=float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(dtype=float) + 0.010 * (pl["mag"].to_numpy(dtype=float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], cell)
    bp, _, _ = slope_se(dmp["mag"], dmp["lnfwhm"])
    be, _, _ = slope_se(dmp["mag"], dmp["ellipticity"])
    breal, _, _ = slope_se(xdm, dm["ellipticity"])
    controls.append(dict(control="C5_planted", prog="1026", filt="F146", stat="recovery_b_lnfwhm_minus_real", value=float(bp - real_b)))
    controls.append(dict(control="C5_planted", prog="1026", filt="F146", stat="recovery_b_ellipticity_minus_real", value=float(be - breal)))

    # C6 seeing interaction: NOT_MEASURED, n_exp=1 (single exposure; stated in RULES)
    controls.append(dict(control="C6_seeing", prog="1026", filt="F146", stat="pearson_r_b_vs_faintfwhm", value=np.nan))
    controls.append(dict(control="C6_seeing", prog="1026", filt="F146", stat="n_exp", value=1.0))

    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)
    pd.DataFrame([dict(prog="1026", filt="F146", exp=prim["exp"].iloc[0] if len(prim) else "",
                       b_lnfwhm=real_b, se=np.nan, n=len(prim), n_exp_total=1)]).to_csv(
        f"{WORK}/per_exposure_slopes.csv", index=False)

    def get(c, s):
        d = cdf[(cdf["control"] == c) & (cdf["stat"] == s)]
        return float(d["value"].iloc[0]) if len(d) else np.nan
    b = real_b
    ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > float(np.nanpercentile(np.abs(scr), 99)))
    ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
    h0, h1 = get("C2_half0", "b_lnfwhm"), get("C2_half1", "b_lnfwhm")
    ok2 = (h0 < 0) and (h1 < 0)
    detdf = pd.DataFrame([dict(prog="1026", filt="F146", b_lnfwhm=b, scramble_sd=sd,
                               scramble_p99=float(np.nanpercentile(np.abs(scr), 99)),
                               b_spatial=b3, b_half0=h0, b_half1=h1,
                               pass_scramble=bool(ok1), pass_spatial=bool(ok3), pass_halves=bool(ok2),
                               BF_SIGNAL=bool(ok1 and ok3 and ok2))])
    detdf.to_csv(f"{WORK}/detection.csv", index=False)

    lines = [f"primary rows: {len(prim)} secondary rows: {len(sec)}", log, ""]
    lines.append("pooled primary slopes (b_lnfwhm per mag):")
    for r in pool2.itertuples():
        lines.append(f" {r.prog} {r.filt}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} | "
                     f"b_lnsemi={r.b_lnsemi:+.5f} b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} "
                     f"b_lnaper01ratio={r.b_lnaper01ratio:+.5f} detmed_b_lnfwhm={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes A (mag17-18 minus mag20-21 median rel ln):")
    for r in pd.DataFrame(amps).itertuples():
        lines.append(f" {r.prog} {r.filt}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("detection (frozen rule):")
    for r in detdf.itertuples():
        lines.append(f" {r.prog} {r.filt}: BF_SIGNAL={r.BF_SIGNAL} b={r.b_lnfwhm:+.5f} sd={r.scramble_sd:.5f} p99={r.scramble_p99:.5f} b_spatial={r.b_spatial:+.5f} halves={r.b_half0:+.5f}/{r.b_half1:+.5f}")
    lines.append(f"BF_SIGNAL groups: {int(detdf['BF_SIGNAL'].sum())} of {len(detdf)}")
    # per-detector primary counts + flag fractions
    cnt = prim.groupby("det").size()
    lines.append("primary rows per detector: " + ", ".join(f"{int(k)}:{int(v)}" for k, v in cnt.items()))
    if len(prim):
        flags = prim["image_flags"].to_numpy(dtype=np.int64)
        bitfrac = [(bb, float(np.mean((flags >> bb) & 1))) for bb in range(32)]
        lines.append("image_flags bits >0.5% of primary: " + (", ".join(f"b{bb}={v:.3f}" for bb, v in bitfrac if v > 0.005) or "none"))
        lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
