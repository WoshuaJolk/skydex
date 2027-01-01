#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curve, pooled slope with
scramble band + per-detector slopes, pixel moment-vs-catalogue check.
Single group (1087, F146)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_kepbf"


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    g = amp.sort_values("magbin")
    centers = 17.5 + g["magbin"].to_numpy(dtype=float)
    fig, ax = plt.subplots(1, 1, figsize=(7, 4.2))
    ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=6, lw=1.4, label="ln fwhm")
    ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=6, lw=1.2, label="ln semimajor")
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set_title("1087 F146: relative PSF size vs magnitude\n(median within detector-exposure; brighter at left)", fontsize=10)
    ax.set_xlabel("mag bin centre", fontsize=9); ax.tick_params(labelsize=9)
    ax.set_ylabel("median relative ln size", fontsize=9)
    ax.legend(fontsize=9)
    fig.suptitle("Brighter-fatter: left points ABOVE right.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=110)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    r = pool.iloc[0]
    d = det.iloc[0]
    ax.errorbar([0], [r["b_lnfwhm"]], yerr=[r["se_lnfwhm"]], fmt="o", ms=6, color="k", capsize=3, label="pooled slope +- analytic SE")
    ax.plot([-0.25, 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
    ax.plot([-0.25, 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
    ax.plot(0, d.b_spatial, "x", color="b", ms=9, label="spatial-demeaned (C3)")
    ax.plot(0, d.b_half0, "^", color="g", ms=8, label="exposure half 0 (C2)")
    ax.plot(0, d.b_half1, "v", color="g", ms=8, label="exposure half 1 (C2)")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(0.28, -0.020, " planted -0.020/mag", fontsize=8, color="0.4")
    ax.set_xlim(-0.6, 0.9)
    ax.set_xticks([0]); ax.set_xticklabels(["1087\nF146"], fontsize=9)
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope (1087 F146)\nred ticks = +-1 scramble SD (C1)", fontsize=10)
    ax.legend(fontsize=8)
    ax = axes[1]
    ax.scatter(perdet["det"], perdet["b_lnfwhm"], s=30, color="k")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("detector", fontsize=9); ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes (1087 F146)", fontsize=10)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), squeeze=False)
    ax = axes[0, 0]
    if len(pix):
        ax.scatter(pix["mag"], np.log(pix["R_moment"]), s=12, alpha=0.6)
        ax.set_title(f"P1: ln R_moment vs mag (n={len(pix)})", fontsize=9)
    else:
        try:
            pc = pd.read_csv(f"{WORK}/pixel_counts.csv")
            tot_cat = int(pc["n_catalogue"].sum()); tot_dq = int(pc["n_dq_excluded"].sum())
        except Exception:
            tot_cat = tot_dq = 0
        ax.set_title(f"P1: no stars kept (DQ-excluded {tot_dq} of {tot_cat})", fontsize=9)
        ax.text(0.5, 0.55, "frozen DQ rule:\nall catalogue stars excluded", ha="center", va="center", fontsize=9, transform=ax.transAxes)
    ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
    ax.set_ylabel("ln moment size R (pixels)", fontsize=9)
    ax = axes[0, 1]
    if len(pix):
        ax.scatter(np.log(pix["fwhm_cat"]), np.log(pix["R_moment"]), s=12, alpha=0.6)
    ax.set_xlabel("ln catalogue fwhm", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("Pixel moment size vs catalogue fwhm (same stars)", fontsize=9)
    ax = axes[0, 2]
    if len(pix):
        ax.scatter(pix["mag"], np.log(pix["fwhm_cat"]), s=12, alpha=0.6)
    ax.set_xlabel("catalogue mag", fontsize=8); ax.set_ylabel("ln catalogue fwhm", fontsize=8)
    ax.set_title("Catalogue fwhm vs mag on P1 stars", fontsize=9)
    axes[0, 1].axis("on"); axes[0, 2].axis("on")
    fig.suptitle("Pixel verification subset P1 (first F146 subset exposure, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
