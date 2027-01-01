#!/usr/bin/env python3
"""Figures for muse_1007psfspatial (frozen RULES.md). fig_amplitudes: observed
amplitude vs analytic noise floor per (tier,filt,det). fig_maps: example maps,
display cell = largest Tier B F146 A_fwhm_sig detector (labelled display choice)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_1007psfspatial"
amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"filt": str})

fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
ax = axes[0]
for tier, color, mk in (("A", "#257de0", "o"), ("B", "#d95f02", "s")):
    g = amps[amps.tier == tier]
    ax.scatter(g["A_fwhm_noise"], g["A_fwhm"], s=22, alpha=0.75, marker=mk, color=color,
               label=f"Tier {tier} (filt,det) cells")
    ax.scatter([g["A_fwhm_noise"].median()], [g["A_fwhm"].median()], marker="X", s=95,
               color=color, edgecolor="black", linewidth=0.6)
lim = max(amps["A_fwhm_noise"].max(), amps["A_fwhm"].max()) * 1.15
ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
ax.set_xlim(0, lim); ax.set_ylim(0, lim)
ax.set_xlabel("analytic noise-only amplitude A_noise"); ax.set_ylabel("observed amplitude A_obs")
ax.set_title("Relative FWHM variation (4x4 bins, program 1007)", fontsize=10)
ax.legend(fontsize=8, loc="upper left")
ax = axes[1]
gB = amps[amps.tier == "B"]
ax.scatter(gB["A_e_noise"], gB["A_e"], s=22, alpha=0.75, marker="s", color="#d95f02",
           label="Tier B (filt,det) cells")
ax.scatter([gB["A_e_noise"].median()], [gB["A_e"].median()], marker="X", s=95,
           color="#d95f02", edgecolor="black", linewidth=0.6)
lim = max(gB["A_e_noise"].max(), gB["A_e"].max()) * 1.15
ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
ax.set_xlim(0, lim); ax.set_ylim(0, lim)
ax.set_xlabel("analytic noise-only amplitude A_noise"); ax.set_ylabel("observed amplitude A_obs")
ax.set_title("Ellipticity-vector variation (4x4 bins, Tier B pix frame)", fontsize=10)
ax.legend(fontsize=8, loc="upper left"); ax.set_xlim(0, lim)
fig.tight_layout()
fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130)
plt.close(fig)

# fig_maps: display cell frozen rule: Tier B F146 det with largest A_fwhm_sig
subB = amps[(amps.tier == "B") & (amps.filt == "F146")]
det = int(subB.loc[subB["A_fwhm_sig"].idxmax(), "det"])
fig, axes = plt.subplots(2, 2, figsize=(8.6, 7.2))
for row, tier in enumerate(("A", "B")):
    bins = pd.read_csv(f"{WORK}/bins{tier}4.csv", dtype={"filt": str})
    b = bins[(bins.det == det) & (bins.filt == "F146")]
    ar = amps[(amps.tier == tier) & (amps.filt == "F146") & (amps.det == det)]
    ar = ar.iloc[0] if len(ar) else None
    dfmap = np.full((4, 4), np.nan); demap = np.full((4, 4), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]
        if np.isfinite(r.get("absde", np.nan)):
            demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    im0 = axes[row, 0].imshow(dfmap, origin="lower", cmap="RdBu_r", vmin=-vmax_f, vmax=vmax_f,
                             extent=[0, 4096, 0, 4096])
    fig.colorbar(im0, ax=axes[row, 0], fraction=0.046, pad=0.04)
    ttl = f"Tier {tier} F146 det {det}: df map (4x4)"
    if ar is not None:
        ttl += f"\nA_fwhm={ar['A_fwhm']:.4f} noise={ar['A_fwhm_noise']:.4f}"
    axes[row, 0].set_title(ttl, fontsize=9)
    axes[row, 0].set_xlabel("x_psf (pix)"); axes[row, 0].set_ylabel("y_psf (pix)")
    if np.isfinite(demap).any():
        vmax_e = np.nanpercentile(demap, 100)
        im1 = axes[row, 1].imshow(demap, origin="lower", cmap="viridis", vmin=0, vmax=vmax_e,
                                  extent=[0, 4096, 0, 4096])
        fig.colorbar(im1, ax=axes[row, 1], fraction=0.046, pad=0.04)
        ttl = f"Tier {tier} F146 det {det}: |de| map (pix frame)"
        if ar is not None and np.isfinite(ar.get("A_e", np.nan)):
            ttl += f"\nA_e={ar['A_e']:.4f} noise={ar['A_e_noise']:.4f}"
        axes[row, 1].set_title(ttl, fontsize=9)
    else:
        axes[row, 1].text(2048, 2048, "Tier A on-disk product:\nno ellipticity columns\n(not measured)",
                          ha="center", va="center", fontsize=10)
        axes[row, 1].set_xlim(0, 4096); axes[row, 1].set_ylim(0, 4096)
        axes[row, 1].set_title(f"Tier {tier} F146 det {det}: |de| map (pix frame)", fontsize=9)
    axes[row, 1].set_xlabel("x_psf (pix)"); axes[row, 1].set_ylabel("y_psf (pix)")
fig.suptitle(f"Program 1007 example maps, F146 det {det} (display cell: largest Tier B F146 A_fwhm_sig)", fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(f"{WORK}/fig_maps.png", dpi=130)
plt.close(fig)
print("FIGS_DONE det", det)
for f in ("fig_amplitudes.png", "fig_maps.png"):
    print(f, os.path.getsize(f"{WORK}/{f}"))
