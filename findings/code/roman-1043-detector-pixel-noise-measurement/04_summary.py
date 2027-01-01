import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1043readnoise"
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

COLS = ("median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb",
        "sigma_diff1_row_sb","sigma_diff1_col_sb","sigma_diff2_row_sb","sigma_diff2_col_sb",
        "rho1_row","rho1_col","rho2_row","rho2_col","rho_fromdiff1_row","rho_fromdiff1_col",
        "err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","frac_base")

def grouped(groupcols, fname, extra_keys=("prog",)):
    rows = []
    for keys, g in good.groupby(groupcols):
        if not isinstance(keys, tuple): keys = (keys,)
        r = dict(zip(groupcols, list(keys)))
        r.update(dict(nframes=len(g), nexp=int(g["exp"].nunique())))
        r["exptime_med"], _, _ = medmad(g["exptime"])
        for col in COLS:
            m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
        ratio, _, _ = medmad(g["err_med_sb"] / g["sigma_global_sb"]); r["err_over_sigma_global_med"] = ratio
        r["sigma_diff_over_hp_row_med"], _, _ = medmad(g["sigma_diff1_row_sb"] / g["sigma_hp_sb"])
        r["sigma_diff_over_hp_col_med"], _, _ = medmad(g["sigma_diff1_col_sb"] / g["sigma_hp_sb"])
        rows.append(r)
    df = pd.DataFrame(rows).sort_values(groupcols)
    df.to_csv(f"{W}/{fname}", index=False)
    print(fname); print(df.to_string(index=False))
    return df

by_epoch = grouped(["tier"], "summary_by_epoch.csv")
by_filt = grouped(["filt"], "summary_by_filter.csv")
by_ef = grouped(["tier","filt"], "summary_by_epoch_filter.csv")

rows = []
for (tier, filt, exp), g in good.groupby(["tier","filt","exp"]):
    r = dict(tier=tier, filt=filt, exp=exp, nframes=len(g), exptime=float(g["exptime"].iloc[0]),
             start=str(g["start"].iloc[0]), mjd_mid=float(np.median(g["mjd_mid"])))
    for col in COLS:
        m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
    rows.append(r)
by_exp = pd.DataFrame(rows).sort_values(["tier","filt","mjd_mid"])
by_exp.to_csv(f"{W}/summary_by_exposure.csv", index=False)
print(by_exp[["tier","filt","exp","nframes","median_sb_med","sigma_hp_sb_med","rho1_row_med"]].to_string(index=False))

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

g = good.copy()
exp_med = g.groupby(["exp"])["sigma_hp_sb"].transform("median")
g["sigma_hp_norm"] = g["sigma_hp_sb"] / exp_med
rng = np.random.default_rng(20261213)
def det_spread(df, valcol="sigma_hp_norm"):
    meds = df.groupby("det")[valcol].median()
    return float(np.std(meds.to_numpy(dtype=float))) if len(meds) > 2 else np.nan, meds
spread_obs, det_meds = det_spread(g)
spread_rho_obs, det_rho_meds = det_spread(g, "rho1_row")
TIERS = ["e0","e1","e2"]
null_spreads = []; null_rho = []; null_by_epoch = {t: [] for t in TIERS}
gg = g[["tier","det","sigma_hp_norm","rho1_row"]].copy()
for rep in range(999):
    perm = gg.copy()
    perm["det"] = perm.groupby(["tier"])["det"].transform(lambda s: rng.permutation(s.to_numpy()))
    s1, _ = det_spread(perm); null_spreads.append(s1)
    s2, _ = det_spread(perm, "rho1_row"); null_rho.append(s2)
    for tier in TIERS:
        se, _ = det_spread(perm[perm["tier"]==tier]); null_by_epoch[tier].append(se)
null_spreads = np.array(null_spreads); null_rho = np.array(null_rho)
p99 = float(np.percentile(null_spreads, 99)); p99_rho = float(np.percentile(null_rho, 99))
epoch_spread = {}
for tier in TIERS:
    sub = g[g["tier"]==tier]
    s_obs, _ = det_spread(sub)
    epoch_spread[tier] = dict(spread_obs=s_obs, perm_p99=float(np.percentile(null_by_epoch[tier], 99)))
rows = []; rows_epoch = []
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
    per = {}
    for tier in TIERS:
        mt, madt, nt = medmad(sub[sub["tier"]==tier]["sigma_hp_norm"])
        per[tier] = (mt, madt, nt)
    def diff(a, b):
        return (per[a][0] - per[b][0]) if np.isfinite(per[a][0]) and np.isfinite(per[b][0]) else np.nan
    d10, d21, d20 = diff("e1","e0"), diff("e2","e1"), diff("e2","e0")
    unstable = bool(any(np.isfinite(x) and abs(x) > 0.10 for x in (d10, d21, d20)))
    rows_epoch.append(dict(det=det,
                           norm_e0_med=per["e0"][0], norm_e0_mad=per["e0"][1], n_e0=per["e0"][2],
                           norm_e1_med=per["e1"][0], norm_e1_mad=per["e1"][1], n_e1=per["e1"][2],
                           norm_e2_med=per["e2"][0], norm_e2_mad=per["e2"][1], n_e2=per["e2"][2],
                           norm_e1_minus_e0=d10, norm_e2_minus_e1=d21, norm_e2_minus_e0=d20,
                           epoch_unstable=unstable,
                           spread_obs_e0=epoch_spread["e0"]["spread_obs"], perm_p99_e0=epoch_spread["e0"]["perm_p99"],
                           spread_obs_e1=epoch_spread["e1"]["spread_obs"], perm_p99_e1=epoch_spread["e1"]["perm_p99"],
                           spread_obs_e2=epoch_spread["e2"]["spread_obs"], perm_p99_e2=epoch_spread["e2"]["perm_p99"]))
det_table = pd.DataFrame(rows).sort_values("det")
det_table.to_csv(f"{W}/summary_per_detector.csv", index=False)
det_epoch = pd.DataFrame(rows_epoch).sort_values("det")
det_epoch.to_csv(f"{W}/summary_per_detector_epoch.csv", index=False)
print(det_table.to_string(index=False))
print(det_epoch.to_string(index=False))
print(f"PERM sigma spread obs={spread_obs:.5g} p99={p99:.5g}; rho spread obs={spread_rho_obs:.5g} p99={p99_rho:.5g}")
print("epoch spreads", epoch_spread)

bkeys = set(zip(good["exp"], good["det"]))
bands["fkey"] = list(zip(bands["exp"], bands["det"]))
bg = bands[bands["fkey"].isin(bkeys)].copy()
merge = good[["exp","det","sigma_hp_sb"]].rename(columns={"sigma_hp_sb": "frame_sigma_hp"})
bg = bg.merge(merge, on=["exp","det"], how="inner")
bg["sigma_ratio"] = bg["sigma_hp_sb"] / bg["frame_sigma_hp"]
def band_rows(df, extra):
    out = []
    for keys, sub in df.groupby(extra + ["axis", "band"]):
        if not isinstance(keys, tuple): keys = (keys,)
        r = dict(zip(extra + ["axis", "band"], list(keys)))
        for col in ("sigma_ratio","rho1_row","rho1_col","sigma_diff1_row_sb","sigma_diff1_col_sb"):
            m, mad, n = medmad(sub[col]); r[col+"_med"] = m; r[col+"_mad"] = mad; r["n"] = n
        out.append(r)
    return out
bands_summ = pd.DataFrame(band_rows(bg, [])).sort_values(["axis","band"])
bands_summ.to_csv(f"{W}/summary_bands.csv", index=False)
bands_epoch = pd.DataFrame(band_rows(bg, ["tier"])).sort_values(["tier","axis","band"])
bands_epoch.to_csv(f"{W}/summary_bands_by_epoch.csv", index=False)
print(bands_summ.to_string(index=False))

anom = []
for col in ("sigma_hp_sb", "rho1_row"):
    for (tier, filt), sub in good.groupby(["tier","filt"]):
        med = float(np.median(sub[col].dropna())); mad = float(1.4826*np.median(np.abs(sub[col].dropna()-med)))
        if mad <= 0 or not np.isfinite(mad): continue
        z = (sub[col] - med) / mad
        hit = sub[np.abs(z) > 5]
        for _, r in hit.iterrows():
            anom.append(dict(tier=tier, filt=filt, exp=r["exp"], det=r["det"],
                             quantity=col, value=float(r[col]), group_median=med, group_mad=mad, robust_z=float(z.loc[r.name])))
anom_df = pd.DataFrame(anom)
anom_df.to_csv(f"{W}/anomalies_frames_robustz5.csv", index=False)
print(f"frame anomalies robustz>5 within tierxfilt: {len(anom_df)}")

def pearson(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 4: return np.nan, int(ok.sum())
    return float(np.corrcoef(a[ok], b[ok])[0, 1]), int(ok.sum())
scale_rows = []
for label, ycol in [("sigma_hp", "sigma_hp_sb_med"), ("sigma_diff1_row", "sigma_diff1_row_sb_med"),
                    ("rho1_row", "rho1_row_med"), ("err_med", "err_med_sb_med")]:
    for xlabel, xvals in [("median_level", by_exp["median_sb_med"]),
                          ("sqrt_level_over_exptime", np.sqrt(by_exp["median_sb_med"]/by_exp["exptime"])),
                          ("sqrt_level", np.sqrt(by_exp["median_sb_med"])),
                          ("mjd_mid", by_exp["mjd_mid"])]:
        r, n = pearson(xvals, by_exp[ycol])
        scale_rows.append(dict(y=label, x=xlabel, pearson_r=r, ngroups=n))
scaling = pd.DataFrame(scale_rows)
scaling.to_csv(f"{W}/summary_scaling.csv", index=False)
print(scaling.to_string(index=False))

er = {}
be = by_epoch.set_index("tier")
for col in ("sigma_hp_sb_med","sigma_global_sb_med","median_sb_med","rho1_row_med","rho1_col_med"):
    if "e0" in be.index and "e1" in be.index:
        er[col+"_e1_over_e0"] = float(be.loc["e1", col] / be.loc["e0", col]) if be.loc["e0", col] else np.nan
    if "e1" in be.index and "e2" in be.index:
        er[col+"_e2_over_e1"] = float(be.loc["e2", col] / be.loc["e1", col]) if be.loc["e1", col] else np.nan
    if "e0" in be.index and "e2" in be.index:
        er[col+"_e2_over_e0"] = float(be.loc["e2", col] / be.loc["e0", col]) if be.loc["e0", col] else np.nan
pd.DataFrame([er]).to_csv(f"{W}/summary_epoch_ratios.csv", index=False)
print("epoch ratios", er)
print("epoch-unstable detectors:", det_epoch[det_epoch["epoch_unstable"]]["det"].tolist())
for a, b in [("norm_e1_minus_e0","e1-e0"), ("norm_e2_minus_e1","e2-e1"), ("norm_e2_minus_e0","e2-e0")]:
    print(b, "paired median", float(np.median(det_epoch[a])), "n positive", int((det_epoch[a]>0).sum()), "of", len(det_epoch))

def save_fig(fig, path):
    dpi = 130
    while True:
        fig.savefig(path, dpi=dpi)
        sz = os.path.getsize(path)
        if sz <= 145000 or dpi <= 70:
            print(path, sz, "dpi", dpi); break
        dpi -= 20
    plt.close(fig)

cols = {"e0": "#257de0", "e1": "#2ca25f", "e2": "#d1495b"}
filt_cols = {"F062": "#d1495b", "F158": "#257de0", "F213": "#2ca25f"}
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
x = np.arange(len(det_epoch))
for k, tier in enumerate(TIERS):
    colm = f"norm_{tier}_med"; madm = f"norm_{tier}_mad"
    ax.errorbar(x + (k-1)*0.18, det_epoch[colm], yerr=det_epoch[madm], fmt="o" if k==0 else ("s" if k==1 else "^"),
                ms=3, lw=0.8, capsize=2, label=tier, color=cols[tier])
ax.axhline(1.0, color="gray", lw=0.8)
for _, r in det_epoch[det_epoch["epoch_unstable"]].iterrows():
    ax.annotate(r["det"], (list(det_epoch["det"]).index(r["det"]), max(r["norm_e0_med"], r["norm_e1_med"], r["norm_e2_med"])), fontsize=6, xytext=(2, 4), textcoords="offset points")
ax.set_xticks(x[::2]); ax.set_xticklabels(det_epoch["det"][::2], rotation=60, fontsize=7)
ax.set_ylabel("sigma_hp / exposure median"); ax.set_title("A per-detector normalised sigma_hp by epoch"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7)
ax = axes[1]
for filt, sub in good.groupby("filt"):
    ax.scatter(sub["rho1_row"], sub["rho1_col"], s=8, alpha=0.6, label=filt, color=filt_cols.get(filt))
lims = [min(-0.02, float(good["rho1_row"].min())*1.2), max(0.10, float(good["rho1_row"].max())*1.2)]
ax.plot(lims, lims, color="gray", lw=0.8); ax.set_xlim(lims); ax.set_ylim(lims)
ax.set_xlabel("lag-1 rho row"); ax.set_ylabel("lag-1 rho col"); ax.set_title("B per-frame lag-1 correlation"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7, title="filter")
ax = axes[2]
for filt, sub in good.groupby("filt"):
    ax.scatter(sub["sigma_global_sb"], sub["err_med_sb"], s=8, alpha=0.6, label=filt, color=filt_cols.get(filt))
lo = min(good["sigma_global_sb"].min(), good["err_med_sb"].min())*0.8; hi = max(good["sigma_global_sb"].max(), good["err_med_sb"].max())*1.25
ax.plot([lo, hi], [lo, hi], color="gray", lw=0.8); ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("global robust sigma (nJy/arcsec^2)"); ax.set_ylabel("median err (same units)"); ax.set_title("C pipeline err vs measured sigma"); ax.grid(True, which="both", alpha=0.25); ax.legend(fontsize=7, title="filter")
fig.suptitle("1043 readnoise: per-detector sigma by epoch, lag-1 rho (row vs col), pipeline err check")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/readnoise1043_fig1.png")

by_exp["diff_ratio_row"] = by_exp["sigma_diff1_row_sb_med"] / by_exp["sigma_hp_sb_med"]
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), sharey=False)
for j, (col, ylab, title) in enumerate([
        ("sigma_hp_sb_med", "median sigma_hp (nJy/arcsec^2)", "A sigma_hp vs level"),
        ("diff_ratio_row", "sigma_diff1_row / sigma_hp", "B pair-difference ratio vs level"),
        ("rho1_row_med", "median lag-1 rho row", "C lag-1 rho row vs level")]):
    ax = axes[j]
    for filt, sub in by_exp.groupby("filt"):
        ax.plot(sub["median_sb_med"], sub[col], marker="o", ms=4, lw=1.0, label=filt, color=filt_cols.get(filt))
    ax.set_xscale("log"); ax.set_xlabel("median level (nJy/arcsec^2)"); ax.set_ylabel(ylab); ax.set_title(title); ax.grid(True, which="both", alpha=0.25)
    if j == 1: ax.axhline(1.0, color="gray", lw=0.8)
    if j == 2: ax.axhline(0.0, color="gray", lw=0.8)
axes[0].legend(fontsize=7, title="filter")
fig.suptitle("1043 readnoise: per-exposure medians vs level (9 exposures)")
fig.tight_layout(rect=[0,0,1,0.92])
save_fig(fig, f"{W}/readnoise1043_fig2.png")
print("SUMMARY_DONE")
