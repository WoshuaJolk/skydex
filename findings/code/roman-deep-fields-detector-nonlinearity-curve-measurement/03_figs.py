#!/usr/bin/env python3
"""Figures for muse_nonlindeep (frozen RULES). PNG <=150 KB each. Kurn, 1 worker (short step)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_nonlindeep"
SK = "skydex/muse_nonlindeep/roman-deep-fields-detector-nonlinearity-curve-measurement"
os.makedirs(SK, exist_ok=True)
binned = pd.read_csv(f"{WORK}/binned_medians.csv", dtype={"prog": str})
pooled = pd.read_csv(f"{WORK}/curvature_pooled.csv", dtype={"prog": str})
diag = pd.read_csv(f"{WORK}/bright_excess_diag.csv", dtype={"prog": str})

# fig1: binned medians per prog (bins 17-21 only; 21-22 truncation-affected, in tables)
fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
p = binned[(binned["det"] == -1) & (binned["bin_lo"] < 21)]
for ax, prog in zip(axes, ["1049", "1062", "1084"]):
    for filt, g in p[p["prog"] == prog].groupby("filt"):
        g = g.sort_values("bin_lo")
        ax.errorbar(g["bin_lo"] + 0.5, g["median"], yerr=g["se"], marker="o", ms=4, lw=1.2, label=filt)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_title(f"Program {prog}"); ax.set_xlabel("Gaia-predicted Roman mag")
    ax.set_xlim(16.8, 21.2); ax.grid(alpha=0.3); ax.legend(fontsize=7, ncol=2)
axes[0].set_ylabel("median r = mag_obs - mag_pred (mag)")
fig.suptitle("Residual vs Gaia-predicted magnitude, pooled per (program, filter)\nbins 21-22 excluded (sample truncation, see tables)")
fig.tight_layout()
fig.savefig(f"{SK}/fig_binned.png", dpi=130)
plt.close(fig)

# fig2: pooled q per group with scramble SD
fig, ax = plt.subplots(figsize=(9, 3.8))
pp = pooled.copy()
pp["lab"] = pp["prog"].astype(str) + " " + pp["filt"]
pp = pp.sort_values("q")
ax.errorbar(pp["q"], range(len(pp)), xerr=pp["scr_sd"], fmt="o", ms=4, lw=1, color="#257de0")
ax.axvline(0, color="k", lw=0.8)
for i, (_, r) in enumerate(pp.iterrows()):
    ax.text(r["q"] + 0.004, i, r["lab"], va="center", fontsize=8)
ax.set_yticks([])
ax.set_xlabel("pooled quadratic curvature q (mag per mag^2), fit domain mag_pred 17-21; bars = scramble SD (200 perms)")
ax.set_title("Curvature q per (program, filter), pooled over detectors")
ax.grid(alpha=0.3, axis="x")
fig.tight_layout()
fig.savefig(f"{SK}/fig_q.png", dpi=130)
plt.close(fig)

# fig3: bright excess diagnostic (A4 linear extrapolation)
fig, ax = plt.subplots(figsize=(9, 3.8))
d = diag.copy()
d["lab"] = d["prog"].astype(str) + " " + d["filt"]
rows = []
for _, r in d.iterrows():
    if pd.notna(r.get("excess_18_19")):
        rows.append((r["lab"] + " [18,19)", r["excess_18_19"], r["se_18_19"]))
    if pd.notna(r.get("excess_17_18")):
        rows.append((r["lab"] + " [17,18)", r["excess_17_18"], r["se_17_18"]))
rows.sort(key=lambda t: t[1])
ax.errorbar([t[1] for t in rows], range(len(rows)), xerr=[t[2] for t in rows], fmt="o", ms=4, lw=1, color="#257de0")
ax.axvline(0, color="k", lw=0.8)
for i, t in enumerate(rows):
    ax.text(t[1] - 0.01, i, t[0], va="center", ha="right", fontsize=8)
ax.set_yticks([])
ax.set_xlabel("bright-end excess r (mag): observed minus faint-linear extrapolation; positive = flux suppression")
ax.set_title("A4 diagnostic: bright-end excess beyond the faint-end relation")
ax.grid(alpha=0.3, axis="x")
fig.tight_layout()
fig.savefig(f"{SK}/fig_excess.png", dpi=130)
plt.close(fig)
for f in ["fig_binned.png", "fig_q.png", "fig_excess.png"]:
    print(f, os.path.getsize(f"{SK}/{f}"))
print("FIGS_DONE")
