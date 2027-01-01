#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curve per (epoch,filt),
pooled slopes with scramble band + per-detector slopes, pixel
moment-vs-catalogue check per group."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_1043bf"
GROUPS = [("E1", "F062"), ("E1", "F158"), ("E2", "F062"), ("E2", "F158"),
          ("E3", "F062"), ("E3", "F158")]


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary_Sn50")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    fig, ax = plt.subplots(1, 1, figsize=(7, 4.2))
    for (ep, filt) in GROUPS:
        g = amp[(amp["epoch"] == ep) & (amp["filt"] == filt)].sort_values("magbin")
        if not len(g):
            continue
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=5, lw=1.3, label=f"{ep} {filt} ln fwhm")
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set_title("1043: relative catalogue PSF size vs magnitude\n(median within detector-exposure; brighter at left)", fontsize=10)
    ax.set_xlabel("mag bin centre", fontsize=9); ax.tick_params(labelsize=9)
    ax.set_ylabel("median relative ln fwhm", fontsize=9)
    ax.legend(fontsize=8, ncol=2)
    fig.suptitle("Brighter-fatter: left points ABOVE right.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=110)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axes[0]
    labels = []
    xs = []
    for i, (ep, filt) in enumerate(GROUPS):
        r = pool[(pool["epoch"] == ep) & (pool["filt"] == filt)]
        d = det[(det["epoch"] == ep) & (det["filt"] == filt)]
        if not len(r) or not len(d):
            continue
        r = r.iloc[0]; d = d.iloc[0]
        ax.errorbar([i], [r["b_lnfwhm"]], yerr=[r["se_lnfwhm"]], fmt="o", ms=6, color="k", capsize=3)
        ax.plot([i - 0.18, i + 0.18], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
        ax.plot([i - 0.18, i + 0.18], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
        ax.plot(i, d.b_spatial, "x", color="b", ms=9)
        ax.plot(i, d.b_half0, "^", color="g", ms=8)
        ax.plot(i, d.b_half1, "v", color="g", ms=8)
        labels.append(f"{ep}\n{filt}"); xs.append(i)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(len(labels) - 0.5, -0.020, " planted -0.020/mag", fontsize=8, color="0.4")
    ax.set_xticks(xs); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled slopes per (epoch,filter)\npoint +-SE; red ticks +-1 scramble SD; x C3; triangles C2", fontsize=9)
    ax = axes[1]
    for i, (ep, filt) in enumerate(GROUPS):
        g = perdet[(perdet["epoch"] == ep) & (perdet["filt"] == filt)]
        ax.scatter(np.full(len(g), i) + (g["det"].to_numpy(dtype=float) - 9.5) * 0.02,
                   g["b_lnfwhm"], s=18, alpha=0.7, label=f"{ep} {filt}")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xticks(xs if xs else range(len(GROUPS)))
    ax.set_xticklabels(labels if labels else GROUPS, fontsize=8)
    ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes (jittered by detector)", fontsize=10)
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    try:
        pixc = pd.read_csv(f"{WORK}/pixel_counts.csv")
    except Exception:
        pixc = pd.DataFrame()
    fig, axes = plt.subplots(2, 3, figsize=(12, 6.4), squeeze=False)
    for j, (ep, filt) in enumerate(GROUPS):
        ax = axes[j // 3, j % 3]
        sub = pix[(pix["epoch"] == ep) & (pix["filt"] == filt)] if len(pix) else pix
        if len(sub):
            ax.scatter(sub["mag"], np.log(sub["R_moment"]), s=12, alpha=0.6)
            ax.set_title(f"P1 {ep} {filt}: ln R vs mag (n={len(sub)})", fontsize=9)
        else:
            tot_cat = tot_dq = 0
            if len(pixc):
                c = pixc[(pixc["epoch"] == ep) & (pixc["filt"] == filt)]
                tot_cat = int(c["n_catalogue"].sum()); tot_dq = int(c["n_dq_excluded"].sum())
            ax.set_title(f"P1 {ep} {filt}: kept 0 of {tot_cat} (DQ {tot_dq})", fontsize=9)
            ax.text(0.5, 0.55, "frozen DQ rule:\nall catalogue stars excluded", ha="center",
                    va="center", fontsize=9, transform=ax.transAxes)
        ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
        ax.set_ylabel("ln moment size R (pixels)", fontsize=9)
    fig.suptitle("Pixel verification subset P1 (first subset exposure per group, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
