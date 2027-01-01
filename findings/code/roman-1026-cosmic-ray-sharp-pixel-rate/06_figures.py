#!/usr/bin/env python3
"""Figures (RULES.md): per-detector Tier-A net rates, pooled sig bins
(Tier A real vs inv; Tier B pooled as reference bars), per-detector counts.
PNG <=150KB, viewed after."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
WORK = "work/muse_1026cosmic"
df = pd.read_csv(f"{WORK}/per_detexp.csv"); rates = pd.read_csv(f"{WORK}/rates.csv")
sa = rates[rates.group == "detector_A"].sort_values("det")
fig, ax = plt.subplots(figsize=(11, 4.2))
ax.errorbar(sa.det, sa.net_rate, yerr=sa.err_rate, fmt="o", ms=5, lw=1, capsize=3, color="#2166ac")
ax.axhline(0, color="k", lw=0.8)
ax.axhline(rates[rates.group == "pooled_A"].iloc[0].net_rate, color="#d95f02", lw=1, ls="--", label="pooled Tier-A reference")
ax.set_xlabel("WFI detector number (all 18 searched; single F146 exposure)")
ax.set_ylabel("Net sharp events per $10^6$ pixel-s")
ax.set_title("Program 1026: Tier-A net sharp single-pixel rate by detector\n(DQ-union exclusion, single exposure; Poisson sqrt(N_real+N_inv))")
ax.set_xticks(range(1, 19)); ax.legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(f"{WORK}/fig_perdetector.png", dpi=130); plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
bins = ["12-20", "20-40", "40-100", ">100"]; xx = np.arange(4)
for ax, tier, title in zip(axes, ["A", "B"], ["Tier A primary (DQ HOT|WARM|DNU excluded)", "Tier B sensitivity (HOT|WARM only; upper bound)"]):
    rb = np.array([list(map(int, s.split(";"))) for s in df[f"sig_bins_{tier}"]]).sum(axis=0)
    ib = np.array([list(map(int, s.split(";"))) for s in df[f"inv_sig_bins_{tier}"]]).sum(axis=0)
    ax.bar(xx - 0.2, rb, 0.4, color="#2166ac", label="real"); ax.bar(xx + 0.2, ib, 0.4, color="#d95f02", label="inverted")
    ax.set_yscale("log"); ax.set_xticks(xx); ax.set_xticklabels(bins); ax.set_title(title, fontsize=10); ax.set_xlabel("peak sigN bin")
axes[0].set_ylabel("kept clusters (18 detector-exposures)")
axes[0].legend(frameon=False, fontsize=9)
fig.suptitle("Kept clean clusters by peak significance, real vs inverted, program 1026 (all detectors pooled)")
fig.tight_layout(); fig.savefig(f"{WORK}/fig_sigbins.png", dpi=130); plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 4.2))
xx = np.arange(18)
ax.bar(xx - 0.2, df.n_real_clean, 0.4, color="#2166ac", label="real kept (Tier A)")
ax.bar(xx + 0.2, df.n_inv_clean, 0.4, color="#d95f02", label="inverted kept (Tier A)")
ax.set_xticks(xx); ax.set_xticklabels([f"{int(d):02d}" for d in df.det])
ax.set_xlabel("WFI detector"); ax.set_ylabel("kept clusters")
ax.set_title("Program 1026 single exposure: Tier-A kept real vs inverted clusters per detector")
ax.legend(frameon=False, fontsize=9)
fig.tight_layout(); fig.savefig(f"{WORK}/fig_counts.png", dpi=130); plt.close(fig)
for fn in ["fig_perdetector.png", "fig_sigbins.png", "fig_counts.png"]:
    print(fn, os.path.getsize(f"{WORK}/{fn}"), flush=True)
print("FIGS_DONE", flush=True)
