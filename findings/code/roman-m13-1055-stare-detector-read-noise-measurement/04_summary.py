import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_m13readnoise"
frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
bands = pd.read_csv(f"{W}/bands.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
print("frames", len(frames), "good", len(good), flush=True)
assert len(good) > 50, "too few good frames"

def medmad(s):
    s = pd.to_numeric(s, errors="coerce").dropna()
    if len(s) == 0: return np.nan, np.nan, 0
    med = float(np.median(s)); mad = float(1.4826*np.median(np.abs(s-med)))
    return med, mad, len(s)

# ---- per block ----
rows = []
for block, g in good.groupby("block"):
    r = dict(prog=1055, filt="F146", block=block, nframes=len(g), nexp=int(g["exp"].nunique()))
    r["exptime_med"], _, _ = medmad(g["exptime"])
    for col in ("median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb",
                "sigma_diff1_row_sb","sigma_diff1_col_sb","sigma_diff2_row_sb","sigma_diff2_col_sb",
                "rho1_row","rho1_col","rho2_row","rho2_col","rho_fromdiff1_row","rho_fromdiff1_col",
                "err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","frac_base","nblocks_kept"):
        m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
    ratio, _, _ = medmad(g["err_med_sb"] / g["sigma_global_sb"]); r["err_over_sigma_global_med"] = ratio
    ratio2, _, _ = medmad(g["sigma_hp_sb"] / g["sigma_global_sb"]); r["sigma_hp_over_global_med"] = ratio2
    r["sigma_diff_over_hp_row_med"], _, _ = medmad(g["sigma_diff1_row_sb"] / g["sigma_hp_sb"])
    r["sigma_diff_over_hp_col_med"], _, _ = medmad(g["sigma_diff1_col_sb"] / g["sigma_hp_sb"])
    rows.append(r)
by_block = pd.DataFrame(rows).sort_values("block")
by_block.to_csv(f"{W}/summary_by_block.csv", index=False)
print(by_block[["block","nframes","nexp","exptime_med","median_sb_med","sigma_hp_sb_med","rho1_row_med","rho1_col_med","frac_base_med"]].to_string(index=False))

# ---- pooled controls ----
ctrl = []
for colset, label in [(["shuf_rho1_row","shuf_rho1_col"], "shuffle_rho"),
                      (["synth_rho1_row","synth_rho1_col"], "synth_rho")]:
    vals = pd.concat([pd.to_numeric(good[c], errors="coerce") for c in colset]).dropna()
    ctrl.append(dict(control=label, median=float(np.median(vals)), mad=float(1.4826*np.median(np.abs(vals-np.median(vals)))),
                     p95_abs=float(np.percentile(np.abs(vals), 95)), n=int(len(vals))))
for label, expr in [("real_rho1_row", good["rho1_row"]), ("real_rho1_col", good["rho1_col"]),
                    ("synth_sigma_diff_over_hp_row", good["synth_sigma_diff1_row_sb"]/good["synth_sigma_hp_sb"]),
                    ("synth_sigma_diff_over_hp_col", good["synth_sigma_diff1_col_sb"]/good["synth_sigma_hp_sb"]),
                    ("shuf_sigma_diff_over_hp_row", good["shuf_sigma_diff1_row_sb"]/good["shuf_sigma_hp_sb"]),
                    ("err_over_sigma_global", good["err_med_sb"]/good["sigma_global_sb"]),
                    ("sigma_hp_over_global", good["sigma_hp_sb"]/good["sigma_global_sb"]),
                    ("persist_ok_frac", good["persist_ok"].astype(float))]:
    m, mad, n = medmad(expr)
    ctrl.append(dict(control=label, median=m, mad=mad, p95_abs=np.nan, n=n))
controls = pd.DataFrame(ctrl)
controls.to_csv(f"{W}/summary_controls.csv", index=False)
print(controls.to_string(index=False))

# ---- coverage per detector (all OK frames incl BADQ; diagnostic only) ----
ok_all = frames[frames["status"]=="OK"].copy()
rows = []
for det, sub in ok_all.groupby("det"):
    m, mad, n = medmad(sub["frac_base"]); mb, _, _ = medmad(sub["nblocks_kept"])
    rows.append(dict(det=det, n_ok_frames=n, n_badq=int((sub["badq"].fillna("")=="BADQ").sum()),
                     frac_base_med=m, frac_base_mad=mad, nblocks_kept_med=mb))
coverage = pd.DataFrame(rows).sort_values("det")
coverage.to_csv(f"{W}/summary_coverage_per_detector.csv", index=False)
print(coverage.to_string(index=False))

# ---- per-detector (within-exposure normalised) + C3 permutation within block ----
g = good.copy()
exp_med = g.groupby("exp")["sigma_hp_sb"].transform("median")
g["sigma_hp_norm"] = g["sigma_hp_sb"] / exp_med
rng = np.random.default_rng(20261214)
def det_spread(df, valcol):
    meds = df.groupby("det")[valcol].median()
    return float(np.std(meds.to_numpy(dtype=float))) if len(meds) > 2 else np.nan, meds
spread_obs, det_meds = det_spread(g, "sigma_hp_norm")
spread_rho_obs, det_rho_meds = det_spread(g, "rho1_row")
null_spreads = []; null_rho = []
gg = g[["block","det","sigma_hp_norm","rho1_row"]].copy()
for rep in range(999):
    perm = gg.copy()
    perm["det"] = perm.groupby(["block"])["det"].transform(lambda s: rng.permutation(s.to_numpy()))
    s1, _ = det_spread(perm, "sigma_hp_norm"); null_spreads.append(s1)
    s2, _ = det_spread(perm, "rho1_row"); null_rho.append(s2)
null_spreads = np.array(null_spreads); null_rho = np.array(null_rho)
p99 = float(np.percentile(null_spreads, 99)); p99_rho = float(np.percentile(null_rho, 99))
rows = []
for det in sorted(g["det"].unique()):
    sub = g[g["det"]==det]
    m, mad, n = medmad(sub["sigma_hp_norm"])
    mr, madr, _ = medmad(sub["rho1_row"])
    anomalous = bool(n >= 5 and abs(m - 1.0) > 0.10 and spread_obs > p99)
    rows.append(dict(det=det, nframes=n, sigma_hp_norm_med=m, sigma_hp_norm_mad=mad,
                     rho1_row_med=mr, rho1_row_mad=madr,
                     spread_obs_sigma_norm=spread_obs, perm_p99_sigma_norm=p99,
                     spread_obs_rho=spread_rho_obs, perm_p99_rho=p99_rho,
                     anomalous=anomalous))
det_table = pd.DataFrame(rows).sort_values("det")
det_table.to_csv(f"{W}/summary_per_detector.csv", index=False)
print(det_table.to_string(index=False))
print(f"PERM sigma spread obs={spread_obs:.5g} p99={p99:.5g}; rho spread obs={spread_rho_obs:.5g} p99={p99_rho:.5g}")

# ---- D1 date stability per detector (block-label permutation within detector) ----
rows = []
for det in sorted(g["det"].unique()):
    sub = g[g["det"]==det]
    octv = sub[sub["block"]=="oct"]; novv = sub[sub["block"]=="nov"]
    def med_of(df, col):
        v = pd.to_numeric(df[col], errors="coerce").dropna()
        return float(np.median(v)) if len(v) else np.nan
    r_norm = med_of(novv,"sigma_hp_norm")/med_of(octv,"sigma_hp_norm") if len(octv) and len(novv) else np.nan
    r_raw = med_of(novv,"sigma_hp_sb")/med_of(octv,"sigma_hp_sb") if len(octv) and len(novv) else np.nan
    r_rho_o = med_of(octv,"rho1_row"); r_rho_n = med_of(novv,"rho1_row")
    obs = abs(float(np.log10(r_norm))) if np.isfinite(r_norm) and r_norm>0 else np.nan
    nulls = []
    if len(octv)>=1 and len(novv)>=1 and len(sub)>=4:
        vals = sub["sigma_hp_norm"].to_numpy(dtype=float); labs = sub["block"].to_numpy()
        no = int((labs=="nov").sum())
        for rep in range(999):
            pl = rng.permutation(labs)
            a = vals[pl=="oct"]; b = vals[pl=="nov"]
            if len(a)==0 or len(b)==0: continue
            rr = np.median(b)/np.median(a)
            if np.isfinite(rr) and rr>0: nulls.append(abs(float(np.log10(rr))))
    p99d = float(np.percentile(nulls,99)) if nulls else np.nan
    unstable = bool(np.isfinite(r_norm) and (r_norm<0.9 or r_norm>1.1) and np.isfinite(obs) and np.isfinite(p99d) and obs>p99d)
    rows.append(dict(det=det, n_oct=len(octv), n_nov=len(novv),
                     sigma_hp_norm_med_oct=med_of(octv,"sigma_hp_norm"), sigma_hp_norm_med_nov=med_of(novv,"sigma_hp_norm"),
                     ratio_norm_nov_over_oct=r_norm, ratio_raw_nov_over_oct=r_raw,
                     rho1_row_med_oct=r_rho_o, rho1_row_med_nov=r_rho_n,
                     abslog10_ratio_norm=obs, perm_p99_abslog10=p99d, date_unstable=unstable))
date_stab = pd.DataFrame(rows).sort_values("det")
date_stab.to_csv(f"{W}/summary_date_stability.csv", index=False)
print(date_stab.to_string(index=False))

# ---- per-exposure medians + D2 trend (descriptive) ----
rows = []
for (block, exp), sub in good.groupby(["block","exp"]):
    r = dict(block=block, exp=exp, stare_index=int(sub["stare_index"].iloc[0]),
             start=str(sub["start"].iloc[0]), mjd_mid=float(sub["mjd_mid"].iloc[0]), ndet_good=len(sub))
    for col in ("sigma_hp_sb","sigma_global_sb","median_sb","rho1_row","rho1_col","err_med_sb"):
        m, mad, n = medmad(sub[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
    rows.append(r)
exp_med_tab = pd.DataFrame(rows).sort_values(["block","stare_index"])
for block, sub in exp_med_tab.groupby("block"):
    m0 = float(sub["mjd_mid"].min())
    exp_med_tab.loc[sub.index, "hours_from_block_start"] = (sub["mjd_mid"]-m0)*24.0
exp_med_tab.to_csv(f"{W}/summary_exposure_medians.csv", index=False)
def pearson(a,b):
    a=np.asarray(a,float); b=np.asarray(b,float); ok=np.isfinite(a)&np.isfinite(b)
    if ok.sum()<3: return np.nan, int(ok.sum())
    return float(np.corrcoef(a[ok],b[ok])[0,1]), int(ok.sum())
trend_rows = []
for block, sub in exp_med_tab.groupby("block"):
    for ycol in ("sigma_hp_sb_med","median_sb_med","rho1_row_med"):
        r_, n_ = pearson(sub["stare_index"], sub[ycol])
        trend_rows.append(dict(block=block, y=ycol, x="stare_index", pearson_r=r_, n=n_))
for ycol, xlab, xvals in [("sigma_hp_sb_med", "sqrt_level_over_exptime", np.sqrt(exp_med_tab["median_sb_med"]/66.41188)),
                    ("sigma_hp_sb_med", "median_level", exp_med_tab["median_sb_med"]),
                    ("err_med_sb_med", "sigma_hp_sb_med", exp_med_tab["sigma_hp_sb_med"])]:
    r_, n_ = pearson(xvals, exp_med_tab[ycol])
    trend_rows.append(dict(block="pooled", y=ycol, x=xlab, pearson_r=r_, n=n_))
trend = pd.DataFrame(trend_rows)
trend.to_csv(f"{W}/summary_trend.csv", index=False)
print(exp_med_tab[["block","stare_index","ndet_good","sigma_hp_sb_med","median_sb_med","rho1_row_med"]].to_string(index=False))
print(trend.to_string(index=False))

# ---- bands summary (normalised by frame sigma_hp) ----
bkeys = set(zip(good["exp"], good["det"]))
bands["fkey"] = list(zip(bands["exp"], bands["det"]))
bg = bands[bands["fkey"].isin(bkeys)].copy()
merge = good[["exp","det","sigma_hp_sb"]].rename(columns={"sigma_hp_sb": "frame_sigma_hp"})
bg = bg.merge(merge, on=["exp","det"], how="inner")
bg["sigma_ratio"] = bg["sigma_hp_sb"] / bg["frame_sigma_hp"]
rows = []
for (axis, band), sub in bg.groupby(["axis", "band"]):
    r = dict(axis=axis, band=int(band))
    for col in ("sigma_ratio","rho1_row","rho1_col","sigma_diff1_row_sb","sigma_diff1_col_sb"):
        m, mad, n = medmad(sub[col]); r[col+"_med"] = m; r[col+"_mad"] = mad; r["n"] = n
    rows.append(r)
bands_summ = pd.DataFrame(rows).sort_values(["axis","band"])
bands_summ.to_csv(f"{W}/summary_bands.csv", index=False)
print(bands_summ.to_string(index=False))

# ---- frame anomalies (frozen robust z>5 within block) ----
anom = []
for col in ("sigma_hp_sb", "rho1_row"):
    for block, sub in good.groupby("block"):
        vals = sub[col].dropna()
        if len(vals)<5: continue
        med = float(np.median(vals)); mad = float(1.4826*np.median(np.abs(vals-med)))
        if mad <= 0 or not np.isfinite(mad): continue
        z = (sub[col] - med) / mad
        hit = sub[np.abs(z) > 5]
        for _, r in hit.iterrows():
            anom.append(dict(block=block, exp=r["exp"], det=r["det"], stare_index=int(r["stare_index"]),
                             quantity=col, value=float(r[col]), group_median=med, group_mad=mad, robust_z=float(z.loc[r.name])))
anom_df = pd.DataFrame(anom)
anom_df.to_csv(f"{W}/anomalies_frames_robustz5.csv", index=False)
print(f"frame anomalies robustz>5: {len(anom_df)}")

def save_fig(fig, path):
    dpi = 130
    while True:
        fig.savefig(path, dpi=dpi)
        sz = os.path.getsize(path)
        if sz <= 145000 or dpi <= 70:
            print(path, sz, "dpi", dpi); break
        dpi -= 20
    plt.close(fig)

blk_cols = {"oct": "#257de0", "nov": "#d1495b"}
# Fig1: per-detector normalised sigma; rho scatter by block; err vs sigma_global
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
x = np.arange(len(det_table))
ax.errorbar(x, det_table["sigma_hp_norm_med"], yerr=det_table["sigma_hp_norm_mad"], fmt="o", ms=3, lw=0.8, capsize=2)
ax.axhline(1.0, color="gray", lw=0.8)
for _, r in det_table[det_table["anomalous"]].iterrows():
    ax.annotate(r["det"], (list(det_table["det"]).index(r["det"]), r["sigma_hp_norm_med"]), fontsize=6, xytext=(2, 4), textcoords="offset points")
ax.set_xticks(x[::2]); ax.set_xticklabels(det_table["det"][::2], rotation=60, fontsize=7)
ax.set_ylabel("sigma_hp / exposure median"); ax.set_title("A per-detector normalised sigma_hp"); ax.grid(True, alpha=0.25)
ax = axes[1]
for block, sub in good.groupby("block"):
    ax.scatter(sub["rho1_row"], sub["rho1_col"], s=6, alpha=0.6, label=str(block), color=blk_cols.get(str(block)))
lims = [-0.02, 0.08]
ax.plot(lims, lims, color="gray", lw=0.8); ax.set_xlim(lims); ax.set_ylim(lims)
ax.set_xlabel("lag-1 rho row"); ax.set_ylabel("lag-1 rho col"); ax.set_title("B per-frame lag-1 correlation"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7, title="block")
ax = axes[2]
for block, sub in good.groupby("block"):
    ax.scatter(sub["sigma_global_sb"], sub["err_med_sb"], s=6, alpha=0.6, label=str(block), color=blk_cols.get(str(block)))
lo = min(good["sigma_global_sb"].min(), good["err_med_sb"].min())*0.8; hi = max(good["sigma_global_sb"].max(), good["err_med_sb"].max())*1.25
ax.plot([lo, hi], [lo, hi], color="gray", lw=0.8); ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("global robust sigma (nJy/arcsec^2)"); ax.set_ylabel("median err (same units)"); ax.set_title("C pipeline err vs measured sigma"); ax.grid(True, which="both", alpha=0.25)
fig.suptitle("M13 1055 F146 stare: per-detector sigma, lag-1 rho (row vs col), pipeline err check")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/m13readnoise_fig1.png")

# Fig2: date stability. A parity oct vs nov per-detector median sigma_hp (raw SB);
# B per-exposure median sigma_hp vs stare index; C per-detector normalised ratio nov/oct.
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
ds = date_stab.dropna(subset=["sigma_hp_norm_med_oct","sigma_hp_norm_med_nov"])
# raw medians for parity: recompute from good
raw_rows = []
for det in sorted(good["det"].unique()):
    sub = good[good["det"]==det]
    o = sub[sub["block"]=="oct"]["sigma_hp_sb"]; n = sub[sub["block"]=="nov"]["sigma_hp_sb"]
    if len(o.dropna()) and len(n.dropna()):
        raw_rows.append((det, float(np.median(o)), float(np.median(n))))
raw = pd.DataFrame(raw_rows, columns=["det","oct_med","nov_med"])
ax.scatter(raw["oct_med"], raw["nov_med"], s=18)
lo = min(raw["oct_med"].min(), raw["nov_med"].min())*0.85; hi = max(raw["oct_med"].max(), raw["nov_med"].max())*1.18
ax.plot([lo,hi],[lo,hi], color="gray", lw=0.8)
for _, r in date_stab[date_stab["date_unstable"]==True].iterrows():
    m = raw[raw["det"]==r["det"]]
    if len(m): ax.annotate(r["det"], (m.iloc[0]["oct_med"], m.iloc[0]["nov_med"]), fontsize=6, xytext=(3,3), textcoords="offset points")
ax.set_xlabel("oct median sigma_hp"); ax.set_ylabel("nov median sigma_hp"); ax.set_title("A per-detector block medians (raw)"); ax.grid(True, alpha=0.25)
ax = axes[1]
for block, sub in exp_med_tab.groupby("block"):
    ax.plot(sub["stare_index"], sub["sigma_hp_sb_med"], marker="o", ms=4, lw=1.0, label=str(block), color=blk_cols.get(str(block)))
ax.set_xlabel("stare index within block"); ax.set_ylabel("per-exposure median sigma_hp"); ax.set_title("B within-block trend"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7, title="block")
ax = axes[2]
ds2 = date_stab.dropna(subset=["ratio_norm_nov_over_oct"]).reset_index(drop=True)
ax.scatter(np.arange(len(ds2)), ds2["ratio_norm_nov_over_oct"], s=14)
ax.axhline(1.0, color="gray", lw=0.8); ax.axhline(0.9, color="gray", lw=0.6, ls="--"); ax.axhline(1.1, color="gray", lw=0.6, ls="--")
for _, r in ds2[ds2["date_unstable"]==True].iterrows():
    ax.annotate(r["det"], (ds2.index[ds2["det"]==r["det"]][0], r["ratio_norm_nov_over_oct"]), fontsize=6, xytext=(2,3), textcoords="offset points")
ax.set_xticks(np.arange(0,len(ds2),2)); ax.set_xticklabels(ds2["det"][::2], rotation=60, fontsize=7)
ax.set_ylabel("median sigma_hp_norm nov/oct"); ax.set_title("C date-stability ratio per detector"); ax.grid(True, alpha=0.25)
fig.suptitle("M13 1055 F146 stare: date stability oct vs nov and within-block trend")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/m13readnoise_fig2.png")
print("SUMMARY_DONE")
