#!/usr/bin/env python3
"""Figures for muse_m13psfspatial (frozen RULES.md). Run from the project root.
fig_amplitudes: per-(date,detector) observed variation amplitude vs analytic noise floor.
fig_maps: example variation maps; display detector = largest A_fwhm_sig in each
shown date (a labelled display choice, not a detection claim)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_m13psfspatial"
amps = pd.read_csv(f"{WORK}/amplitudes.csv")
bins4 = pd.read_csv(f"{WORK}/bins4.csv")

date_color = {0: "#257de0", 1: "#d95f02"}
date_label = {0: "date 0 (visit 01)", 1: "date 1 (visit 02)"}

# ---- fig_amplitudes ----
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
for ax, acol, ncol, title in (
        (axes[0], "A_fwhm", "A_fwhm_noise", "Relative FWHM variation (4x4 bins)"),
        (axes[1], "A_e", "A_e_noise", "Ellipticity-vector variation (4x4 bins, pix frame)")):
    for date, g in amps.groupby("date"):
        ax.scatter(g[ncol], g[acol], s=22, alpha=0.75, color=date_color.get(date, "gray"),
                   label=date_label.get(date, f"date {date}"))
    med = amps.groupby("date").agg(x=(ncol, "median"), y=(acol, "median"))
    for date, r in med.iterrows():
        ax.scatter([r["x"]], [r["y"]], marker="X", s=90, color=date_color.get(date, "gray"),
                   edgecolor="black", linewidth=0.6)
    lim = max(amps[ncol].max(), amps[acol].max()) * 1.15
    ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
    ax.set_xlim(0, lim); ax.set_ylim(0, lim)
    ax.set_xlabel("analytic noise-only amplitude A_noise")
    ax.set_ylabel("observed amplitude A_obs")
    ax.set_title(title, fontsize=10)
    ax.legend(fontsize=7, loc="upper left")
fig.tight_layout()
fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130)
plt.close(fig)

# ---- fig_maps ----
grid = 4
fig, axes = plt.subplots(2, 2, figsize=(8.6, 5.8))
for row, date in enumerate((0, 1)):
    sub = amps[amps.date == date]
    det = int(sub.loc[sub["A_fwhm_sig"].idxmax(), "det"])
    b = bins4[(bins4.date == date) & (bins4.det == det)]
    ar = sub[sub.det == det].iloc[0]
    dfmap = np.full((grid, grid), np.nan); demap = np.full((grid, grid), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]
        demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    vmax_e = np.nanpercentile(demap, 100) if np.isfinite(demap).any() else 0.02
    im0 = axes[row, 0].imshow(dfmap, origin="lower", cmap="RdBu_r",
                             vmin=-vmax_f, vmax=vmax_f, extent=[0, 4096, 0, 4096])
    axes[row, 0].set_title(f"{date_label[date]} det {det}: df/fwhm map (4x4)\n"
                           f"A_fwhm={ar['A_fwhm']:.4f} noise={ar['A_fwhm_noise']:.4f}", fontsize=9)
    im1 = axes[row, 1].imshow(demap, origin="lower", cmap="viridis",
                              vmin=0, vmax=vmax_e, extent=[0, 4096, 0, 4096])
    axes[row, 1].set_title(f"{date_label[date]} det {det}: |de| map (pix frame)\n"
                           f"A_e={ar['A_e']:.4f} noise={ar['A_e_noise']:.4f}", fontsize=9)
    for ax in axes[row]:
        ax.set_xticks([0, 1024, 2048, 3072, 4096]); ax.set_yticks([0, 1024, 2048, 3072, 4096])
        ax.set_xlabel("x_psf (px)"); ax.set_ylabel("y_psf (px)")
        ax.tick_params(labelsize=6)
    fig.colorbar(im0, ax=axes[row, 0], fraction=0.046, pad=0.04)
    fig.colorbar(im1, ax=axes[row, 1], fraction=0.046, pad=0.04)
fig.suptitle("Example per-detector PSF variation maps, M13 (program 1055, F146)\n"
             "(display detector = largest A_fwhm_sig in date; 4x4 bins)", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig(f"{WORK}/fig_maps.png", dpi=105)
plt.close(fig)
print("FIGURES_DONE")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    print(f, os.path.getsize(f"{WORK}/{f}"))
