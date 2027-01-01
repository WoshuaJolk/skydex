#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curves per filter, pooled +
per-detector slopes with scramble band, pixel moment-vs-catalogue check.
Program 1061, imaging filters F062/F106/F146/F158/F213."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_1061bf"
FILTS = ["F062", "F106", "F146", "F158", "F213"]


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")

    # Fig 1: amplitude curves, one line per filter (ln fwhm solid, ln semi dashed faint)
    fig, ax = plt.subplots(1, 1, figsize=(7.5, 4.4))
    for filt in FILTS:
        g = amp[amp["filt"] == filt].sort_values("magbin")
        if not len(g):
            continue
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=6, lw=1.5, label=f"{filt} ln fwhm")
        ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=5, lw=1.0, alpha=0.55, label=f"{filt} ln semimajor")
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set_title("1061: relative PSF size vs magnitude, per filter\n(median within detector-exposure; brighter at left)", fontsize=10)
    ax.set_xlabel("mag bin centre", fontsize=9); ax.tick_params(labelsize=9)
    ax.set_ylabel("median relative ln size", fontsize=9)
    ax.legend(fontsize=7.5, loc="lower left")
    fig.suptitle("Brighter-fatter catalogue trend: left points ABOVE right.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=110)
    plt.close(fig)

    # Fig 2: pooled slopes per filter (left) + per-detector slopes (right)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.4))
    ax = axes[0]
    x = np.arange(len(FILTS))
    detd = det.set_index("filt")
    for i, filt in enumerate(FILTS):
        r = pool[pool["filt"] == filt]
        if not len(r):
            continue
        r = r.iloc[0]; d = detd.loc[filt]
        ax.errorbar([i], [r["b_lnfwhm"]], yerr=[r["se_lnfwhm"]], fmt="o", ms=6, color="k", capsize=3)
        # +-1 scramble SD ticks
        ax.plot([i - 0.18, i + 0.18], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
        ax.plot([i - 0.18, i + 0.18], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
        ax.plot(i, d.b_spatial, "x", color="b", ms=9)
        ax.plot(i, d.b_half0, "^", color="g", ms=8)
        ax.plot(i, d.b_half1, "v", color="g", ms=8)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.set_xticks(x); ax.set_xticklabels(FILTS, fontsize=9)
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope per filter (1061)\nerror=analytic SE; red=+-1 scramble SD; x=C3 spatial; triangles=C2 halves", fontsize=9)
    ax = axes[1]
    rng = np.random.default_rng(7)
    for i, filt in enumerate(FILTS):
        g = perdet[perdet["filt"] == filt]
        if not len(g):
            continue
        ax.scatter(i + rng.uniform(-0.18, 0.18, len(g)), g["b_lnfwhm"], s=28, color="k")
        ax.plot([i - 0.25, i + 0.25], [g["b_lnfwhm"].median(), g["b_lnfwhm"].median()], color="r", lw=2)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xticks(x); ax.set_xticklabels(FILTS, fontsize=9)
    ax.set_xlabel("filter (jitter = detector)", fontsize=9)
    ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes (1061); red bar = median", fontsize=10)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    # Fig 3: pixel subset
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
    fig.suptitle("Pixel verification subset P1 (first F158 subset exposure, detectors 1/9/18)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
