#!/usr/bin/env python3
"""Figures for muse_keplerpsfspatial (frozen RULES.md). Run from project root.
fig_amplitudes: observed variation amplitude vs analytic noise floor (Tier A
FWHM all exposures; Tier B FWHM and ellipticity on the stride subset).
fig_maps: example variation maps; display detector = largest A_fwhm_sig in
each tier (labelled display choice, not a detection claim)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_keplerpsfspatial"
ID = "roman-commissioning-kepler-tile-psf-spatial-variation-measurement"
amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"prog": str, "filt": str})

fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
# left: FWHM both tiers
ax = axes[0]
for tier, color, mk in (("A", "#257de0", "o"), ("B", "#d95f02", "s")):
    g = amps[amps.tier == tier]
    ax.scatter(g["A_fwhm_noise"], g["A_fwhm"], s=26, alpha=0.8, marker=mk, color=color,
               label=f"Tier {tier} detectors")
    ax.scatter([g["A_fwhm_noise"].median()], [g["A_fwhm"].median()], marker="X", s=95,
               color=color, edgecolor="black", linewidth=0.6)
gB = amps[amps.tier == "B"]
lim = max(amps["A_fwhm_noise"].max(), amps["A_fwhm"].max()) * 1.15
ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
ax.set_xlim(0, lim); ax.set_ylim(0, lim)
ax.set_xlabel("analytic noise-only amplitude A_noise"); ax.set_ylabel("observed amplitude A_obs")
ax.set_title("Relative FWHM variation (4x4 bins, 1087 F146)", fontsize=10)
ax.legend(fontsize=8, loc="upper left")
# right: ellipticity Tier B
ax = axes[1]
ax.scatter(gB["A_e_noise"], gB["A_e"], s=26, alpha=0.8, marker="s", color="#d95f02",
           label="Tier B detectors")
ax.scatter([gB["A_e_noise"].median()], [gB["A_e"].median()], marker="X", s=95,
           color="#d95f02", edgecolor="black", linewidth=0.6)
lim = max(gB["A_e_noise"].max(), gB["A_e"].max()) * 1.15
ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
ax.set_xlim(0, lim); ax.set_ylim(0, lim)
ax.set_xlabel("analytic noise-only amplitude A_noise"); ax.set_ylabel("observed amplitude A_obs")
ax.set_title("Ellipticity-vector variation (4x4 bins, Tier B pix frame)", fontsize=10)
ax.legend(fontsize=8, loc="upper left")
fig.tight_layout()
fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130)
plt.close(fig)

# ---- fig_maps: one display detector per tier, 4x4 ----
binsA4 = pd.read_csv(f"{WORK}/binsA4.csv", dtype={"prog": str, "filt": str})
binsB4 = pd.read_csv(f"{WORK}/binsB4.csv", dtype={"prog": str, "filt": str})
fig, axes = plt.subplots(2, 2, figsize=(8.6, 7.2))
for row, (tier, bins) in enumerate((("A", binsA4), ("B", binsB4))):
    sub = amps[amps.tier == tier]
    det = int(sub.loc[sub["A_fwhm_sig"].idxmax(), "det"])
    ar = sub[sub.det == det].iloc[0]
    b = bins[bins.det == det]
    dfmap = np.full((4, 4), np.nan)
    demap = np.full((4, 4), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]
        if "absde" in b.columns and np.isfinite(r.get("absde", np.nan)):
            demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    im0 = axes[row, 0].imshow(dfmap, origin="lower", cmap="RdBu_r", vmin=-vmax_f, vmax=vmax_f,
                             extent=[0, 4096, 0, 4096])
    axes[row, 0].set_title(f"Tier {tier} det {det}: df/fwhm map (4x4)\n"
                           f"A_fwhm={ar['A_fwhm']:.4f} noise={ar['A_fwhm_noise']:.4f}", fontsize=9)
    if np.isfinite(demap).any():
        vmax_e = np.nanpercentile(demap, 100)
        im1 = axes[row, 1].imshow(demap, origin="lower", cmap="viridis", vmin=0, vmax=vmax_e,
                                  extent=[0, 4096, 0, 4096])
        axes[row, 1].set_title(f"Tier {tier} det {det}: |de| map (pix frame)\n"
                               f"A_e={ar['A_e']:.4f} noise={ar['A_e_noise']:.4f}", fontsize=9)
        fig.colorbar(im1, ax=axes[row, 1], fraction=0.046, pad=0.04)
    else:
        axes[row, 1].text(0.5, 0.5, "no ellipticity inputs\nin Tier A (pm slim product\n"
                        "carries no shape columns)", ha="center", va="center", fontsize=10,
                        transform=axes[row, 1].transAxes)
        axes[row, 1].set_title(f"Tier {tier} det {det}: ellipticity map", fontsize=9)
        axes[row, 1].set_xlim(0, 4096); axes[row, 1].set_ylim(0, 4096)
    for ax in axes[row]:
        ax.set_xticks([0, 1024, 2048, 3072, 4096]); ax.set_yticks([0, 1024, 2048, 3072, 4096])
        ax.set_xlabel("x_psf (px)"); ax.set_ylabel("y_psf (px)")
        ax.tick_params(labelsize=6)
    fig.colorbar(im0, ax=axes[row, 0], fraction=0.046, pad=0.04)
fig.suptitle("Example per-detector PSF variation maps, Kepler tile 1087 F146 (4x4 bins)\n"
             "(display detector = largest A_fwhm_sig in tier; Tier A all on-disk exposures,\n"
             "Tier B frozen stride subset)", fontsize=10)
fig.tight_layout(rect=[0, 0, 1, 0.94])
fig.savefig(f"{WORK}/fig_maps.png", dpi=105)
plt.close(fig)
print("FIGURES_DONE")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    print(f, os.path.getsize(f"{WORK}/{f}"))
