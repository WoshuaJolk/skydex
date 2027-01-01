#!/usr/bin/env python3
"""Figures (frozen RULES): amplitude mag-bin curves per group, pooled slopes
with scramble band + per-detector slopes + isolation ladder, pixel check."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_bulgebf"


def main():
    amp = pd.read_csv(f"{WORK}/amplitudes_bins.csv")
    pool = pd.read_csv(f"{WORK}/slopes_pooled.csv")
    det = pd.read_csv(f"{WORK}/detection.csv")
    per_sf_det = pd.read_csv(f"{WORK}/slopes_per_subfield_detector.csv")
    iso = pd.read_csv(f"{WORK}/slopes_isolation.csv")

    groups = sorted(amp["group"].drop_duplicates().tolist())
    ncol = 3
    nrow = int(np.ceil(len(groups) / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(11, 2.6 * nrow), squeeze=False)
    for ax, gv in zip(axes.flat, groups):
        g = amp[amp["group"] == gv].sort_values("magbin")
        centers = 17.5 + g["magbin"].to_numpy(dtype=float)
        ax.plot(centers, g["med_rel_lnfwhm"], "o-", ms=4, lw=1.2, label="ln fwhm")
        ax.plot(centers, g["med_rel_lnsemi"], "s--", ms=4, lw=1.0, label="ln semimajor")
        ax.axhline(0, color="0.7", lw=0.8)
        ax.set_title(f"{gv}", fontsize=9)
        ax.set_xlabel("mag bin centre", fontsize=8); ax.tick_params(labelsize=8)
    for ax in axes.flat[len(groups):]:
        ax.axis("off")
    axes.flat[0].legend(fontsize=8)
    fig.suptitle("Bulge 1054: relative PSF size vs magnitude (median within detector-exposure; brighter at left). Brighter-fatter: left ABOVE right. Isolation nn>2 arcsec (primary).", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.97])
    fig.savefig(f"{WORK}/fig_amplitudes.png", dpi=72)  # <=150 KB image limit (14 panels)
    plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    ax = axes[0]
    labels = pool["group"].tolist()
    y = pool["b_lnfwhm"].to_numpy(dtype=float)
    x = np.arange(len(pool))
    ax.errorbar(x, y, yerr=pool["se_lnfwhm"], fmt="o", ms=4, color="k", capsize=2, label="pooled slope +- analytic SE")
    dmap = {r.group: r for r in det.itertuples()}
    for i, r in enumerate(pool.itertuples()):
        d = dmap.get(r.group)
        if d is not None and hasattr(d, "scramble_sd") and np.isfinite(getattr(d, "scramble_sd", np.nan)):
            ax.plot([i - 0.25, i + 0.25], [d.scramble_sd, d.scramble_sd], color="r", lw=2)
            ax.plot([i - 0.25, i + 0.25], [-d.scramble_sd, -d.scramble_sd], color="r", lw=2)
            ax.plot(i, d.b_spatial, "x", color="b", ms=7, label="spatial-demeaned (C3)" if i == 0 else None)
            ax.plot(i, d.b_half0, "^", color="g", ms=5, label="exposure half 0 (C2)" if i == 0 else None)
            ax.plot(i, d.b_half1, "v", color="g", ms=5, mfc="none", label="exposure half 1 (C2)" if i == 0 else None)
    ax.axhline(0, color="0.6", lw=0.8)
    ax.axhline(-0.020, color="0.8", ls=":", lw=1)
    ax.text(len(pool) - 0.5, -0.020, " planted -0.020/mag", fontsize=8, color="0.4")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=7, rotation=45, ha="right")
    ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Pooled flux slope per group\nred ticks = +-1 scramble SD (C1); gated groups only have C2/C3", fontsize=10)
    ax.legend(fontsize=8)
    ax = axes[1]
    f146 = per_sf_det[per_sf_det["filt"] == "F146"]
    for sf, g in f146.groupby("subfield"):
        ax.scatter(g["det"], g["b_lnfwhm"], s=16, alpha=0.65, label=f"sf{int(sf)}")
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("detector", fontsize=9); ax.set_ylabel("per-detector b(ln fwhm) per mag", fontsize=9)
    ax.set_title("Per-detector slopes, F146 by subfield", fontsize=10)
    ax.legend(fontsize=8, title="subfield", ncol=2)
    ax = axes[2]
    piv = iso.pivot_table(index="group", columns="nn_min", values="b_lnfwhm")
    for gv, r in piv.iterrows():
        xs = [c for c in (1.0, 2.0, 3.0) if c in piv.columns and np.isfinite(r.get(c, np.nan))]
        if xs:
            ax.plot(xs, [r[c] for c in xs], "o-", ms=4, lw=1.1, label=str(gv))
    ax.axhline(0, color="0.6", lw=0.8)
    ax.set_xlabel("isolation cut nn_distance >", fontsize=9); ax.set_ylabel("b(ln fwhm) per mag", fontsize=9)
    ax.set_title("C8 isolation ladder (F146): slope vs neighbour cut", fontsize=10)
    ax.legend(fontsize=7, ncol=2)
    fig.tight_layout()
    fig.savefig(f"{WORK}/fig_slopes.png", dpi=110)
    plt.close(fig)

    try:
        pix = pd.read_csv(f"{WORK}/pixel_subset.csv")
    except Exception:
        pix = pd.DataFrame()
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), squeeze=False)
    for ax, sf in zip(axes[0], [0, 2, 5]):
        g = pix[pix["subfield"] == sf] if len(pix) and "subfield" in pix else pix
        if len(g):
            ax.scatter(g["mag"], np.log(g["R_moment"]), s=9, alpha=0.6)
            ax.set_title(f"sf{sf} P1: ln R_moment vs mag (n={len(g)})", fontsize=9)
        else:
            ax.set_title(f"sf{sf} P1: no stars", fontsize=9)
        ax.set_xlabel("catalogue mag", fontsize=8); ax.tick_params(labelsize=8)
    axes[0, 0].set_ylabel("ln moment size R (pixels)", fontsize=9)
    ax = axes[0, 1]
    if len(pix):
        for sf, g in pix.groupby("subfield"):
            ax.scatter(np.log(g["fwhm_cat"]), np.log(g["R_moment"]), s=9, alpha=0.6, label=f"sf{int(sf)}")
        ax.legend(fontsize=8)
    ax.set_xlabel("ln catalogue fwhm", fontsize=8); ax.set_ylabel("ln R_moment", fontsize=8)
    ax.set_title("Pixel moment size vs catalogue fwhm (same stars)", fontsize=9)
    ax = axes[0, 2]
    if len(pix):
        for sf, g in pix.groupby("subfield"):
            ax.scatter(g["mag"], np.log(g["fwhm_cat"]), s=9, alpha=0.6, label=f"sf{int(sf)}")
        ax.legend(fontsize=8)
    ax.set_xlabel("catalogue mag", fontsize=8); ax.set_ylabel("ln catalogue fwhm", fontsize=8)
    ax.set_title("Catalogue fwhm vs mag on P1 stars", fontsize=9)
    fig.suptitle("Pixel verification subset P1 (index-0 F146 exposure of sf0/sf2/sf5, detectors 1/9/18, nn>2)", fontsize=10)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(f"{WORK}/fig_pixel.png", dpi=110)
    plt.close(fig)
    print("FIGS_DONE")


if __name__ == "__main__":
    main()
