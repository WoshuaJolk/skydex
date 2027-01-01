import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1026readnoise"
frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
bands = pd.read_csv(f"{W}/bands.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
print("frames", len(frames), "good", len(good), flush=True)
assert len(good) >= 6, "too few good frames for the frozen estimators"

def medmad(s):
    s = pd.to_numeric(s, errors="coerce").dropna()
    if len(s) == 0: return np.nan, np.nan, 0
    med = float(np.median(s)); mad = float(1.4826*np.median(np.abs(s-med)))
    return med, mad, len(s)

# ---- per program/filter (single group expected for 1026) ----
rows = []
for (prog, filt), g in good.groupby(["prog", "filt"]):
    r = dict(prog=int(prog), filt=filt, nframes=len(g))
    r["exptime_med"], _, _ = medmad(g["exptime"])
    r["exptime_nunique"] = int(g["exptime"].nunique())
    for col in ("median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb",
                "sigma_diff1_row_sb","sigma_diff1_col_sb","sigma_diff2_row_sb","sigma_diff2_col_sb",
                "rho1_row","rho1_col","rho2_row","rho2_col","rho_fromdiff1_row","rho_fromdiff1_col",
                "err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","frac_base"):
        m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
    ratio, _, _ = medmad(g["err_med_sb"] / g["sigma_global_sb"]); r["err_over_sigma_global_med"] = ratio
    ratio2, _, _ = medmad(g["sigma_hp_sb"] / g["sigma_global_sb"]); r["sigma_hp_over_global_med"] = ratio2
    r["sigma_diff_over_hp_row_med"], _, _ = medmad(g["sigma_diff1_row_sb"] / g["sigma_hp_sb"])
    r["sigma_diff_over_hp_col_med"], _, _ = medmad(g["sigma_diff1_col_sb"] / g["sigma_hp_sb"])
    rows.append(r)
by_pf = pd.DataFrame(rows).sort_values(["prog", "filt"])
by_pf.to_csv(f"{W}/summary_by_prog_filter.csv", index=False)
print(by_pf[["prog","filt","nframes","exptime_med","median_sb_med","sigma_hp_sb_med","rho1_row_med","rho1_col_med"]].to_string(index=False))

# ---- tier split (single tier expected for 1026) ----
rows = []
for (prog, filt, tier), g in good.groupby(["prog", "filt", "tier"]):
    r = dict(prog=int(prog), filt=filt, tier=tier, nframes=len(g))
    for col in ("sigma_hp_sb","rho1_row","rho1_col","sigma_diff1_row_sb","median_sb"):
        m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
    rows.append(r)
pd.DataFrame(rows).sort_values(["prog","filt","tier"]).to_csv(f"{W}/summary_tier_split.csv", index=False)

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
                    ("shuf_sigma_diff_over_hp_col", good["shuf_sigma_diff1_col_sb"]/good["shuf_sigma_hp_sb"]),
                    ("err_over_sigma_global", good["err_med_sb"]/good["sigma_global_sb"]),
                    ("sigma_hp_over_global", good["sigma_hp_sb"]/good["sigma_global_sb"]),
                    ("persist_ok_frac", good["persist_ok"].astype(float))]:
    m, mad, n = medmad(expr)
    ctrl.append(dict(control=label, median=m, mad=mad, p95_abs=np.nan, n=n))
controls = pd.DataFrame(ctrl)
controls.to_csv(f"{W}/summary_controls.csv", index=False)
print(controls.to_string(index=False))

# ---- per-detector (within-exposure normalised; descriptive outlier rule frozen in RULES) ----
g = good.copy()
exp_med = float(np.median(g["sigma_hp_sb"].dropna()))
g["sigma_hp_norm"] = g["sigma_hp_sb"] / exp_med
vals = g["sigma_hp_norm"].to_numpy(dtype=float)
med_all = float(np.median(vals)); mad_all = float(1.4826*np.median(np.abs(vals-med_all)))
rows = []
for _, r in g.sort_values("det").iterrows():
    ratio = float(r["sigma_hp_norm"])
    z = float((ratio - med_all)/mad_all) if mad_all > 0 else np.nan
    outlier = bool(abs(ratio - 1.0) > 0.10 and np.isfinite(z) and abs(z) > 3.5)
    rows.append(dict(det=str(r["det"]), exp=str(r["exp"]), sigma_hp_sb=float(r["sigma_hp_sb"]),
                     sigma_global_sb=float(r["sigma_global_sb"]), sigma_hp_norm=ratio,
                     z_sigma_norm=z, rho1_row=float(r["rho1_row"]), rho1_col=float(r["rho1_col"]),
                     rho2_row=float(r["rho2_row"]), rho2_col=float(r["rho2_col"]),
                     sigma_diff1_row_sb=float(r["sigma_diff1_row_sb"]), sigma_diff1_col_sb=float(r["sigma_diff1_col_sb"]),
                     median_sb=float(r["median_sb"]), err_med_sb=float(r["err_med_sb"]),
                     descriptive_outlier=outlier))
det_table = pd.DataFrame(rows).sort_values("det")
det_table.to_csv(f"{W}/summary_per_detector.csv", index=False)
print(det_table.to_string(index=False))
print(f"PERDET exposure median sigma_hp={exp_med:.6g}; norm median={med_all:.6g} norm MAD={mad_all:.6g}; outliers={int(det_table['descriptive_outlier'].sum())}")

# ---- bands summary (normalised by frame sigma_hp) ----
bkeys = set(zip(good["prog"].astype(int), good["exp"], good["det"]))
bands["fkey"] = list(zip(bands["prog"].astype(int), bands["exp"], bands["det"]))
bg = bands[bands["fkey"].isin(bkeys)].copy()
merge = good[["prog","exp","det","sigma_hp_sb"]].rename(columns={"sigma_hp_sb": "frame_sigma_hp"})
bg = bg.merge(merge, on=["prog","exp","det"], how="inner")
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

# ---- frame anomalies (frozen robust z>5 across the 18 detectors of the single exposure) ----
anom = []
for col in ("sigma_hp_sb", "rho1_row"):
    for (prog, filt), sub in good.groupby(["prog","filt"]):
        med = float(np.median(sub[col].dropna())); mad = float(1.4826*np.median(np.abs(sub[col].dropna()-med)))
        if mad <= 0 or not np.isfinite(mad): continue
        z = (sub[col] - med) / mad
        hit = sub[np.abs(z) > 5]
        for _, r in hit.iterrows():
            anom.append(dict(prog=int(prog), filt=filt, exp=r["exp"], det=r["det"], tier=r["tier"],
                             quantity=col, value=float(r[col]), group_median=med, group_mad=mad, robust_z=float(z.loc[r.name])))
anom_df = pd.DataFrame(anom)
anom_df.to_csv(f"{W}/anomalies_frames_robustz5.csv", index=False)
print(f"frame anomalies robustz>5: {len(anom_df)}")

# ---- scaling (descriptive; not applicable with one program/filter group) ----
def pearson(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 4: return np.nan, int(ok.sum())
    return float(np.corrcoef(a[ok], b[ok])[0, 1]), int(ok.sum())
scale_rows = []
for label, ycol in [("sigma_hp", "sigma_hp_sb_med"), ("sigma_diff1_row", "sigma_diff1_row_sb_med"),
                    ("rho1_row", "rho1_row_med"), ("err_med", "err_med_sb_med")]:
    for xlabel, xvals in [("exptime", by_pf["exptime_med"]),
                          ("median_level", by_pf["median_sb_med"]),
                          ("sqrt_level_over_exptime", np.sqrt(by_pf["median_sb_med"]/by_pf["exptime_med"])),
                          ("sqrt_level", np.sqrt(by_pf["median_sb_med"]))]:
        r, n = pearson(xvals, by_pf[ycol])
        scale_rows.append(dict(y=label, x=xlabel, pearson_r=r, ngroups=n))
scaling = pd.DataFrame(scale_rows)
scaling.to_csv(f"{W}/summary_scaling.csv", index=False)
print(scaling.to_string(index=False))

def save_fig(fig, path):
    dpi = 130
    while True:
        fig.savefig(path, dpi=dpi)
        sz = os.path.getsize(path)
        if sz <= 145000 or dpi <= 70:
            print(path, sz, "dpi", dpi); break
        dpi -= 20
    plt.close(fig)

# Fig1: per-detector normalised sigma; rho scatter; err vs sigma_global
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
x = np.arange(len(det_table))
ax.plot(x, det_table["sigma_hp_norm"], "o", ms=4, lw=1)
ax.axhline(1.0, color="gray", lw=0.8)
for _, r in det_table[det_table["descriptive_outlier"]].iterrows():
    ax.annotate(r["det"], (list(det_table["det"]).index(r["det"]), r["sigma_hp_norm"]), fontsize=7, xytext=(2, 4), textcoords="offset points")
ax.set_xticks(x[::2]); ax.set_xticklabels(det_table["det"][::2], rotation=60, fontsize=7)
ax.set_ylabel("sigma_hp / exposure median"); ax.set_title("A per-detector normalised sigma_hp"); ax.grid(True, alpha=0.25)
ax = axes[1]
ax.scatter(good["rho1_row"], good["rho1_col"], s=14, alpha=0.7, label="1026 F146")
lims = [-0.02, 0.08]
ax.plot(lims, lims, color="gray", lw=0.8); ax.set_xlim(lims); ax.set_ylim(lims)
ax.set_xlabel("lag-1 rho row"); ax.set_ylabel("lag-1 rho col"); ax.set_title("B per-detector lag-1 correlation"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7)
ax = axes[2]
ax.scatter(good["sigma_global_sb"], good["err_med_sb"], s=14, alpha=0.7, label="1026 F146")
lo = min(good["sigma_global_sb"].min(), good["err_med_sb"].min())*0.8; hi = max(good["sigma_global_sb"].max(), good["err_med_sb"].max())*1.25
ax.plot([lo, hi], [lo, hi], color="gray", lw=0.8); ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("global robust sigma (nJy/arcsec^2)"); ax.set_ylabel("median err (same units)"); ax.set_title("C pipeline err vs measured sigma"); ax.grid(True, which="both", alpha=0.25)
fig.suptitle("1026 readnoise (single F146 exposure): per-detector sigma, lag-1 rho, pipeline err check")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/readnoise_fig1.png")

# Fig2: per-detector sigma and spatial-band diagnostics
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
dnum = [int(str(d)[3:]) for d in det_table["det"]]
ax.plot(dnum, det_table["sigma_hp_sb"], "o-", ms=4, lw=1, label="sigma_hp")
ax.plot(dnum, det_table["sigma_global_sb"], "s-", ms=3, lw=0.8, label="sigma_global")
ax.set_xlabel("detector number"); ax.set_ylabel("robust sigma (nJy/arcsec^2)")
ax.set_title("A per-detector sigma (single exposure)"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7)
ax = axes[1]
for axis, lab in (("row", "row bands"), ("col", "col bands")):
    sub = bands_summ[bands_summ["axis"]==axis].sort_values("band")
    ax.errorbar(sub["band"], sub["sigma_ratio_med"], yerr=sub["sigma_ratio_mad"], marker="o", ms=3, lw=0.9, capsize=2, label=lab)
ax.axhline(1.0, color="gray", lw=0.8)
ax.set_xlabel("band (0-7 across trimmed grid)"); ax.set_ylabel("band sigma_hp / frame sigma_hp")
ax.set_title("B spatial-band sigma ratio"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7)
ax = axes[2]
for axis, lab in (("row", "row bands"), ("col", "col bands")):
    sub = bands_summ[bands_summ["axis"]==axis].sort_values("band")
    ax.errorbar(sub["band"], sub["rho1_row_med"], yerr=sub["rho1_row_mad"], marker="o", ms=3, lw=0.9, capsize=2, label=lab+" rho_row")
ax.axhline(0.0, color="gray", lw=0.8)
ax.set_xlabel("band (0-7)"); ax.set_ylabel("median lag-1 rho_row in band")
ax.set_title("C lag-1 rho_row by spatial band"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7)
fig.suptitle("1026 readnoise: per-detector sigma and row/column-band diagnostics (single F146 exposure)")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/readnoise_fig2.png")
print("SUMMARY_DONE")
