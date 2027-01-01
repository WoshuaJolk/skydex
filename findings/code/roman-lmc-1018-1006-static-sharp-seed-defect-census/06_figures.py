#!/usr/bin/env python3
"""Figures (<=150 KB each, viewed after generation)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd, json

WORK = "work/muse_lmchotpixels"
pd.set_option("display.width", 200)
perdet = pd.read_csv(f"{WORK}/per_detector.csv")
stab = pd.read_csv(f"{WORK}/epoch_stability.csv")

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
ax = axes[0]
x = np.arange(18); w = 0.26
for i, (g, lab, col) in enumerate([("G1018A", "1018 epoch A", "#3b6ea5"), ("G1018B", "1018 epoch B", "#d98a2b"), ("G1006", "1006 single block", "#5a9e6f")]):
    sub = perdet[perdet.group == g].sort_values("det")
    ax.bar(x + (i - 1) * w, sub.n_static.values, w, label=lab, color=col)
ax.set_xticks(x); ax.set_xticklabels(range(1, 19), fontsize=8)
ax.set_xlabel("WFI detector"); ax.set_ylabel("Static sharp-seed pixels (>=3 of 4)")
ax.set_title("Static sharp-seed pixels per detector", fontsize=10)
ax.legend(fontsize=8); ax.set_yscale("log")
ax2 = axes[1]
for g, lab, col, mk in [("G1018A", "1018 A", "#3b6ea5", "o"), ("G1018B", "1018 B", "#d98a2b", "s"), ("G1006", "1006", "#5a9e6f", "^")]:
    sub = perdet[perdet.group == g].sort_values("det")
    ax2.plot(sub.det, 100 * sub.frac_hw_any, mk + "-", label=lab, color=col, ms=4)
ax2.set_xlabel("WFI detector"); ax2.set_ylabel("Static pixels with HOT/WARM in >=1 of 4 (%)")
ax2.set_title("DQ HOT/WARM recovery of static pixels", fontsize=10)
ax2.legend(fontsize=8)
fig.tight_layout()
fig.savefig(f"{WORK}/fig_perdetector.png", dpi=110)
plt.close(fig)
print("fig1", os.path.getsize(f"{WORK}/fig_perdetector.png"))

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
ax = axes[0]
full = stab[stab.subset == "full"].sort_values("det")
ax.scatter(full.nA, full.nB, s=45, color="#3b6ea5")
for r in full.itertuples():
    ax.annotate(str(int(r.det)), (r.nA, r.nB), fontsize=7)
lim = max(full.nA.max(), full.nB.max()) * 1.15 + 1
ax.plot([0, lim], [0, lim], "k--", lw=0.8)
ax.set_xlabel("1018 epoch A static pixels per detector"); ax.set_ylabel("1018 epoch B static pixels per detector")
ax.set_title("1018 epoch stability (full static set)", fontsize=10)
ax2 = axes[1]
for sname, lab, col, mk in [("full", "full", "#3b6ea5", "o"), ("hw_any", "DQ-flagged", "#d98a2b", "s"), ("no_hw", "unflagged", "#5a9e6f", "^")]:
    sub = stab[stab.subset == sname].sort_values("det")
    ax2.plot(sub.det, sub.jaccard, mk + "-", label=lab, color=col, ms=4)
ax2.set_xlabel("WFI detector"); ax2.set_ylabel("Jaccard overlap A∩B / A∪B")
ax2.set_title("Per-detector epoch overlap, by DQ subset", fontsize=10)
ax2.legend(fontsize=8); ax2.set_ylim(0, 1.05)
fig.suptitle("Program 1018 two epochs, 12 days apart (1006 has a single group; no epoch number)", fontsize=9)
fig.tight_layout()
fig.savefig(f"{WORK}/fig_epoch.png", dpi=110)
plt.close(fig)
print("fig2", os.path.getsize(f"{WORK}/fig_epoch.png"))
print("FIGS_DONE")
