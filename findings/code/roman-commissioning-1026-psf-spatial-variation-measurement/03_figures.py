#!/usr/bin/env python3
"""Figures for muse_1026psfspatial (frozen RULES.md). Run from project root.
fig_amplitudes: per-detector amplitudes vs noise floor (single exposure).
fig_maps: ALL 18 detector 4x4 maps (df top block, |de| bottom block) for the
one F146 exposure; display only, no detector is singled out as a detection."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

WORK = "work/muse_1026psfspatial"
amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"filt": str})
bins4 = pd.read_csv(f"{WORK}/bins4.csv", dtype={"filt": str})
EXP = "r0102601001001001001_0001"

fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
for ax, acol, ncol, title in (
        (axes[0], "A_fwhm", "A_fwhm_noise", "1026 F146: relative FWHM variation (4x4)"),
        (axes[1], "A_e", "A_e_noise", "1026 F146: ellipticity variation (pix frame)")):
    ax.scatter(amps[ncol], amps[acol], s=30, alpha=0.8, color="#257de0", label="detectors 1-18")
    ax.scatter([amps[ncol].median()], [amps[acol].median()], marker="X", s=100, color="black",
               label="median")
    lim = max(amps[ncol].max(), amps[acol].max()) * 1.15
    ax.plot([0, lim], [0, lim], "k--", lw=0.8, label="noise floor (1:1)")
    ax.set_xlim(0, lim); ax.set_ylim(0, lim)
    ax.set_xlabel("analytic noise-only amplitude A_noise")
    ax.set_ylabel("observed amplitude A_obs")
    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7, loc="upper left")
fig.tight_layout()
fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130)
plt.close(fig)

dets = sorted(bins4["det"].unique().tolist())
fig, axes = plt.subplots(6, 6, figsize=(11.0, 9.0))
axes = np.asarray(axes)
amp_idx = amps.set_index("det")
for i, det in enumerate(dets):
    rblock, cblock = divmod(i, 6)
    b = bins4[bins4.det == det]
    grid = 4
    dfmap = np.full((grid, grid), np.nan); demap = np.full((grid, grid), np.nan)
    for _, r in b.iterrows():
        dfmap[int(r["by"]), int(r["bx"])] = r["df"]
        demap[int(r["by"]), int(r["bx"])] = r["absde"]
    vmax_f = np.nanpercentile(np.abs(dfmap), 100) if np.isfinite(dfmap).any() else 0.05
    vmax_e = np.nanpercentile(demap, 100) if np.isfinite(demap).any() else 0.02
    ar = amp_idx.loc[det] if det in amp_idx.index else None
    atxt = (f"A_fwhm={ar['A_fwhm']:.3f}/{ar['A_fwhm_noise']:.3f}" if ar is not None else "below frozen thresholds")
    ax0 = axes[rblock, cblock]
    im0 = ax0.imshow(dfmap, origin="lower", cmap="RdBu_r", vmin=-vmax_f, vmax=vmax_f,
                     extent=[0, 4096, 0, 4096])
    ax0.set_title(f"det {int(det)} df\n{atxt}", fontsize=8)
    ax1 = axes[rblock + 3, cblock]
    im1 = ax1.imshow(demap, origin="lower", cmap="viridis", vmin=0, vmax=vmax_e,
                     extent=[0, 4096, 0, 4096])
    ax1.set_title(f"det {int(det)} |de|", fontsize=8)
    for ax in (ax0, ax1):
        ax.set_xticks([0, 2048, 4096]); ax.set_yticks([0, 2048, 4096])
        ax.tick_params(labelsize=5)
fig.suptitle(f"PSF variation maps, program 1026 F146, single exposure {EXP} (101.2 s)\n"
             "Top block: relative FWHM deviation per detector (4x4 bins). Bottom block: |de| maps.", fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(f"{WORK}/fig_maps.png", dpi=85)
plt.close(fig)
print("FIGURES_DONE")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    print(f, os.path.getsize(f"{WORK}/{f}"))
