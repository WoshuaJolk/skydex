#!/usr/bin/env python3
"""Figures (RULES.md): per-detector net rates by date; sig-bin real vs
inverted. PNGs <=150 KB, viewed after generation."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_m13cosmic"
df = pd.read_csv(f"{WORK}/per_detexp.csv")
rates = pd.read_csv(f"{WORK}/rates.csv")

# Fig1 per-detector net rates
fig, ax = plt.subplots(figsize=(10, 4.2))
x = np.arange(1, 19); w = 0.38
for date, col, lab in [(0, "#2166ac", "date 0 (2026-10-02)"), (1, "#d95f02", "date 1 (2026-11-04)")]:
    sub = rates[(rates.date == date) & rates.det.notna()].sort_values("det")
    ax.errorbar(sub.det - w / 2 if date == 0 else sub.det + w / 2, sub.net_rate,
                yerr=sub.err_rate, fmt="o", ms=4, lw=1, capsize=2, color=col, label=lab)
ax.set_ylim(-0.15, 6.0)
ax.annotate("det 2, date 0: 2.994\n(core detector,\ncrowded-field population)", xy=(1.81, 2.994), xytext=(3.2, 1.2),
            fontsize=8, color="#2166ac", arrowprops=dict(arrowstyle="->", color="#2166ac", lw=1))
ax.axhline(0, color="k", lw=0.8)
ax.set_yscale("symlog", linthresh=0.01)
ax.set_xlabel("WFI detector number")
ax.set_ylabel("Net sharp events per $10^6$ pixel-s")
ax.set_title("M13 (1055) F146 staring: net sharp single-pixel rate by detector and date\n(point = pooled rate over the 6 exposures of its date; error = Poisson sqrt(N_real+N_inv))")
ax.legend(frameon=False, fontsize=9)
ax.set_xticks(range(1, 19))
fig.tight_layout()
fig.savefig(f"{WORK}/fig_perdetector.png", dpi=130)
plt.close(fig)

# Fig2 sig bins real vs inverted per date
fig, axes = plt.subplots(1, 2, figsize=(10, 4.0), sharey=True)
bins = ["12-20", "20-40", "40-100", ">100"]
for ax, date in zip(axes, (0, 1)):
    g = df[df.date == date]
    rb = np.array([list(map(int, s.split(";"))) for s in g.sig_bins]).sum(axis=0)
    ib = np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins]).sum(axis=0)
    xx = np.arange(4)
    ax.bar(xx - 0.2, rb, 0.4, color="#2166ac", label="real")
    ax.bar(xx + 0.2, ib, 0.4, color="#d95f02", label="inverted")
    ax.set_yscale("log")
    ax.set_xticks(xx); ax.set_xticklabels(bins)
    ax.set_title(f"date {date}")
    ax.set_xlabel("peak sigN bin")
axes[0].set_ylabel("kept clusters (108 det-exp per date)")
axes[0].legend(frameon=False, fontsize=9)
fig.suptitle("Kept clean clusters by peak significance: real vs inverted control, M13 F146 staring")
fig.tight_layout()
fig.savefig(f"{WORK}/fig_sigbins.png", dpi=130)
plt.close(fig)
for f in ["fig_perdetector.png", "fig_sigbins.png"]:
    p = f"{WORK}/{f}"
    print(f, os.path.getsize(p), flush=True)
print("FIGS_DONE", flush=True)
