#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curves, pooled slopes with
scramble band + per-detector-date slopes, radial/isolation forest, pixels."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_m13bf"
DLABEL = {0: "date 0 (2026-10-02)", 1: "date 1 (2026-11-04/05)"}


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    pool = pool[pool["sample"].str.startswith("primary")]
    det = pd.read_csv(f"{WORK}/detection.csv")
    perdet = pd.read_csv(f"{WORK}/slopes_per_detector.csv")
    crowd = pd.read_csv(f"{WORK}/radial_isolation.csv")

    fig, axes = plt.subplots(1, 2, figsize=(10, 3.6), squeeze=False)
    for ax, d in zip(axes[0], sorted(amp["date"].unique())):
        g = amp[amp.date == d].sort_values("magbin")
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=5, lw=1.3, label="ln fwhm")
        ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=4, lw=1.0, label="ln semimajor")
        ax.axhline(0, color="0.7", lw=0.8)
        ax.set_title(DLABEL.get(int(d), f"date {d}"), fontsize=9)
        ax.set_xlabel("mag bin centre", fontsize=8); ax.tick_params(labelsize=8)
    for ax in axes[0]:
        ax.set_ylabel("median relative ln size", fontsize=8)
    axes[0][0].legend(fontsize=8)
    fig.suptitle("Relative PSF size vs magnitude (M13 stare, F146; brighter at left). Brighter-fatter: left above right.", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=110)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axes[0]
    y = pool["b_lnfwhm"].to_numpy(dtype=float)
    labels = [DLABEL.get(int(d), f"date {d}") for d in pool["date"]]
    x = np.arange(len(pool))
    ax.errorbar(x, y, yerr=pool["se_lnfwhm"], fmt="o", ms=5, color="k", capsize=2, label="pooled slope +- analytic SE")
    dmap = {int(r.date): r for r in det.itertuples()}
    for i, r in enumerate(pool.itertuples()):
        d = dmap.get(int(r.date))
        if d is not None:
            ax.plot([i - 0.25, i + 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
            ax.plot([i - 0.25, i + 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
            ax.plot(i, d.b_spatial, "x", color="b", ms=8, label="spatial-demeaned (C3)" if i == 0 else None)
            ax.plot(i, d.b_half0, "^", color="g", ms=6, label="exposure half 0 (C2)" if i == 0 else None)
            ax.plot(i, d.b_half1, "v", color="g", ms=6, mfc="none", label="exposure half 1 (C2)" if i == 0 else None)
            ax.plot(i, d.b_isolated, "s", color="m", ms=5, label="isolated nn>3 (C8)" if i == 0 else None)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope per date (F146)\nred ticks = +-1 scramble SD (C1)", fontsize=10)
    ax.legend(fontsize=8, loc="upper left")
    ax = axes[1]
    for d, g in perdet.groupby("date"):
        ax.scatter(g["det"], g["b_lnfwhm"], s=16, alpha=0.7, label=DLABEL.get(int(d), f"date {d}"))
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("detector", fontsize=9); ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes by date", fontsize=10)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    # radial / isolation forest
    order = ["r_core60", "r_inner60_180", "r_mid180_540", "r_outer540p",
             "nn_1_2", "nn_2_3", "nn_3_5", "nn_gt5", "isolated_and_rge180"]
    fig, ax = plt.subplots(figsize=(10, 4.4))
    ypos = np.arange(len(order))[::-1]
    for yi, lab in zip(ypos, order):
        g = crowd[crowd["split"] == lab]
        for off, d in enumerate(sorted(g["date"].unique())):
            row = g[g["date"] == d]
            if not len(row) or not np.isfinite(row["b_lnfwhm"].iloc[0]):
                continue
            r = row.iloc[0]
            ax.errorbar(r["b_lnfwhm"], yi + (0.18 if off == 0 else -0.18),
                        xerr=r["se_lnfwhm"], fmt="o", ms=4, capsize=2,
                        color=("#1f77b4" if int(d) == 0 else "#ff7f0e"),
                        label=DLABEL.get(int(d), f"date {d}") if yi == ypos[0] else None)
    ax.axvline(0, color="0.6", lw=0.8)
    ax.set_yticks(ypos); ax.set_yticklabels(order, fontsize=8)
    ax.set_xlabel("b(ln fwhm) per mag (detector-exposure demeaned, primary sample)", fontsize=9)
    ax.set_title("Crowding splits C8: slope by cluster radius and neighbour isolation, per date", fontsize=10)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_crowding.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), squeeze=False)
    for ax, d in zip(axes[0], [0, 1]):
        g = pix[pix["date"] == d] if len(pix) and "date" in pix else pix.iloc[0:0]
        if len(g):
            ax.scatter(g["mag"], np.log(g["R_moment"]), s=9, alpha=0.6)
            ax.set_title(f"date {d} P1: ln R vs mag (n={len(g)})", fontsize=9)
        else:
            ax.set_title(f"date {d} P1: no stars", fontsize=9)
        ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
    axes[0, 0].set_ylabel("ln moment size R (pixels)", fontsize=9)
    ax = axes[0, 1]
    if len(pix):
        for d, g in pix.groupby("date"):
            ax.scatter(np.log(g["fwhm_cat"]), np.log(g["R_moment"]), s=9, alpha=0.6, label=f"date {int(d)}")
        ax.legend(fontsize=8)
    if len(pix):
        xv = np.log(pix["fwhm_cat"].to_numpy(dtype=float))
        xv = xv[np.isfinite(xv)]
        if len(xv):
            ax.set_xlim(float(np.percentile(xv, 0.5)), float(np.percentile(xv, 99.5)))
    ax.set_xlabel("ln catalogue fwhm (axis clipped to 0.5-99.5 percentile)", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("Pixel moment size vs catalogue fwhm", fontsize=9)
    ax = axes[0, 2]
    if len(pix):
        for d, g in pix.groupby("date"):
            ax.scatter(g["r_arcsec"], np.log(g["R_moment"]), s=9, alpha=0.5, label=f"date {int(d)}")
        ax.legend(fontsize=8)
    ax.set_xlabel("cluster radius r (arcsec)", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("P1 stars by cluster radius (crowding)", fontsize=9)
    fig.suptitle("Pixel verification subset P1 (first stride-selected stare exposure per date)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
