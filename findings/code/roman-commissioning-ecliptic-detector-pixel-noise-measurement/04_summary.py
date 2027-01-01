import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_eclipticreadnoise"
frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
bands = pd.read_csv(f"{W}/bands.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
print("frames", len(frames), "good", len(good), flush=True)
assert len(good) > 50, "too few good frames"
good["exptime"] = pd.to_numeric(good["exptime"], errors="coerce")
GROUP = ["prog","filt","exptime"]

def medmad(s):
    s = pd.to_numeric(s, errors="coerce").dropna()
    if len(s) == 0: return np.nan, np.nan, 0
    med = float(np.median(s)); mad = float(1.4826*np.median(np.abs(s-med)))
    return med, mad, len(s)

COLS = ("median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb",
        "sigma_diff1_row_sb","sigma_diff1_col_sb","sigma_diff2_row_sb","sigma_diff2_col_sb",
        "rho1_row","rho1_col","rho2_row","rho2_col","rho_fromdiff1_row","rho_fromdiff1_col",
        "err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","frac_base")

def group_rows(df, keys):
    rows = []
    for key, g in df.groupby(keys):
        if not isinstance(key, tuple): key = (key,)
        r = dict(zip(keys, list(key)))
        r["nframes"] = len(g); r["nexp"] = int(g["exp"].nunique())
        r["exptime_med"], _, _ = medmad(g["exptime"])
        for col in COLS:
            m, mad, n = medmad(g[col]); r[col+"_med"] = m; r[col+"_mad"] = mad
        ratio, _, _ = medmad(g["err_med_sb"] / g["sigma_global_sb"]); r["err_over_sigma_global_med"] = ratio
        ratio2, _, _ = medmad(g["sigma_hp_sb"] / g["sigma_global_sb"]); r["sigma_hp_over_global_med"] = ratio2
        r["sigma_diff_over_hp_row_med"], _, _ = medmad(g["sigma_diff1_row_sb"] / g["sigma_hp_sb"])
        r["sigma_diff_over_hp_col_med"], _, _ = medmad(g["sigma_diff1_col_sb"] / g["sigma_hp_sb"])
        rows.append(r)
    return pd.DataFrame(rows)

# Primary groups: (prog,filt,exptime) and (...,tier). Never pooled across exptime.
by_pfe = group_rows(good, GROUP).sort_values(GROUP)
by_pfe.to_csv(f"{W}/summary_by_prog_filter_exptime.csv", index=False)
print(by_pfe[["prog","filt","exptime_med","nframes","nexp","median_sb_med","sigma_hp_sb_med","rho1_row_med","rho1_col_med","err_over_sigma_global_med"]].to_string(index=False))
by_pfet = group_rows(good, GROUP+["tier"]).sort_values(GROUP+["tier"])
by_pfet.to_csv(f"{W}/summary_by_prog_filter_exptime_tier.csv", index=False)
print(by_pfet[["prog","filt","exptime_med","tier","nframes","median_sb_med","sigma_hp_sb_med","rho1_row_med"]].to_string(index=False))

# ---- pooled controls (null behaviour only, plus per-frame medians for the entry) ----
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
controls = pd.DataFrame(ctrl); controls.to_csv(f"{W}/summary_controls.csv", index=False)
print(controls.to_string(index=False))

# ---- per-detector: within-exposure normalised, evaluated within (prog,filt,exptime) ----
g = good.copy()
g["gkey"] = list(zip(g["prog"].astype(int), g["filt"], g["exptime"].round(5), g["exp"]))
exp_med = g.groupby("gkey")["sigma_hp_sb"].transform("median")
g["sigma_hp_norm"] = g["sigma_hp_sb"] / exp_med
rng = np.random.default_rng(20261214)
def det_spread(df, valcol):
    meds = df.groupby("det")[valcol].median()
    return float(np.std(meds.to_numpy(dtype=float))) if len(meds) > 2 else np.nan

rows = []
for key, sub in g.groupby(GROUP):
    spread_obs = det_spread(sub, "sigma_hp_norm"); spread_rho = det_spread(sub, "rho1_row")
    nulls = []; nulls_rho = []
    gg = sub[["tier","det","sigma_hp_norm","rho1_row"]].copy()
    for rep in range(999):
        perm = gg.copy()
        perm["det"] = perm.groupby(["tier"])["det"].transform(lambda s: rng.permutation(s.to_numpy()))
        nulls.append(det_spread(perm, "sigma_hp_norm")); nulls_rho.append(det_spread(perm, "rho1_row"))
    p99 = float(np.percentile(nulls, 99)); p99_rho = float(np.percentile(nulls_rho, 99))
    for det, dsub in sub.groupby("det"):
        m, mad, n = medmad(dsub["sigma_hp_norm"]); mr, madr, _ = medmad(dsub["rho1_row"])
        rows.append(dict(prog=int(key[0]), filt=key[1], exptime=float(key[2]), det=det, nframes=n,
                         sigma_hp_norm_med=m, sigma_hp_norm_mad=mad, rho1_row_med=mr, rho1_row_mad=madr,
                         spread_obs_sigma_norm=spread_obs, perm_p99_sigma_norm=p99,
                         spread_obs_rho=spread_rho, perm_p99_rho=p99_rho,
                         anomalous=bool(n >= 3 and abs(m-1.0) > 0.10 and spread_obs > p99)))
det_by_group = pd.DataFrame(rows).sort_values(GROUP+["det"])
det_by_group.to_csv(f"{W}/summary_per_detector_by_group.csv", index=False)
print(det_by_group[det_by_group["anomalous"]==True].to_string(index=False) if (det_by_group["anomalous"]==True).any() else "no anomalous detector under frozen rule")

# secondary overall per-detector table (norm ratios only; flags stay per-group)
rows = []
for det, sub in g.groupby("det"):
    m, mad, n = medmad(sub["sigma_hp_norm"]); mr, madr, _ = medmad(sub["rho1_row"])
    rows.append(dict(det=det, nframes=n, sigma_hp_norm_med=m, sigma_hp_norm_mad=mad, rho1_row_med=mr, rho1_row_mad=madr))
det_overall = pd.DataFrame(rows).sort_values("det"); det_overall.to_csv(f"{W}/summary_per_detector.csv", index=False)
print(det_overall.to_string(index=False))

# ---- bands: overall and by (prog,exptime) ----
bkeys = set(zip(good["prog"].astype(int), good["exp"], good["det"]))
bands["fkey"] = list(zip(bands["prog"].astype(int), bands["exp"], bands["det"]))
bg = bands[bands["fkey"].isin(bkeys)].copy()
merge = good[["prog","exp","det","sigma_hp_sb"]].rename(columns={"sigma_hp_sb": "frame_sigma_hp"})
bg = bg.merge(merge, on=["prog","exp","det"], how="inner")
bg["sigma_ratio"] = bg["sigma_hp_sb"] / bg["frame_sigma_hp"]
def band_rows(df, extra):
    out = []
    for keys, sub in df.groupby(extra + ["axis","band"]):
        if not isinstance(keys, tuple): keys = (keys,)
        r = dict(zip(extra+["axis","band"], list(keys)))
        for col in ("sigma_ratio","rho1_row","rho1_col","sigma_diff1_row_sb","sigma_diff1_col_sb"):
            m, mad, n = medmad(sub[col]); r[col+"_med"] = m; r[col+"_mad"] = mad; r["n"] = n
        out.append(r)
    return out
pd.DataFrame(band_rows(bg, [])).sort_values(["axis","band"]).to_csv(f"{W}/summary_bands.csv", index=False)
pd.DataFrame(band_rows(bg, ["prog","filt","tier"])).sort_values(["prog","filt","tier","axis","band"]).to_csv(f"{W}/summary_bands_by_group.csv", index=False)

# ---- frame anomalies within (prog,filt,exptime,tier) ----
anom = []
for col in ("sigma_hp_sb", "rho1_row"):
    for key, sub in good.groupby(GROUP+["tier"]):
        vals = pd.to_numeric(sub[col], errors="coerce").dropna()
        if len(vals) < 3: continue
        med = float(np.median(vals)); mad = float(1.4826*np.median(np.abs(vals-med)))
        if mad <= 0 or not np.isfinite(mad): continue
        z = (sub[col] - med) / mad
        for _, r in sub[np.abs(z) > 5].iterrows():
            anom.append(dict(prog=int(key[0]), filt=key[1], exptime=float(key[2]), tier=key[3], exp=r["exp"], det=r["det"],
                             quantity=col, value=float(r[col]), group_median=med, group_mad=mad, robust_z=float(z.loc[r.name])))
anom_df = pd.DataFrame(anom, columns=["prog","filt","exptime","tier","exp","det","quantity","value","group_median","group_mad","robust_z"]); anom_df.to_csv(f"{W}/anomalies_frames_robustz5.csv", index=False)
print(f"frame anomalies robustz>5: {len(anom_df)}")

# ---- 1020 paired exposure-time contrast per filter (120 s vs 307 s) ----
paired = []
p1020 = by_pfe[by_pfe["prog"]==1020]
for filt, sub in p1020.groupby("filt"):
    if sub["exptime_med"].nunique() < 2: continue
    lo = sub[sub["exptime_med"] < 200].iloc[0]; hi = sub[sub["exptime_med"] > 200].iloc[0]
    paired.append(dict(filt=filt, exptime_lo=float(lo["exptime_med"]), exptime_hi=float(hi["exptime_med"]),
                       sigma_hp_lo=float(lo["sigma_hp_sb_med"]), sigma_hp_hi=float(hi["sigma_hp_sb_med"]),
                       sigma_hp_lo_over_hi=float(lo["sigma_hp_sb_med"]/hi["sigma_hp_sb_med"]),
                       level_lo=float(lo["median_sb_med"]), level_hi=float(hi["median_sb_med"]),
                       level_lo_over_hi=float(lo["median_sb_med"]/hi["median_sb_med"]),
                       rho_row_lo=float(lo["rho1_row_med"]), rho_row_hi=float(hi["rho1_row_med"]),
                       err_ratio_lo=float(lo["err_over_sigma_global_med"]), err_ratio_hi=float(hi["err_over_sigma_global_med"]),
                       n_lo=int(lo["nframes"]), n_hi=int(hi["nframes"])))
paired_df = pd.DataFrame(paired, columns=["filt","exptime_lo","exptime_hi","sigma_hp_lo","sigma_hp_hi","sigma_hp_lo_over_hi","level_lo","level_hi","level_lo_over_hi","rho_row_lo","rho_row_hi","err_ratio_lo","err_ratio_hi","n_lo","n_hi"]); paired_df.to_csv(f"{W}/summary_paired_exptime_1020.csv", index=False)
print(paired_df.to_string(index=False) if len(paired_df) else "no paired 1020 groups")

# ---- scaling (descriptive over (prog,filt,exptime) group medians; also 1020-only) ----
def pearson(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    if ok.sum() < 4: return np.nan, int(ok.sum())
    return float(np.corrcoef(a[ok], b[ok])[0, 1]), int(ok.sum())
scale_rows = []
base = by_pfe.copy()
for scope, sub in [("all_groups", base), ("prog1020_only", base[base["prog"]==1020]), ("prog1083_only", base[base["prog"]==1083])]:
    for label, ycol in [("sigma_hp", "sigma_hp_sb_med"), ("sigma_diff1_row", "sigma_diff1_row_sb_med"),
                        ("rho1_row", "rho1_row_med"), ("err_med", "err_med_sb_med")]:
        for xlabel, xvals in [("exptime", sub["exptime_med"]), ("median_level", sub["median_sb_med"]),
                              ("sqrt_level_over_exptime", np.sqrt(sub["median_sb_med"]/sub["exptime_med"])),
                              ("sqrt_level", np.sqrt(sub["median_sb_med"]))]:
            r, n = pearson(xvals, sub[ycol])
            scale_rows.append(dict(scope=scope, y=label, x=xlabel, pearson_r=r, ngroups=n))
scaling = pd.DataFrame(scale_rows); scaling.to_csv(f"{W}/summary_scaling.csv", index=False)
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

cols_prog = {1020: "#d1495b", 1083: "#257de0"}
fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
ax = axes[0]
x = np.arange(len(det_overall))
ax.errorbar(x, det_overall["sigma_hp_norm_med"], yerr=det_overall["sigma_hp_norm_mad"], fmt="o", ms=3, lw=0.8, capsize=2)
ax.axhline(1.0, color="gray", lw=0.8)
ax.set_xticks(x[::2]); ax.set_xticklabels(det_overall["det"][::2], rotation=60, fontsize=7)
ax.set_ylabel("sigma_hp / exposure median"); ax.set_title("A per-detector normalised sigma_hp (all groups)"); ax.grid(True, alpha=0.25)
ax = axes[1]
for (prog, exptime), sub in good.groupby(["prog","exptime"]):
    ax.scatter(sub["rho1_row"], sub["rho1_col"], s=6, alpha=0.6, label=f"{int(prog)} {float(exptime):.0f}s", color=cols_prog.get(int(prog)))
lims = [-0.02, 0.65]
ax.plot(lims, lims, color="gray", lw=0.8); ax.set_xlim(lims); ax.set_ylim(lims)
ax.set_xlabel("lag-1 rho row"); ax.set_ylabel("lag-1 rho col"); ax.set_title("B per-frame lag-1 correlation"); ax.grid(True, alpha=0.25); ax.legend(fontsize=7, title="prog exptime")
ax = axes[2]
for (prog, exptime), sub in good.groupby(["prog","exptime"]):
    ax.scatter(sub["sigma_global_sb"], sub["err_med_sb"], s=6, alpha=0.6, label=f"{int(prog)} {float(exptime):.0f}s", color=cols_prog.get(int(prog)))
lo = min(good["sigma_global_sb"].min(), good["err_med_sb"].min())*0.8; hi = max(good["sigma_global_sb"].max(), good["err_med_sb"].max())*1.25
ax.plot([lo, hi], [lo, hi], color="gray", lw=0.8); ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("global robust sigma (nJy/arcsec^2)"); ax.set_ylabel("median err (same units)"); ax.set_title("C pipeline err vs measured sigma"); ax.grid(True, which="both", alpha=0.25)
fig.suptitle("Ecliptic 1020/1083 readnoise: per-detector sigma, lag-1 rho (row vs col), pipeline err check")
fig.tight_layout(rect=[0,0,1,0.92]); save_fig(fig, f"{W}/eclipticreadnoise_fig1.png")

fig, axes = plt.subplots(1, 3, figsize=(11, 3.8), sharey=False)
markers = {1020: "o", 1083: "s"}
for j, (col, ylab, title) in enumerate([
        ("sigma_hp_sb_med", "median sigma_hp (nJy/arcsec^2)", "A sigma_hp vs exptime"),
        ("sigma_diff_over_hp_row_med", "sigma_diff1_row / sigma_hp", "B pair-difference ratio vs exptime"),
        ("rho1_row_med", "median lag-1 rho row", "C lag-1 rho row vs exptime")]):
    ax = axes[j]
    for prog, sub in by_pfe.groupby("prog"):
        ax.scatter(sub["exptime_med"], sub[col], marker=markers.get(int(prog),"o"), s=42, label=str(int(prog)), color=cols_prog.get(int(prog)))
    ax.set_xscale("log"); ax.set_xlabel("exposure time (s)"); ax.set_ylabel(ylab); ax.set_title(title); ax.grid(True, which="both", alpha=0.25)
    if j == 1: ax.axhline(1.0, color="gray", lw=0.8)
    if j == 2: ax.axhline(0.0, color="gray", lw=0.8)
axes[0].legend(fontsize=7, title="program")
fig.suptitle("Ecliptic 1020/1083: per-(program,filter,exptime) medians vs exposure time (one point per group)")
fig.tight_layout(rect=[0,0,1,0.92]); save_fig(fig, f"{W}/eclipticreadnoise_fig2.png")
print("SUMMARY_DONE")
