#!/usr/bin/env python3
"""Figures (RULES.md): per-detector, per-(date,filter) cell, sig bins. PNG <=150KB, viewed after."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd
WORK = "work/muse_1043cosmic"
df = pd.read_csv(f"{WORK}/per_detexp.csv"); rates = pd.read_csv(f"{WORK}/rates.csv")
SEL_D = [1, 3, 5, 7, 9, 11, 13, 15, 17]
fig, ax = plt.subplots(figsize=(10, 4.2))
sub = rates[rates.group == "detector"].sort_values("det")
ax.errorbar(sub.det, sub.net_rate, yerr=sub.err_rate, fmt="o", ms=5, lw=1, capsize=3, color="#2166ac", label="pooled over 6 (date,filter) cells (24 det-exp per detector)")
ax.axhline(0, color="k", lw=0.8); ax.set_xlabel("WFI detector number (9 odd detectors searched)")
ax.set_ylabel("Net sharp events per $10^6$ pixel-s")
ax.set_title("Program 1043: net sharp single-pixel rate by detector\n(pooled over 3 dates x 2 filters x 4 repeats; Poisson sqrt(N_real+N_inv))")
ax.set_xticks(SEL_D); fig.tight_layout()
fig.savefig(f"{WORK}/fig_perdetector.png", dpi=130); plt.close(fig)
cells = rates[rates.group == "cell"].sort_values(["epoch", "filt"])
fig, ax = plt.subplots(figsize=(9, 4.2))
labs = [f"e{int(r.epoch)} {r.date}\n{r.filt}" for r in cells.itertuples()]
cols = ["#2166ac" if r.filt == "f062" else "#d95f02" for r in cells.itertuples()]
ax.errorbar(range(len(cells)), cells.net_rate, yerr=cells.err_rate, fmt="o", ms=6, lw=1, capsize=3, color="k")
for i, (r, c) in enumerate(zip(cells.itertuples(), cols)): ax.plot(i, r.net_rate, "o", ms=9, color=c)
ax.axhline(0, color="k", lw=0.8); ax.set_xticks(range(len(cells))); ax.set_xticklabels(labs, fontsize=8)
ax.set_ylabel("Net sharp events per $10^6$ pixel-s")
ax.set_title("Program 1043: net sharp-event rate per (date,filter) cell\n(36 detector-exposures per cell; blue F062, orange F158; both 66.41 s)")
fig.tight_layout(); fig.savefig(f"{WORK}/fig_percell.png", dpi=130); plt.close(fig)
fig, axes = plt.subplots(2, 3, figsize=(12, 6.0), sharey=True)
bins = ["12-20", "20-40", "40-100", ">100"]; cell_list = sorted(df.groupby(["epoch", "date", "filt"]).groups.keys())
for ax, (e, dt, f) in zip(axes.ravel(), cell_list):
    g = df[(df.epoch == e) & (df.filt == f)]
    rb = np.array([list(map(int, s.split(";"))) for s in g.sig_bins]).sum(axis=0); ib = np.array([list(map(int, s.split(";"))) for s in g.inv_sig_bins]).sum(axis=0)
    xx = np.arange(4); ax.bar(xx - 0.2, rb, 0.4, color="#2166ac", label="real"); ax.bar(xx + 0.2, ib, 0.4, color="#d95f02", label="inverted")
    ax.set_yscale("log"); ax.set_xticks(xx); ax.set_xticklabels(bins); ax.set_title(f"e{e} {dt} {f}"); ax.set_xlabel("peak sigN bin")
axes[0, 0].set_ylabel("kept clusters (36 det-exp per cell)"); axes[1, 0].set_ylabel("kept clusters (36 det-exp per cell)")
axes[0, 0].legend(frameon=False, fontsize=9)
fig.suptitle("Kept clean clusters by peak significance: real vs inverted, program 1043 cells")
fig.tight_layout(); fig.savefig(f"{WORK}/fig_sigbins.png", dpi=130); plt.close(fig)
for fn in ["fig_perdetector.png", "fig_percell.png", "fig_sigbins.png"]:
    print(fn, os.path.getsize(f"{WORK}/{fn}"), flush=True)
print("FIGS_DONE", flush=True)
