#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curves, pooled slopes with
scramble band + per-detector slopes, pixel moment-vs-catalogue check."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_lmcbf"


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    groups = sorted(amp[["prog", "filt"]].drop_duplicates().itertuples(index=False, name=None))
    ncol = 3
    nrow = int(np.ceil(len(groups) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(11, 2.6 * nrow), squeeze=False)
    for ax, (prog, filt) in zip(axes.flat, groups):
        g = amp[(amp["prog"].astype(str) == str(prog)) & (amp["filt"] == filt)].sort_values("magbin")
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=4, lw=1.2, label="ln fwhm")
        ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=4, lw=1.0, label="ln semimajor")
        ax.axhline(0, color="0.7", lw=0.8)
        ax.set_title(f"{prog} {filt}", fontsize=9)
        ax.set_xlabel("mag bin centre", fontsize=8); ax.tick_params(labelsize=8)
    for ax in axes.flat[len(groups):]:
        ax.axis("off")
    axes.flat[0].legend(fontsize=8)
    fig.suptitle("Relative PSF size vs magnitude, LMC 1018/1006 (median within detector-exposure; brighter at left). Brighter-fatter: left points ABOVE right.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=90)  # RULES amendment A2 (display mechanics: 150 KB limit)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    y = pool["b_lnfwhm"].to_numpy(dtype=float)
    labels = [f"{p}\n{f}" for p, f in zip(pool["prog"], pool["filt"])]
    x = np.arange(len(pool))
    ax.errorbar(x, y, yerr=pool["se_lnfwhm"].to_numpy(dtype=float), fmt="o", ms=4, color="k", capsize=2, label="pooled slope +- analytic SE")
    dmap = {(str(r.prog), r.filt): r for r in det.itertuples()}
    for i, r in enumerate(pool.itertuples()):
        d = dmap.get((str(r.prog), r.filt))
        if d is not None:
            ax.plot([i - 0.25, i + 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
            ax.plot([i - 0.25, i + 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
            ax.plot(i, d.b_spatial, "x", color="b", ms=7, label="spatial-demeaned (C3)" if i == 0 else None)
            ax.plot(i, d.b_half0, "^", color="g", ms=5, label="exposure half 0 (C2)" if i == 0 else None)
            ax.plot(i, d.b_half1, "v", color="g", ms=5, mfc="none", label="exposure half 1 (C2)" if i == 0 else None)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(len(pool) - 0.5, -0.020, " planted -0.020/mag", fontsize=8, color="0.4")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope per (program, filter/epoch)\nred ticks = +-1 scramble SD (C1)", fontsize=10)
    ax.legend(fontsize=8)
    ax = axes[1]
    for prog, g in perdet.groupby(perdet["prog"].astype(str)):
        ax.scatter(g["det"], g["b_lnfwhm"], s=14, alpha=0.6, label=prog)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("detector", fontsize=9); ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes (all filters/epochs in the point cloud)", fontsize=10)
    ax.legend(fontsize=9, title="program")
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    targets = ["F146E1", "F146E2", "F158"]
    # RULES amendment A2: two-row layout (the bfdeepfields 1x3 code overplotted
    # the second/third panels onto the first-row axes; display mechanics only)
    fig, axes = plt.subplots(2, 3, figsize=(12, 6.4), squeeze=False)
    for ax, grp in zip(axes[0], targets):
        g = pix[pix["grp"] == grp] if len(pix) and "grp" in pix else pix.iloc[0:0]
        if len(g):
            ax.scatter(g["mag"], np.log(g["R_moment"]), s=9, alpha=0.6)
            ax.set_title(f"{grp} P1: ln R_moment vs mag (n={len(g)})", fontsize=9)
        else:
            ax.set_title(f"{grp} P1: no stars", fontsize=9)
        ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
    axes[0, 0].set_ylabel("ln moment size R (pixels)", fontsize=9)
    axes[1, 0].axis("off")
    ax = axes[1, 1]
    if len(pix) and "grp" in pix:
        for grp, g in pix.groupby("grp"):
            ax.scatter(np.log(g["fwhm_cat"]), np.log(g["R_moment"]), s=9, alpha=0.6, label=grp)
        ax.legend(fontsize=8)
    ax.set_xlabel("ln catalogue fwhm", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("Pixel moment size vs catalogue fwhm (same stars)", fontsize=9)
    ax = axes[1, 2]
    if len(pix) and "grp" in pix:
        for grp, g in pix.groupby("grp"):
            ax.scatter(g["mag"], np.log(g["fwhm_cat"]), s=9, alpha=0.6, label=grp)
        ax.legend(fontsize=8)
    ax.set_xlabel("catalogue mag", fontsize=8); ax.set_ylabel("ln catalogue fwhm", fontsize=8)
    ax.set_title("Catalogue fwhm vs mag on P1 stars", fontsize=9)
    fig.suptitle("Pixel verification subset P1 (first selected exposure per program-epoch, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
