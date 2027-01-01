#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, ecliptic 1020/1083 (frozen RULES.md
2026-12-14, method of muse_bfdeepfields plus exposure-time class in every key).
Primary: exposure-demeaned slope of ln fwhm vs mag per (prog,tclass,filt,det)
and pooled per (prog,tclass,filt) — never pooled across tclass; controls
C1 scramble, C2 halves, C3 spatial demean, C4 subranges, C5 planted, C6 seeing,
C7 aperture ratio. Reads our own slim catalogues only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

WORK = "work/muse_eclipticbf"
SOURCES = [("1020", f"{WORK}/cat_slim/1020"), ("1083", f"{WORK}/cat_slim/1083")]
GROUP = ["prog", "tclass", "filt"]
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags",
        "mag", "prog", "tclass", "exp", "filt", "det", "exptime"]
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
    out["tclass"] = out["tclass"].astype(str)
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


def grow(db):  # (prog,tclass,filt) tuple -> dict fragment
    prog, tclass, filt = db
    return dict(prog=prog, tclass=tclass, filt=filt)


def main():
    os.makedirs(WORK, exist_ok=True)
    df, log = load()
    prim = df[primary_mask(df)].copy().reset_index(drop=True)
    sec = df[primary_mask(df, snmin=20, magmax=21.5)].copy().reset_index(drop=True)
    keyscell = ["prog", "tclass", "filt", "det", "exp"]
    dm = demean(prim, ["mag"] + OBS, keyscell)
    groups_sorted = sorted(set(zip(prim["prog"], prim["tclass"], prim["filt"])))

    perdet = pooled_slopes(prim, dm, ["prog", "tclass", "filt", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)
    pool = pooled_slopes(prim, dm, GROUP)
    dms = demean(sec, ["mag"] + OBS, keyscell)
    pools = pooled_slopes(sec, dms, GROUP)
    pools.insert(0, "sample", "secondary_Sn20_mag21.5")
    pool.insert(0, "sample", "primary_Sn50_mag21")
    extra = []
    for (prog, tclass, filt), g in perdet.groupby(GROUP):
        r = dict(prog=prog, tclass=tclass, filt=filt)
        for ob in OBS:
            v = g[f"b_{ob}"].to_numpy(dtype=float)
            r[f"detmed_b_{ob}"] = float(np.nanmedian(v))
            r[f"detq25_b_{ob}"] = float(np.nanpercentile(v, 25))
            r[f"detq75_b_{ob}"] = float(np.nanpercentile(v, 75))
            r[f"detnegfrac_b_{ob}"] = float(np.mean(v < 0))
        extra.append(r)
    pool2 = pool.merge(pd.DataFrame(extra), on=GROUP, how="left")
    pooled_all = pd.concat([pool2, pools], ignore_index=True)
    pooled_all.to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    # Amplitudes
    rel = prim["lnfwhm"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnfwhm"].transform("median").to_numpy(dtype=float)
    rels = prim["lnsemi"].to_numpy(dtype=float) - prim.groupby(keyscell, sort=False)["lnsemi"].transform("median").to_numpy(dtype=float)
    prim2 = prim.copy(); prim2["rel_lnfwhm"] = rel; prim2["rel_lnsemi"] = rels
    prim2["magbin"] = np.clip(((prim2["mag"] - 17.0) // 1.0).astype(int), 0, 3)
    amp = prim2.groupby(GROUP + ["magbin"]).agg(
        n=("rel_lnfwhm", "size"), med_rel_lnfwhm=("rel_lnfwhm", "median"),
        med_rel_lnsemi=("rel_lnsemi", "median")).reset_index()
    amp.to_csv(f"{WORK}/amplitudes_bins.csv", index=False)
    amps = []
    for (prog, tclass, filt), g in amp.groupby(GROUP):
        d = {int(r.magbin): r for r in g.itertuples()}
        if 0 in d and 3 in d:
            amps.append(dict(prog=prog, tclass=tclass, filt=filt,
                             A_lnfwhm=float(d[0].med_rel_lnfwhm - d[3].med_rel_lnfwhm),
                             A_lnsemi=float(d[0].med_rel_lnsemi - d[3].med_rel_lnsemi),
                             n_bright=int(d[0].n), n_faint=int(d[3].n)))
    pd.DataFrame(amps).to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []
    def add(control, db, stat, value):
        controls.append(dict(control=control, **grow(db), stat=stat, value=value))

    # C1 scramble
    cell = (prim["prog"].astype(str) + "|" + prim["tclass"].astype(str) + "|" + prim["filt"].astype(str) + "|" +
            prim["det"].astype(str) + "|" + prim["exp"].astype(str)).to_numpy()
    cells = {}
    for i, c in enumerate(cell):
        cells.setdefault(c, []).append(i)
    cell_idx = [np.asarray(v) for v in cells.values()]
    pf = (prim["prog"].astype(str) + "|" + prim["tclass"].astype(str) + "|" + prim["filt"].astype(str)).to_numpy()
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
        db = tuple(k.split("|"))
        v = np.asarray(scr[k], dtype=float)
        add("C1_scramble", db, "scramble_sd_b_lnfwhm", float(np.nanstd(v)))
        add("C1_scramble", db, "scramble_absb_p99", float(np.nanpercentile(np.abs(v), 99)))
        add("C1_scramble", db, "scramble_absb_p999", float(np.nanpercentile(np.abs(v), 99.9)))
        add("C1_real", db, "pooled_b_lnfwhm", real_b[k])
        add("C1_real", db, "ratio_absb_over_sd", float(abs(real_b[k]) / np.nanstd(v)) if np.nanstd(v) > 0 else np.nan)

    def group_mask(db):
        prog, tclass, filt = db
        return ((prim["prog"].to_numpy() == prog) & (prim["tclass"].to_numpy() == tclass)
                & (prim["filt"].to_numpy() == filt))

    # C2 split-half by exposure parity
    half = np.zeros(len(prim), dtype=int)
    for _, idx in prim.groupby(GROUP, sort=False).groups.items():
        exps_sorted = sorted(prim.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[prim.index.get_indexer(idx)] = prim.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    for h in (0, 1):
        m = half == h
        for db in groups_sorted:
            sel = m & group_mask(db)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            add(f"C2_half{h}", db, "b_lnfwhm", b)
            add(f"C2_half{h}", db, "se_lnfwhm", se)
            add(f"C2_half{h}", db, "n", float(n))

    # C3 spatial demeaning
    dm3 = demean(prim, ["mag", "lnfwhm"], ["prog", "tclass", "filt", "det", "exp", "bx", "by"])
    for db in groups_sorted:
        sel = group_mask(db)
        b, se, n = slope_se(dm3["mag"][sel], dm3["lnfwhm"][sel])
        add("C3_spatial_demean", db, "b_lnfwhm", b)
        add("C3_spatial_demean", db, "se_lnfwhm", se)

    # C4 subranges
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (prim["mag"].to_numpy(dtype=float) >= lo) & (prim["mag"].to_numpy(dtype=float) < hi)
        for db in groups_sorted:
            sel = m & group_mask(db)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            add(label, db, "b_lnfwhm", b)
            add(label, db, "se_lnfwhm", se)
            add(label, db, "n", float(n))
    pd.DataFrame([r for r in controls if r["control"].startswith("C4")]).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C5 planted
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(dtype=float) * np.exp(-0.020 * (pl["mag"].to_numpy(dtype=float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(dtype=float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(dtype=float) + 0.010 * (pl["mag"].to_numpy(dtype=float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], keyscell)
    for db in groups_sorted:
        sel = group_mask(db)
        bp, _, _ = slope_se(dmp["mag"][sel], dmp["lnfwhm"][sel])
        be, _, _ = slope_se(dmp["mag"][sel], dmp["ellipticity"][sel])
        rb = real_b["|".join(db)]
        breal, _, _ = slope_se(dm["mag"][sel], dm["ellipticity"][sel])
        add("C5_planted", db, "recovery_b_lnfwhm_minus_real", float(bp - rb))
        add("C5_planted", db, "recovery_b_ellipticity_minus_real", float(be - breal))

    # C6 seeing interaction
    dm6 = demean(prim, ["mag", "lnfwhm"], ["prog", "tclass", "filt", "exp", "det"])
    erows = []
    for (prog, tclass, filt, exp), g in prim.groupby(["prog", "tclass", "filt", "exp"], sort=True):
        ii = g.index.to_numpy()
        b, se, n = slope_se(dm6["mag"][ii], dm6["lnfwhm"][ii])
        faint = g[(g["mag"] >= 20.0) & (g["mag"] <= 21.0)]
        erows.append(dict(prog=prog, tclass=tclass, filt=filt, exp=exp, b_lnfwhm=b, se=se, n=n,
                          faint_med_fwhm=float(faint["fwhm"].median()) if len(faint) else np.nan,
                          n_faint=int(len(faint))))
    edf = pd.DataFrame(erows)
    edf.to_csv(f"{WORK}/per_exposure_slopes.csv", index=False)
    for db, g in edf.groupby(GROUP):
        gg = g.dropna(subset=["b_lnfwhm", "faint_med_fwhm"])
        if len(gg) >= 8:
            pr = stats.pearsonr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            sr = stats.spearmanr(gg["faint_med_fwhm"], gg["b_lnfwhm"])
            add("C6_seeing", db, "pearson_r_b_vs_faintfwhm", float(pr[0]))
            add("C6_seeing", db, "pearson_p", float(pr[1]))
            add("C6_seeing", db, "spearman_r", float(sr[0]))
            add("C6_seeing", db, "n_exp", float(len(gg)))
        else:
            add("C6_seeing", db, "pearson_r_b_vs_faintfwhm", np.nan)
            add("C6_seeing", db, "n_exp", float(len(gg)))

    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)

    # Detection rule (frozen)
    det_rows = []
    piv = cdf.pivot_table(index=GROUP, columns=["control", "stat"], values="value", aggfunc="first")
    for db, g in pool.groupby(GROUP):
        try:
            b = float(g["b_lnfwhm"].iloc[0])
            sd = float(piv.loc[db, ("C1_scramble", "scramble_sd_b_lnfwhm")])
            p99 = float(piv.loc[db, ("C1_scramble", "scramble_absb_p99")])
            b3 = float(piv.loc[db, ("C3_spatial_demean", "b_lnfwhm")])
            h0 = float(piv.loc[db, ("C2_half0", "b_lnfwhm")])
            h1 = float(piv.loc[db, ("C2_half1", "b_lnfwhm")])
            ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > p99)
            ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
            ok2 = (h0 < 0) and (h1 < 0)
            det_rows.append(dict(prog=db[0], tclass=db[1], filt=db[2], b_lnfwhm=b, scramble_sd=sd, scramble_p99=p99,
                                 b_spatial=b3, b_half0=h0, b_half1=h1,
                                 pass_scramble=bool(ok1), pass_spatial=bool(ok3), pass_halves=bool(ok2),
                                 BF_SIGNAL=bool(ok1 and ok3 and ok2)))
        except KeyError:
            det_rows.append(dict(prog=db[0], tclass=db[1], filt=db[2], b_lnfwhm=float(g["b_lnfwhm"].iloc[0]), BF_SIGNAL=False))
    detdf = pd.DataFrame(det_rows)
    detdf.to_csv(f"{WORK}/detection.csv", index=False)

    lines = []
    lines.append(f"primary rows: {len(prim)} secondary rows: {len(sec)}")
    for db, idx in sorted(prim.groupby(GROUP).groups.items()):
        gg = prim.loc[idx]
        lines.append(f"{db[0]} {db[1]} {db[2]}: n={len(gg)} n_exp={gg['exp'].nunique()} mag_med={gg['mag'].median():.2f} exptime={gg['exptime'].median():.2f}")
    lines.append("")
    lines.append("pooled primary slopes (b_lnfwhm per mag), per (prog,tclass,filt); classes never pooled:")
    for r in pool2.itertuples():
        lines.append(f" {r.prog} {r.tclass} {r.filt}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} | "
                     f"b_lnsemi={r.b_lnsemi:+.5f} b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} "
                     f"b_lnaper01ratio={r.b_lnaper01ratio:+.5f} detmed_b_lnfwhm={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes A (mag17-18 minus mag20-21 median rel ln):")
    for r in pd.DataFrame(amps).itertuples():
        lines.append(f" {r.prog} {r.tclass} {r.filt}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("detection (frozen rule):")
    for r in detdf.itertuples():
        lines.append(f" {r.prog} {r.tclass} {r.filt}: BF_SIGNAL={r.BF_SIGNAL} b={r.b_lnfwhm:+.5f} sd={r.scramble_sd:.5f} p99={r.scramble_p99:.5f} b_spatial={r.b_spatial:+.5f} halves={r.b_half0:+.5f}/{r.b_half1:+.5f}")
    lines.append(f"BF_SIGNAL groups: {int(detdf['BF_SIGNAL'].sum()) if 'BF_SIGNAL' in detdf else 0} of {len(detdf)}")
    flags = prim["image_flags"].to_numpy(dtype=np.int64)
    bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
    lines.append("image_flags bits >0.5% of primary: " + (", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none"))
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    lines.append("load log:"); lines.extend(log)
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    prim[["prog", "tclass", "filt", "det", "exp", "mag", "x_psf", "y_psf", "fwhm"]].to_csv(f"{WORK}/primary_rows_head.csv", index=False)
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
