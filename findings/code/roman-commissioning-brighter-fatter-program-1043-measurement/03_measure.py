#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, program 1043 (frozen
RULES.md 2026-12-14; method mirrored from muse_bfdeepfields/kepbf).
Primary: exposure-demeaned slope of ln fwhm vs mag per (prog,filt,det) and
pooled per (prog,filt); controls C1 scramble, C2 halves, C3 spatial demean,
C4 subranges, C5 planted, C6 seeing, C7 aperture ratio. Reads our own
stride-subset slim from 02_build1043.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

WORK = "work/muse_1043bf"
SOURCES = [("1043", f"{WORK}/cat_slim1043")]
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags",
        "mag", "prog", "exp", "filt", "det", "epoch"]
OBS = ["lnfwhm", "lnsemi", "lnseminor", "sharpness", "ellipticity",
       "lnaper01ratio", "e1p", "e2p"]


def load():
    frames, log = [], []
    for prog, d in SOURCES:
        files = sorted(glob.glob(os.path.join(d, "*.parquet")))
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
        log.append(f"{prog}: files={len(files)} rows={nrow}")
    out = pd.concat(frames, ignore_index=True)
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["epoch"] = out["epoch"].astype(str)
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
    """dm: dict of demeaned arrays aligned with df rows. Returns per-key slopes for all OBS."""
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
    keyscell = ["prog", "filt", "det", "exp"]
    dm = demean(prim, ["mag"] + OBS, keyscell)

    # Per-detector (all observables) and pooled per (prog,filt), primary + secondary
    perdet = pooled_slopes(prim, dm, ["epoch", "prog", "filt", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)
    pool = pooled_slopes(prim, dm, ["epoch", "prog", "filt"])
    dms = demean(sec, ["mag"] + OBS, keyscell)
    pools = pooled_slopes(sec, dms, ["epoch", "prog", "filt"])
    pools.insert(0, "sample", "secondary_Sn20_mag21.5")
    pool.insert(0, "sample", "primary_Sn50_mag21")
    pooled_all = pd.concat([pool, pools], ignore_index=True)
    # per-detector median/IQR for primary pooled groups
    extra = []
    for (epoch, prog, filt), g in perdet.groupby(["epoch", "prog", "filt"]):
        r = dict(epoch=epoch, prog=prog, filt=filt)
        for ob in OBS:
            v = g[f"b_{ob}"].to_numpy(dtype=float)
            r[f"detmed_b_{ob}"] = float(np.nanmedian(v))
            r[f"detq25_b_{ob}"] = float(np.nanpercentile(v, 25))
            r[f"detq75_b_{ob}"] = float(np.nanpercentile(v, 75))
            r[f"detnegfrac_b_{ob}"] = float(np.mean(v < 0))
        extra.append(r)
    extra = pd.DataFrame(extra)
    pool2 = pool.merge(extra, on=["epoch", "prog", "filt"], how="left")
    poolf = pooled_slopes(prim, dm, ["prog", "filt"])
    poolf.insert(0, "sample", "primary_filt_all_epochs")
    poolf["epoch"] = "ALL"
    poolf = poolf[["sample", "epoch"] + [c for c in poolf.columns if c not in ("sample", "epoch")]]
    pool2["epoch"] = pool2["epoch"] if "epoch" in pool2 else pool["epoch"]
    pools["epoch"] = pools["epoch"] if "epoch" in pools else pool["epoch"]
    pooled_all = pd.concat([pool2, pools, poolf], ignore_index=True)
    pooled_all.to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    # Amplitudes: mag-bin medians of ln fwhm relative to (det,exp) median
    rel = prim["lnfwhm"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnfwhm"].transform("median").to_numpy(dtype=float)
    rels = prim["lnsemi"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnsemi"].transform("median").to_numpy(dtype=float)
    # NOTE: groupby transform on aligned (reset) index is fine
    prim2 = prim.copy(); prim2["rel_lnfwhm"] = rel; prim2["rel_lnsemi"] = rels
    prim2["magbin"] = np.clip(((prim2["mag"] - 17.0) // 1.0).astype(int), 0, 3)
    amp = prim2.groupby(["epoch", "prog", "filt", "magbin"]).agg(
        n=("rel_lnfwhm", "size"), med_rel_lnfwhm=("rel_lnfwhm", "median"),
        med_rel_lnsemi=("rel_lnsemi", "median")).reset_index()
    amp.to_csv(f"{WORK}/amplitudes_bins.csv", index=False)
    amps = []
    for (epoch, prog, filt), g in amp.groupby(["epoch", "prog", "filt"]):
        d = {int(r.magbin): r for r in g.itertuples()}
        if 0 in d and 3 in d:
            amps.append(dict(epoch=epoch, prog=prog, filt=filt,
                             A_lnfwhm=float(d[0].med_rel_lnfwhm - d[3].med_rel_lnfwhm),
                             A_lnsemi=float(d[0].med_rel_lnsemi - d[3].med_rel_lnsemi),
                             n_bright=int(d[0].n), n_faint=int(d[3].n)))
    pd.DataFrame(amps).to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []

    # C1 scramble: permute mag_dm within (prog,filt,det,exp), 200 seeds, pooled lnfwhm per (prog,filt)
    cell = (prim["prog"].astype(str) + "|" + prim["filt"].astype(str) + "|" +
            prim["det"].astype(str) + "|" + prim["exp"].astype(str)).to_numpy()
    cells = {}
    for i, c in enumerate(cell):
        cells.setdefault(c, []).append(i)
    cell_idx = [np.asarray(v) for v in cells.values()]
    pf = (prim["epoch"].astype(str) + "|" + prim["prog"].astype(str) + "|" + prim["filt"].astype(str)).to_numpy()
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
        epoch, prog, filt = k.split("|")
        v = np.asarray(scr[k], dtype=float)
        controls.append(dict(control="C1_scramble", epoch=epoch, prog=prog, filt=filt, stat="scramble_sd_b_lnfwhm", value=float(np.nanstd(v))))
        controls.append(dict(control="C1_scramble", epoch=epoch, prog=prog, filt=filt, stat="scramble_absb_p99", value=float(np.nanpercentile(np.abs(v), 99))))
        controls.append(dict(control="C1_scramble", epoch=epoch, prog=prog, filt=filt, stat="scramble_absb_p999", value=float(np.nanpercentile(np.abs(v), 99.9))))
        controls.append(dict(control="C1_real", epoch=epoch, prog=prog, filt=filt, stat="pooled_b_lnfwhm", value=real_b[k]))
        controls.append(dict(control="C1_real", epoch=epoch, prog=prog, filt=filt, stat="ratio_absb_over_sd", value=float(abs(real_b[k]) / np.nanstd(v)) if np.nanstd(v) > 0 else np.nan))

    # C2 split-half by exposure parity (sorted exp id within prog,filt)
    half = np.zeros(len(prim), dtype=int)
    for _, idx in prim.groupby(["epoch", "prog", "filt"], sort=False).groups.items():
        exps_sorted = sorted(prim.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[prim.index.get_indexer(idx)] = prim.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    prim["exp_half"] = half
    for h in (0, 1):
        m = half == h
        sub = prim[m].reset_index(drop=True)
        dmh = demean(sub, ["mag", "lnfwhm"], keyscell)
        ph = pooled_slopes(sub, {**dmh, **{o: dmh["lnfwhm"] for o in OBS if o != "lnfwhm"}}, ["prog", "filt"]) if False else None
        # direct pooled lnfwhm slope per half
        for (prog, filt), g in sub.groupby(["prog", "filt"]):
            ii = np.where(m)[0][g.index.to_numpy()] if False else None
        # simpler: use arrays aligned to prim via boolean mask on demeaned prim arrays (demeaning by cell unchanged by half split)
        for (epoch, prog, filt) in sorted(set(zip(prim["epoch"], prim["prog"], prim["filt"]))):
            sel = m & (prim["epoch"].to_numpy() == epoch) & (prim["prog"].to_numpy() == prog) & (prim["filt"].to_numpy() == filt)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=f"C2_half{h}", epoch=epoch, prog=prog, filt=filt, stat="b_lnfwhm", value=b))
            controls.append(dict(control=f"C2_half{h}", epoch=epoch, prog=prog, filt=filt, stat="se_lnfwhm", value=se))
            controls.append(dict(control=f"C2_half{h}", epoch=epoch, prog=prog, filt=filt, stat="n", value=float(n)))

    # C3 spatial demeaning (prog,filt,det,exp,bx,by)
    dm3 = demean(prim, ["mag", "lnfwhm"], ["prog", "filt", "det", "exp", "bx", "by"])
    for (epoch, prog, filt) in sorted(set(zip(prim["epoch"], prim["prog"], prim["filt"]))):
        sel = (prim["epoch"].to_numpy() == epoch) & (prim["prog"].to_numpy() == prog) & (prim["filt"].to_numpy() == filt)
        b, se, n = slope_se(dm3["mag"][sel], dm3["lnfwhm"][sel])
        controls.append(dict(control="C3_spatial_demean", epoch=epoch, prog=prog, filt=filt, stat="b_lnfwhm", value=b))
        controls.append(dict(control="C3_spatial_demean", epoch=epoch, prog=prog, filt=filt, stat="se_lnfwhm", value=se))

    # C4 subranges (demeaning recomputed on full primary cells is kept; slope restricted by mag)
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (prim["mag"].to_numpy(dtype=float) >= lo) & (prim["mag"].to_numpy(dtype=float) < hi)
        for (epoch, prog, filt) in sorted(set(zip(prim["epoch"], prim["prog"], prim["filt"]))):
            sel = m & (prim["epoch"].to_numpy() == epoch) & (prim["prog"].to_numpy() == prog) & (prim["filt"].to_numpy() == filt)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=label, epoch=epoch, prog=prog, filt=filt, stat="b_lnfwhm", value=b))
            controls.append(dict(control=label, epoch=epoch, prog=prog, filt=filt, stat="se_lnfwhm", value=se))
            controls.append(dict(control=label, epoch=epoch, prog=prog, filt=filt, stat="n", value=float(n)))
    # also write subrange table file
    subrows = [r for r in controls if r["control"].startswith("C4")]
    pd.DataFrame(subrows).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C5 planted (through the estimator code path: modify columns, re-demean, pooled slope)
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(dtype=float) * np.exp(-0.020 * (pl["mag"].to_numpy(dtype=float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(dtype=float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(dtype=float) + 0.010 * (pl["mag"].to_numpy(dtype=float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], keyscell)
    for (epoch, prog, filt) in sorted(set(zip(prim["epoch"], prim["prog"], prim["filt"]))):
        sel = (prim["epoch"].to_numpy() == epoch) & (prim["prog"].to_numpy() == prog) & (prim["filt"].to_numpy() == filt)
        bp, _, _ = slope_se(dmp["mag"][sel], dmp["lnfwhm"][sel])
        be, _, _ = slope_se(dmp["mag"][sel], dmp["ellipticity"][sel])
        rb = real_b[f"{epoch}|{prog}|{filt}"]
        # real ellipticity pooled slope
        breal, _, _ = slope_se(dm["mag"][sel], dm["ellipticity"][sel])
        controls.append(dict(control="C5_planted", epoch=epoch, prog=prog, filt=filt, stat="recovery_b_lnfwhm_minus_real", value=float(bp - rb)))
        controls.append(dict(control="C5_planted", epoch=epoch, prog=prog, filt=filt, stat="recovery_b_ellipticity_minus_real", value=float(be - breal)))

    # C6 seeing interaction: per-exposure slope vs faint median fwhm
    dm6 = demean(prim, ["mag", "lnfwhm"], ["prog", "filt", "exp", "det"])
    erows = []
    for (epoch, prog, filt, exp), g in prim.groupby(["epoch", "prog", "filt", "exp"], sort=True):
        ii = g.index.to_numpy()
        b, se, n = slope_se(dm6["mag"][ii], dm6["lnfwhm"][ii])
        faint = g[(g["mag"] >= 20.0) & (g["mag"] <= 21.0)]
        erows.append(dict(epoch=epoch, prog=prog, filt=filt, exp=exp, b_lnfwhm=b, se=se, n=n,
                          faint_med_fwhm=float(faint["fwhm"].median()) if len(faint) else np.nan,
                          n_faint=int(len(faint))))
    edf = pd.DataFrame(erows)
    edf.to_csv(f"{WORK}/per_exposure_slopes.csv", index=False)
    for (epoch, prog, filt), g in edf.groupby(["epoch", "prog", "filt"]):
        gg = g.dropna(subset=["b_lnfwhm", "faint_med_fwhm"])
        if len(gg) >= 8:
            pr = stats.pearsonr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            sr = stats.spearmanr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="pearson_r_b_vs_faintfwhm", value=float(pr[0])))
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="pearson_p", value=float(pr[1])))
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="spearman_r", value=float(sr[0])))
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="n_exp", value=float(len(gg))))
        else:
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="pearson_r_b_vs_faintfwhm", value=np.nan))
            controls.append(dict(control="C6_seeing", epoch=epoch, prog=prog, filt=filt, stat="n_exp", value=float(len(gg))))

    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)

    # Detection rule application (frozen)
    det_rows = []
    piv = cdf.pivot_table(index=["epoch", "prog", "filt"], columns=["control", "stat"], values="value", aggfunc="first")
    for (epoch, prog, filt), g in pool.groupby(["epoch", "prog", "filt"]):
        try:
            b = float(g["b_lnfwhm"].iloc[0])
            sd = float(piv.loc[(epoch, prog, filt), ("C1_scramble", "scramble_sd_b_lnfwhm")])
            p99 = float(piv.loc[(epoch, prog, filt), ("C1_scramble", "scramble_absb_p99")])
            b3 = float(piv.loc[(epoch, prog, filt), ("C3_spatial_demean", "b_lnfwhm")])
            h0 = float(piv.loc[(epoch, prog, filt), ("C2_half0", "b_lnfwhm")])
            h1 = float(piv.loc[(epoch, prog, filt), ("C2_half1", "b_lnfwhm")])
            ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > p99)
            ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
            ok2 = (h0 < 0) and (h1 < 0)
            det_rows.append(dict(epoch=epoch, prog=prog, filt=filt, b_lnfwhm=b, scramble_sd=sd, scramble_p99=p99,
                                 b_spatial=b3, b_half0=h0, b_half1=h1,
                                 pass_scramble=bool(ok1), pass_spatial=bool(ok3), pass_halves=bool(ok2),
                                 BF_SIGNAL=bool(ok1 and ok3 and ok2)))
        except KeyError as e:
            det_rows.append(dict(epoch=epoch, prog=prog, filt=filt, b_lnfwhm=float(g["b_lnfwhm"].iloc[0]), BF_SIGNAL=False))
    detdf = pd.DataFrame(det_rows)
    detdf.to_csv(f"{WORK}/detection.csv", index=False)

    # Summary numbers + counts
    lines = []
    lines.append(f"primary rows: {len(prim)} secondary rows: {len(sec)}")
    for (epoch, prog, filt), g in sorted(prim.groupby(["epoch", "prog", "filt"]).groups.items()):
        gg = prim.loc[g]
        lines.append(f"{epoch} {prog} {filt}: n={len(gg)} n_exp={gg['exp'].nunique()} mag_med={gg['mag'].median():.2f}")
    lines.append("")
    lines.append("pooled primary slopes (b_lnfwhm per mag):")
    for r in pool2.itertuples():
        lines.append(f" {r.epoch} {r.prog} {r.filt}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} | "
                     f"b_lnsemi={r.b_lnsemi:+.5f} b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} "
                     f"b_lnaper01ratio={r.b_lnaper01ratio:+.5f} detmed_b_lnfwhm={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes A (mag17-18 minus mag20-21 median rel ln):")
    for r in pd.DataFrame(amps).itertuples():
        lines.append(f" {r.epoch} {r.prog} {r.filt}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("detection (frozen rule):")
    for r in detdf.itertuples():
        lines.append(f" {r.epoch} {r.prog} {r.filt}: BF_SIGNAL={r.BF_SIGNAL} b={r.b_lnfwhm:+.5f} sd={r.scramble_sd:.5f} p99={r.scramble_p99:.5f} b_spatial={r.b_spatial:+.5f} halves={r.b_half0:+.5f}/{r.b_half1:+.5f}")
    lines.append(f"BF_SIGNAL groups: {int(detdf['BF_SIGNAL'].sum()) if 'BF_SIGNAL' in detdf else 0} of {len(detdf)}")
    flags = prim["image_flags"].to_numpy(dtype=np.int64)
    bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
    lines.append("image_flags bits >0.5% of primary: " + (", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none"))
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    lines.append("load log:"); lines.extend(log)
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    prim[["epoch", "prog", "filt", "det", "exp", "mag", "x_psf", "y_psf", "fwhm"]].to_csv(f"{WORK}/primary_rows_head.csv", index=False)
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
