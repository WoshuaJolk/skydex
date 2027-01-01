#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curves per (prog,tclass,filt),
pooled slopes with scramble band + per-detector slopes (coloured by class),
pixel moment-vs-catalogue check per (prog,tclass) unit."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_eclipticbf"
GROUP = ["prog", "tclass", "filt"]


def gkey(r):
    return f"{r.prog} {r.tclass} {r.filt}"


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    groups = sorted(amp[GROUP].drop_duplicates().itertuples(index=False, name=None))
    ncol = 4
    nrow = int(np.ceil(len(groups) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(12, 2.4 * nrow), squeeze=False)
    for ax, (prog, tclass, filt) in zip(axes.flat, groups):
        g = amp[(amp.prog == prog) & (amp.tclass == tclass) & (amp.filt == filt)].sort_values("magbin")
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=4, lw=1.2, label="ln fwhm")
        ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=4, lw=1.0, label="ln semimajor")
        ax.axhline(0, color="0.7", lw=0.8)
        ax.set_title(f"{prog} {tclass} {filt}", fontsize=9)
        ax.set_xlabel("mag bin centre", fontsize=8); ax.tick_params(labelsize=8)
    for ax in axes.flat[len(groups):]:
        ax.axis("off")
    axes.flat[0].legend(fontsize=8)
    fig.suptitle("Relative PSF size vs magnitude (median within detector-exposure; brighter at left). Brighter-fatter: left points ABOVE right. Classes never pooled.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.97])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=62)  # <=150 KB staging limit
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6))
    ax = axes[0]
    y = pool["b_lnfwhm"].to_numpy(dtype=float)
    labels = [f"{p}\n{t}\n{f}" for p, t, f in zip(pool["prog"], pool["tclass"], pool["filt"])]
    x = np.arange(len(pool))
    ax.errorbar(x, y, yerr=pool["se_lnfwhm"], fmt="o", ms=4, color="k", capsize=2, label="pooled slope +- analytic SE")
    dmap = {(r.prog, r.tclass, r.filt): r for r in det.itertuples()}
    for i, r in enumerate(pool.itertuples()):
        d = dmap.get((r.prog, r.tclass, r.filt))
        if d is not None:
            ax.plot([i - 0.25, i + 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
            ax.plot([i - 0.25, i + 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
            ax.plot(i, d.b_spatial, "x", color="b", ms=7, label="spatial-demeaned (C3)" if i == 0 else None)
            ax.plot(i, d.b_half0, "^", color="g", ms=5, label="exposure half 0 (C2)" if i == 0 else None)
            ax.plot(i, d.b_half1, "v", color="g", ms=5, mfc="none", label="exposure half 1 (C2)" if i == 0 else None)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(len(pool) - 0.5, -0.020, " planted -0.020/mag", fontsize=8, color="0.4")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=7, rotation=55, ha="right")
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope per (program, exptime class, filter)\nred ticks = +-1 scramble SD (C1)", fontsize=10)
    ax.legend(fontsize=8)
    ax = axes[1]
    for (prog, tclass), g in sorted(perdet.groupby(["prog", "tclass"])):
        ax.scatter(g["det"], g["b_lnfwhm"], s=14, alpha=0.6, label=f"{prog} {tclass}")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("detector", fontsize=9); ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes (all filters in the point cloud)", fontsize=10)
    ax.legend(fontsize=8, title="program class")
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=100)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    units = sorted(set(zip(pix["prog"].astype(str), pix["tclass"].astype(str)))) if len(pix) else []
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), squeeze=False)
    for ax, (prog, tclass) in zip(axes[0], units):
        g = pix[(pix["prog"].astype(str) == prog) & (pix["tclass"].astype(str) == tclass)]
        if len(g):
            ax.scatter(g["mag"], np.log(g["R_moment"]), s=9, alpha=0.6)
            ax.set_title(f"{prog} {tclass} P1: ln R vs mag (n={len(g)})", fontsize=9)
        else:
            ax.set_title(f"{prog} {tclass} P1: no stars", fontsize=9)
        ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
    if len(axes[0]) > len(units):
        for ax in axes.flat[len(units):]:
            ax.axis("off")
    axes[0, 0].set_ylabel("ln moment size R (pixels)", fontsize=9)
    ax = axes[0, 1]
    if len(pix):
        for (prog, tclass), g in pix.groupby([pix["prog"].astype(str), pix["tclass"].astype(str)]):
            ax.scatter(np.log(g["fwhm_cat"]), np.log(g["R_moment"]), s=9, alpha=0.6, label=f"{prog} {tclass}")
        ax.legend(fontsize=8)
    ax.set_xlabel("ln catalogue fwhm", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("Pixel moment size vs catalogue fwhm (same stars)", fontsize=9)
    ax = axes[0, 2]
    if len(pix):
        for (prog, tclass), g in pix.groupby([pix["prog"].astype(str), pix["tclass"].astype(str)]):
            ax.scatter(g["mag"], np.log(g["fwhm_cat"]), s=9, alpha=0.6, label=f"{prog} {tclass}")
        ax.legend(fontsize=8)
    ax.set_xlabel("catalogue mag", fontsize=8); ax.set_ylabel("ln catalogue fwhm", fontsize=8)
    ax.set_title("Catalogue fwhm vs mag on P1 stars", fontsize=9)
    fig.suptitle("Pixel verification subset P1 (first selected F158 exposure per prog-class unit, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=100)
    plt.close(fig)
    print("FIGS_DONE groups:", len(groups), "pixel units:", units)


if __name__ == "__main__":
    main()
