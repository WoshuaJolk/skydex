#!/usr/bin/env python3
"""Figures for muse_eclipticpsfspatial (frozen RULES.md). Run from project root.
fig_amplitudes: per-(subfield,detector) observed amplitude vs analytic noise.
fig_maps: example maps; display cell = largest A_e_sig in each program
(labelled display choice, not a detection claim). Handles empty amps."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
WORK = "work/muse_eclipticpsfspatial"
amps = pd.read_csv(f"{WORK}/amplitudes.csv") if os.path.exists(f"{WORK}/amplitudes.csv") else pd.DataFrame()
bins4 = pd.read_csv(f"{WORK}/bins4.csv") if os.path.exists(f"{WORK}/bins4.csv") else pd.DataFrame()
prog_of = lambda s: str(s).split("_")[0]
color = {"1020": "#257de0", "1083": "#d95f02"}
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
for ax, acol, ncol, title in ((axes[0], "A_fwhm", "A_fwhm_noise", "Relative FWHM variation (4x4 bins)"),
                              (axes[1], "A_e", "A_e_noise", "Ellipticity-vector variation (pix frame)")):
    if len(amps):
        for prog, g in amps.groupby(amps.subfield.map(prog_of)):
            ax.scatter(g[ncol], g[acol], s=22, alpha=0.75, color=color.get(prog, "gray"), label=f"program {prog}")
            ax.scatter([g[ncol].median()], [g[acol].median()], marker="X", s=90, color=color.get(prog, "gray"), edgecolor="black", linewidth=0.6)
        lim = max(float(amps[ncol].max()), float(amps[acol].max())) * 1.15
        ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
        ax.set_xlim(0, lim); ax.set_ylim(0, lim)
    ax.set_xlabel("analytic noise-only amplitude A_noise"); ax.set_ylabel("observed amplitude A_obs")
    ax.set_title(title, fontsize=10); ax.legend(fontsize=7, loc="upper left")
fig.tight_layout(); fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130); plt.close(fig)
grid = 4
fig, axes = plt.subplots(2, 2, figsize=(8.6, 5.8))
for row, prog in enumerate(("1020", "1083")):
    sub = amps[amps.subfield.map(prog_of) == prog] if len(amps) else amps
    if len(sub) == 0:
        for ax in axes[row]: ax.text(0.5, 0.5, f"no measured cell\nprogram {prog}", ha="center", va="center"); ax.set_title(f"program {prog}: NOT_MEASURED at frozen thresholds", fontsize=9)
        continue
    idx = sub["A_e_sig"].idxmax(); ar = sub.loc[idx]; sfield, det = str(ar["subfield"]), int(ar["det"])
    b = bins4[(bins4.subfield == sfield) & (bins4.det == det)]
    dfmap = np.full((grid, grid), np.nan); demap = np.full((grid, grid), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]; demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    vmax_e = np.nanpercentile(demap, 100) if np.isfinite(demap).any() else 0.02
    im0 = axes[row, 0].imshow(dfmap, origin="lower", cmap="RdBu_r", vmin=-vmax_f, vmax=vmax_f, extent=[0, 4096, 0, 4096])
    axes[row, 0].set_title(f"{sfield} det {det}: df/fwhm map (4x4)\nA_fwhm={ar['A_fwhm']:.4f} noise={ar['A_fwhm_noise']:.4f}", fontsize=9)
    im1 = axes[row, 1].imshow(demap, origin="lower", cmap="viridis", vmin=0, vmax=vmax_e, extent=[0, 4096, 0, 4096])
    axes[row, 1].set_title(f"{sfield} det {det}: |de| map (pix frame)\nA_e={ar['A_e']:.4f} noise={ar['A_e_noise']:.4f}", fontsize=9)
    for ax in axes[row]:
        ax.set_xticks([0, 1024, 2048, 3072, 4096]); ax.set_yticks([0, 1024, 2048, 3072, 4096])
        ax.set_xlabel("x_psf (px)"); ax.set_ylabel("y_psf (px)"); ax.tick_params(labelsize=6)
    fig.colorbar(im0, ax=axes[row, 0], fraction=0.046, pad=0.04)
    fig.colorbar(im1, ax=axes[row, 1], fraction=0.046, pad=0.04)
fig.suptitle("Example per-detector PSF variation maps, ecliptic 1020/1083 (F158)\n(display cell = largest A_e_sig per program; 4x4 bins)", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.95]); fig.savefig(f"{WORK}/fig_maps.png", dpi=105); plt.close(fig)
print("FIGURES_DONE")
for f in ("fig_amplitudes.png", "fig_maps.png"): print(f, os.path.getsize(f"{WORK}/{f}"))
