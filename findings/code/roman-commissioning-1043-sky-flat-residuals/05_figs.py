"""muse_1043skyflat 05_figs: figures (sizes checked; viewed by coordinator).

fig_maps.png       18-detector mean arcmin maps for the filter with the
                   most REPRODUCIBLE-PATTERN maps (ties by name), else
                   the filter with the most measurable maps.
fig_rms_split.png  real vs shuffle amplitude, split r vs null, r dists.
fig_focalplane.png per-filter focal-plane delta patterns (2x4 panels).
All PNGs <=150 KB target; sizes printed.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1043skyflat"
DET_ORDER = [f"wfi{d:02d}" for d in range(1, 19)]
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7})


def fig_maps():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    Z = np.load(f"{W}/maps_store.npz")
    repc = M[M.verdict == "REPRODUCIBLE-PATTERN"].groupby("filt").size()
    if len(repc):
        filt = sorted(repc.index)[int(np.argmax([repc[f] for f in sorted(repc.index)]))]
    else:
        measc = M.groupby("filt")["measurable"].sum()
        filt = sorted(measc.index)[int(np.argmax([measc[f] for f in sorted(measc.index)]))]
    fig, axes = plt.subplots(3, 6, figsize=(9.0, 4.6), sharex=True, sharey=True)
    vals = []
    for det in DET_ORDER:
        k = f"{filt}_{det}"
        if k in Z and np.isfinite(Z[k]).any():
            vals.append(float(np.nanmax(np.abs(Z[k]))) * 1e3)
    vmax = float(np.nanmedian(vals) * 2.5) if vals else 1.0
    if not np.isfinite(vmax) or vmax <= 0:
        vmax = 1.0
    im = None
    for i, det in enumerate(DET_ORDER):
        a = axes[i // 6, i % 6]
        k = f"{filt}_{det}"
        m = Z[k] * 1e3 if k in Z else np.full((8, 8), np.nan)
        im = a.imshow(m, origin="lower", cmap="RdBu_r", vmin=-vmax, vmax=vmax, extent=[0, 7.4, 0, 7.4])
        a.set_title(det, fontsize=5, pad=1.5)
        row = M[(M.filt == filt) & (M.det == det)]
        if len(row):
            v = row.iloc[0]["verdict"]
            a.text(0.03, 0.03, "R" if v == "REPRODUCIBLE-PATTERN" else "n",
                   transform=a.transAxes, fontsize=5,
                   color="crimson" if v == "REPRODUCIBLE-PATTERN" else "gray")
        a.tick_params(labelleft=False, labelbottom=False, length=0)
    fig.suptitle(f"1043 {filt}: pooled (mean of epoch maps) fractional residual x1e3 (arcmin bins; R = passes frozen gates)", fontsize=7)
    fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.85, label="frac resid x1e3")
    fig.savefig(f"{W}/fig_maps.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


def fig_rms_split():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    S = pd.read_csv(f"{W}/shuffle_dists.csv")
    mm = M[M.measurable == True].copy()
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.4))
    if len(mm) == 0:
        axes[0].text(0.5, 0.5, "no measurable maps", ha="center")
        fig.tight_layout(); fig.savefig(f"{W}/fig_rms_split.png", dpi=100, bbox_inches="tight"); plt.close(fig); return
    rep = mm[mm.verdict == "REPRODUCIBLE-PATTERN"]
    nr = mm[mm.verdict != "REPRODUCIBLE-PATTERN"]
    axes[0].scatter(nr.A8_shuffle_med_1e3, nr.A8_1e3, s=8, alpha=0.5, label="no-repro")
    axes[0].scatter(rep.A8_shuffle_med_1e3, rep.A8_1e3, s=18, marker="*", color="crimson", label="REPRO")
    lim = [0.5 * np.nanmin([*mm.A8_1e3, *mm.A8_shuffle_med_1e3]), 2 * np.nanmax([*mm.A8_1e3, *mm.A8_shuffle_med_1e3])]
    axes[0].plot(lim, lim, "k--", lw=0.6); axes[0].plot(lim, [2 * lim[0], 2 * lim[1]], "k:", lw=0.6)
    axes[0].set_xscale("log"); axes[0].set_yscale("log")
    axes[0].set_xlabel("shuffle median A8 (1e-3)"); axes[0].set_ylabel("real A8 (1e-3)")
    axes[0].legend(fontsize=4.5)
    axes[0].set_title("amplitude vs shuffle floor")
    axes[1].scatter(mm.r_cross_shuffle_p95, mm.r_cross_min, s=8, alpha=0.6)
    axes[1].scatter(rep.r_cross_shuffle_p95, rep.r_cross_min, s=18, marker="*", color="crimson")
    axes[1].axhline(0.5, color="crimson", lw=0.7, ls="--")
    axes[1].set_xlabel("shuffle cross-epoch min-pair r p95"); axes[1].set_ylabel("real cross-epoch min-pair r")
    axes[1].set_title("cross-epoch reproducibility vs null")
    bins = np.linspace(-1, 1, 41)
    shcol = "r_cross_sh" if "r_cross_sh" in S else "r_sh"
    axes[2].hist(S[shcol].dropna(), bins=bins, alpha=0.6, label="shuffled", density=True)
    axes[2].hist(mm.r_cross_min.dropna(), bins=bins, alpha=0.6, label="real", density=True)
    axes[2].axvline(0.5, color="crimson", lw=0.7, ls="--")
    axes[2].set_xlabel("cross-epoch min-pair r"); axes[2].legend(fontsize=5)
    axes[2].set_title("cross-epoch r distributions")
    fig.tight_layout()
    fig.savefig(f"{W}/fig_rms_split.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


def fig_focalplane():
    FP = pd.read_csv(f"{W}/focalplane_summary.csv")
    Z = np.load(f"{W}/focalplane_store.npz")
    filts = sorted(FP.filt.unique()) if len(FP) else []
    fig, axes = plt.subplots(2, 4, figsize=(10.5, 5.2))
    axes = axes.ravel()
    for ax in axes:
        ax.axis("off")
    for ax, filt in zip(axes, filts):
        ax.axis("on")
        r = FP[FP.filt == filt].iloc[0]
        dbar = Z[f"{filt}_dbar"] * 1e3
        xy = Z[f"{filt}_xy"]
        dets = [str(x) for x in Z[f"{filt}_dets"]]
        vmax = float(np.nanmax(np.abs(dbar))) if np.isfinite(dbar).any() else 1.0
        sc = ax.scatter(xy[0] / 3600, xy[1] / 3600, c=dbar, cmap="RdBu_r", s=70, vmin=-vmax, vmax=vmax)
        for i, d in enumerate(dets):
            ax.annotate(d[-2:], (xy[0][i] / 3600, xy[1][i] / 3600), fontsize=4, ha="center", va="center")
        ax.set_title(f"{filt} Cfp={r.C_fp:.2f} (p99 {r.C_fp_null_p99:.2f})" + (" FP" if r.fp_pattern else ""), fontsize=6)
        ax.set_xlabel("focal-plane x (deg)", fontsize=5); ax.set_aspect("equal")
        fig.colorbar(sc, ax=ax, shrink=0.8, label="delta x1e3")
    fig.tight_layout()
    fig.savefig(f"{W}/fig_focalplane.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_maps(); fig_rms_split(); fig_focalplane()
    for f in ("fig_maps.png", "fig_rms_split.png", "fig_focalplane.png"):
        p = f"{W}/{f}"
        print(f, os.path.getsize(p), "bytes", "OK<=150KB" if os.path.getsize(p) <= 150 * 1024 else "TOO BIG")
