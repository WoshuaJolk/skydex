#!/usr/bin/env python3
"""Figures for muse_1043psfspatial (frozen RULES.md). Run from the project root.
fig_amplitudes: per-detector observed variation amplitude vs analytic noise floor.
fig_maps: example variation maps; display detector = largest A_fwhm_sig in each
shown filter (F062, F158, F213; a labelled display choice, not a claim)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_1043psfspatial"
amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"prog": str, "filt": str})
bins4 = pd.read_csv(f"{WORK}/bins4.csv", dtype={"prog": str, "filt": str})

cmap_filt = plt.get_cmap("tab10")
filts = sorted(amps["filt"].unique())
fcolor = {f: cmap_filt(i) for i, f in enumerate(filts)}

# ---- fig_amplitudes ----
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
for ax, acol, ncol, title in (
        (axes[0], "A_fwhm", "A_fwhm_noise", "Relative FWHM variation (4x4 bins)"),
        (axes[1], "A_e", "A_e_noise", "Ellipticity-vector variation (4x4 bins, pix frame)")):
    for filt, g in amps.groupby("filt"):
        ax.scatter(g[ncol], g[acol], s=22, alpha=0.75, color=fcolor[filt],
                   label=f"{filt} detectors")
    med = amps.groupby("filt").agg(x=(ncol, "median"), y=(acol, "median"))
    for filt, r in med.iterrows():
        ax.scatter([r["x"]], [r["y"]], marker="X", s=90, color=fcolor[filt],
                   edgecolor="black", linewidth=0.6)
    lim = max(amps[ncol].max(), amps[acol].max()) * 1.15
    ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
    ax.set_xlim(0, lim); ax.set_ylim(0, lim)
    ax.set_xlabel("analytic noise-only amplitude A_noise")
    ax.set_ylabel("observed amplitude A_obs")
    ax.set_title(title, fontsize=10)
    ax.legend(fontsize=7, loc="upper left", ncol=2)
fig.tight_layout()
fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=105)
plt.close(fig)

# ---- fig_maps ----
rows = ["F062", "F158", "F213"]
fig, axes = plt.subplots(3, 2, figsize=(8.6, 8.4))
grid = 4
for row, filt in enumerate(rows):
    sub = amps[amps.filt == filt]
    det = int(sub.loc[sub["A_fwhm_sig"].idxmax(), "det"])
    b = bins4[(bins4.filt == filt) & (bins4.det == det)]
    ar = sub[sub.det == det].iloc[0]
    dfmap = np.full((grid, grid), np.nan); demap = np.full((grid, grid), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]
        demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    vmax_e = np.nanpercentile(demap, 100) if np.isfinite(demap).any() else 0.02
    im0 = axes[row, 0].imshow(dfmap, origin="lower", cmap="RdBu_r",
                             vmin=-vmax_f, vmax=vmax_f, extent=[0, 4096, 0, 4096])
    axes[row, 0].set_title(f"1043 {filt} det {det}: df/fwhm map ({grid}x{grid})\n"
                           f"A_fwhm={ar['A_fwhm']:.4f} noise={ar['A_fwhm_noise']:.4f}", fontsize=9)
    im1 = axes[row, 1].imshow(demap, origin="lower", cmap="viridis",
                              vmin=0, vmax=vmax_e, extent=[0, 4096, 0, 4096])
    axes[row, 1].set_title(f"1043 {filt} det {det}: |de| map (pix frame)\n"
                           f"A_e={ar['A_e']:.4f} noise={ar['A_e_noise']:.4f}", fontsize=9)
    for ax in axes[row]:
        ax.set_xticks([0, 1024, 2048, 3072, 4096]); ax.set_yticks([0, 1024, 2048, 3072, 4096])
        ax.set_xlabel("x_psf (px)"); ax.set_ylabel("y_psf (px)")
        ax.tick_params(labelsize=6)
    fig.colorbar(im0, ax=axes[row, 0], fraction=0.046, pad=0.04)
    fig.colorbar(im1, ax=axes[row, 1], fraction=0.046, pad=0.04)
fig.suptitle("Example per-detector PSF variation maps, program 1043 overlap pointing\n"
             "(display detector = largest A_fwhm_sig in shown filter; all at 4x4)", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(f"{WORK}/fig_maps.png", dpi=105)
plt.close(fig)
print("FIGURES_DONE")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    print(f, os.path.getsize(f"{WORK}/{f}"))
