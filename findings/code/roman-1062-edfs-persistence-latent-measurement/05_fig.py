"""05_fig.py — figures for the 1062 persistence measurement.
NOTE (RULES): the agent cannot view images; figures are verified by file size and
the numeric tables only; the coordinator views them via scp.
fig_decay.png   : latent fraction R vs predecessor AB bin, lags 1/2/far-lag + shifted control
fig_detector.png: per-detector lag-1 latent fraction with pooled band
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.environ.get("SKY_ROOT", "."); W = ROOT + "/work/muse_edfpersistence/"
T = pd.read_csv(W + "targets.csv"); M = pd.read_csv(W + "measurements.csv")
A = M[M.kind == "target"].merge(T, left_on="target_row", right_index=True, suffixes=("", "_t"), how="left")
A["ratio"] = A.flux02 / A.kron; A["ratio_err"] = A.err02 / A.kron
lag1c = A[(A.lag == 1) & (A["shift"] == "centre")][["target_row", "flux02"]].rename(columns={"flux02": "f1"})
A = A.merge(lag1c, on="target_row", how="left")
A["interv_bad"] = (A.lag >= 2) & (A.f1 > 0.005 * A.kron)
m = (A.ndq == 0) & np.isfinite(A.flux02) & (A.edge == 0) & ~A.contam1.fillna(False).astype(bool)
m &= ~A.contam2.fillna(False).astype(bool) if "contam2" in A else True
m &= ~A.interv_cat.fillna(False).astype(bool) if "interv_cat" in A else True
m &= ~A.contamF.fillna(False).astype(bool) if "contamF" in A else True
m &= ~A.interv_bad.fillna(False).astype(bool)
C = A[m].copy()
cen = C[C["shift"] == "centre"]
def wstat(df):
    d = df[np.isfinite(df.ratio) & np.isfinite(df.ratio_err) & (df.ratio_err > 0)]
    if len(d) == 0: return (np.nan,)*7
    w = 1 / d.ratio_err.to_numpy()**2; x = d.ratio.to_numpy()
    wm = np.sum(w * x) / np.sum(w); we = np.sqrt(1 / np.sum(w))
    rng = np.random.default_rng(20261214); boots = []
    for _ in range(200):
        idx = rng.integers(0, len(x), len(x)); boots.append(np.sum(w[idx] * x[idx]) / np.sum(w[idx]))
    return wm, we, float(np.std(boots)), float(np.median(x)), *np.percentile(x, [16, 84]), len(d)
BINS = ["-99-15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
for lag, lab, col in [(1, "lag1 (next exp)", "C0"), (2, "lag2 (exp+2)", "C1"), (3, "far-lag (>=5 exp later)", "C2")]:
    g = cen[(cen.lag == lag) & (cen.ab <= 21)]
    pts = []
    for bb in BINS:
        gg = g[g.ab_bin == bb]
        if len(gg) >= 10:
            wm, we, be, med, p16, p84, n = wstat(gg)
            pts.append((np.median(gg.ab), wm, max(we, be)))
    if pts:
        x, y, e = zip(*pts)
        axes[0].errorbar(x, y, yerr=e, marker="o", capsize=3, label=lab, color=col)
# shifted control band (lag1)
g = C[(C.lag == 1) & (C["shift"].isin(["shiftA", "shiftB"])) & (C.ab <= 19)]
wm, we, be, med, p16, p84, n = wstat(g)
axes[0].axhspan(wm - 3 * max(we, be), wm + 3 * max(we, be), color="0.7", alpha=0.5,
                label="shifted controls (3$\\sigma$)")
axes[0].set_yscale("log"); axes[0].set_xlabel("predecessor AB (kron) bin median")
axes[0].set_ylabel("latent flux / predecessor kron flux")
axes[0].set_title("Roman WFI program 1062 (EDFS): persistence latent fraction")
axes[0].legend(fontsize=8); axes[0].grid(alpha=.3)
pool = cen[(cen.lag == 1) & (cen.ab <= 19)]
wm, we, be, med, p16, p84, n = wstat(pool)
for det, g in pool.groupby("det"):
    if len(g) >= 30:
        wmd, wed, bed, _, _, _, _ = wstat(g)
        axes[1].errorbar(det, wmd, yerr=max(wed, bed), marker="o", capsize=2, color="C0")
axes[1].axhline(wm, color="k", lw=1)
axes[1].axhspan(wm - max(we, be), wm + max(we, be), color="0.8", alpha=0.6)
axes[1].set_yscale("log"); axes[1].set_xlabel("WFI detector"); axes[1].set_ylabel("lag1 ratio AB<=19")
axes[1].set_title("per-detector lag-1 latent fraction (all filters)")
axes[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(W + "fig_decay.png", dpi=120); plt.close(fig)
fig2, ax = plt.subplots(figsize=(6.5, 4.0))
labs, vals, errs, cols = [], [], [], []
for lag, lab, col in [(1, "lag1", "C0"), (2, "lag2", "C1"), (3, "far-lag", "C2")]:
    g = cen[(cen.lag == lag) & (cen.ab <= 19)]
    wm, we, be, med, p16, p84, n = wstat(g)
    if not np.isfinite(wm):
        continue
    labs.append("%s (n=%d)" % (lab, int(n))); vals.append(wm); errs.append(max(we, be)); cols.append(col)
g = C[(C.lag == 1) & (C["shift"].isin(["shiftA", "shiftB"])) & (C.ab <= 19)]
wm, we, be, med, p16, p84, n = wstat(g)
if np.isfinite(wm):
    labs.append("shifted ctrl (n=%d)" % int(n)); vals.append(wm); errs.append(max(we, be)); cols.append("0.5")
ax.bar(range(len(vals)), vals, yerr=errs, color=cols, capsize=4)
ax.set_xticks(range(len(vals))); ax.set_xticklabels(labs, fontsize=8)
ax.set_yscale("symlog", linthresh=1e-6)
ax.set_ylabel("weighted-mean latent fraction (AB<=19)")
ax.set_title("1062 latent fraction per lag vs controls")
ax.grid(alpha=.3, axis="y")
fig2.tight_layout(); fig2.savefig(W + "fig_lags.png", dpi=120); plt.close(fig2)
for f in ("fig_decay.png", "fig_lags.png"):
    p = W + f
    print(f, os.path.getsize(p) if os.path.exists(p) else "MISSING", "bytes")
