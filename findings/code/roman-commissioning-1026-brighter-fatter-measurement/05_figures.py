#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curve, pooled slope with
controls + per-detector slopes, pixel moment-vs-catalogue check. Single
group (1026 F146); panels show the one exposure honestly."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_1026bf"


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    g = amp.sort_values("magbin")
    centers = 17.5 + g["magbin"].to_numpy(dtype=float)
    ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=5, lw=1.4, label="ln fwhm")
    ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=5, lw=1.1, label="ln semimajor")
    for c, v in zip(centers, g["med_rel_lnfwhm"]):
        ax.annotate(f"{v:+.3f}", (c, v), fontsize=8, textcoords="offset points", xytext=(0, 7), ha="center")
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set_xlabel("mag bin centre (AB)"); ax.set_ylabel("median ln size relative to detector median")
    ax.set_title("1026 F146 (single exposure): relative PSF size vs magnitude\nBrighter-fatter: left points ABOVE right", fontsize=10)
    ax.legend(fontsize=9)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=130)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    r = pool.iloc[0]; d = det.iloc[0]
    ax.errorbar([0], [r.b_lnfwhm], yerr=[r.se_lnfwhm], fmt="o", ms=6, color="k", capsize=3, label="pooled slope +- analytic SE")
    ax.plot([-0.25, 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
    ax.plot([-0.25, 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2, label="+-1 scramble SD (C1)")
    ax.plot(0, d.b_spatial, "x", color="b", ms=8, label="spatial-demeaned (C3)")
    ax.plot(0, d.b_half0, "^", color="g", ms=6, label="random half 0 (C2)")
    ax.plot(0, d.b_half1, "v", color="g", ms=6, mfc="none", label="random half 1 (C2)")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(0.28, -0.020, " planted -0.020/mag", fontsize=8, color="0.4", va="center")
    ax.set_xlim(-0.5, 0.75); ax.set_xticks([0]); ax.set_xticklabels(["1026\nF146"])
    ax.set_ylabel("b(ln fwhm) per mag")
    ax.set_title("Pooled flux slope, single group\n(red ticks = +-1 scramble SD)", fontsize=10)
    ax.legend(fontsize=8, loc="best")
    ax = axes[1]
    ax.errorbar(perdet["det"], perdet["b_lnfwhm"], yerr=perdet["se_lnfwhm"], fmt="o", ms=4, capsize=2)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.set_xlabel("detector"); ax.set_ylabel("per-detector b(ln fwhm) per mag")
    ax.set_title("Per-detector slopes (18 detectors, one exposure)", fontsize=10)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
    ax = axes[0]
    if len(pix):
        ax.scatter(pix["mag"], np.log(pix["R_moment"]), s=12, alpha=0.7)
        ax.set_title(f"P1 ln R_moment vs mag (n={len(pix)})", fontsize=9)
    else:
        ax.set_title("P1: no kept stars", fontsize=9)
    ax.set_xlabel("catalogue mag"); ax.set_ylabel("ln moment size R (pixels)")
    ax = axes[1]
    if len(pix):
        ax.scatter(np.log(pix["fwhm_cat"]), np.log(pix["R_moment"]), s=12, alpha=0.7)
    ax.set_xlabel("ln catalogue fwhm"); ax.set_ylabel("ln R_moment")
    ax.set_title("Pixel moment size vs catalogue fwhm", fontsize=9)
    ax = axes[2]
    if len(pix):
        ax.scatter(pix["mag"], np.log(pix["fwhm_cat"]), s=12, alpha=0.7)
    ax.set_xlabel("catalogue mag"); ax.set_ylabel("ln catalogue fwhm")
    ax.set_title("Catalogue fwhm vs mag on P1 stars", fontsize=9)
    fig.suptitle("Pixel subset P1 (1026 F146 single exposure, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
