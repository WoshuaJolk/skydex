"""muse_skyflat 05_figs: frozen-set figures (viewed before staging).

fig_maps.png        per-program 18-detector mean arcmin residual maps
                    (filter with most measurable maps per program, ties by name)
fig_rms_split.png   real vs shuffle amplitude + split-half reproducibility
fig_focalplane.png  focal-plane delta patterns (per program, filter with max C_fp)
All PNGs written to work/muse_skyflat/ and kept <=150 KB each.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_skyflat"
DET_ORDER = [f"wfi{d:02d}" for d in range(1, 19)]
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7})


def fig_maps():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    Z = np.load(f"{W}/maps_store.npz")
    fig, axes = plt.subplots(3, 1, figsize=(7.2, 9.6))
    for ax, prog in zip(axes, (1049, 1062, 1084)):
        sub_all = M[M.prog == prog]
        if len(sub_all) == 0:
            ax.text(0.5, 0.5, f"{prog}: no maps", ha="center")
            continue
        # Amendment F1: prefer the filter with the most REPRODUCIBLE-PATTERN maps
        repc = sub_all[sub_all.verdict == "REPRODUCIBLE-PATTERN"].groupby("filt").size()
        measc = sub_all.groupby("filt")["measurable"].sum()
        if len(repc) > 0:
            filt = sorted(repc.index)[int(np.argmax([repc[f] for f in sorted(repc.index)]))]
        else:
            cnt = sub_all.groupby("filt")["n_valid_bins"].max().fillna(0)
            filt = sorted(cnt.index)[int(np.argmax(cnt.values))]
        inner = ax.get_subplotspec()
        ax.remove()
        g = fig.add_subfigure(inner)
        g.suptitle(f"{prog} {filt}: mean fractional residual x1e3 (arcmin bins, detector order)", fontsize=7)
        dax = g.subplots(3, 6, sharex=True, sharey=True)
        vals = []
        for det in DET_ORDER:
            k = f"{prog}_{filt}_{det}"
            if k in Z and np.isfinite(Z[k]).any():
                vals.append(float(np.nanmax(np.abs(Z[k]))) * 1e3)
        vmax = np.nanmedian(vals) * 2.5 if len(vals) else 1.0
        if not np.isfinite(vmax) or vmax <= 0:
            vmax = 1.0
        for i, det in enumerate(DET_ORDER):
            a = dax[i // 6, i % 6]
            k = f"{prog}_{filt}_{det}"
            m = Z[k] * 1e3 if k in Z else np.full((8, 8), np.nan)
            im = a.imshow(m, origin="lower", cmap="RdBu_r", vmin=-vmax, vmax=vmax,
                          extent=[0, 7.4, 0, 7.4])
            a.set_title(det, fontsize=5, pad=1.5)
            row = M[(M.prog == prog) & (M.filt == filt) & (M.det == det)]
            if len(row):
                v = row.iloc[0]["verdict"]
                a.text(0.03, 0.03, "R" if v == "REPRODUCIBLE-PATTERN" else "n",
                       transform=a.transAxes, fontsize=5,
                       color="crimson" if v == "REPRODUCIBLE-PATTERN" else "gray")
            a.tick_params(labelleft=False, labelbottom=False, length=0)
        g.colorbar(im, ax=dax.ravel().tolist(), shrink=0.85, label="frac resid x1e3")
    fig.savefig(f"{W}/fig_maps.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


def fig_rms_split():
    M = pd.read_csv(f"{W}/maps_summary.csv")
    S = pd.read_csv(f"{W}/shuffle_dists.csv")
    med = S.groupby(["prog", "filt", "det"])["A8_sh_1e3"].median().rename("A8_sh_med").reset_index()
    M = M.merge(med, on=["prog", "filt", "det"], how="left")
    mm = M[M.measurable == True].copy()
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.4))
    progs = sorted(mm.prog.unique())
    colors = {1049: "C0", 1062: "C1", 1084: "C2"}
    if len(mm) == 0:
        for a in axes:
            a.text(0.5, 0.5, "no measurable maps", ha="center", va="center")
        fig.tight_layout()
        fig.savefig(f"{W}/fig_rms_split.png", dpi=100, bbox_inches="tight")
        plt.close(fig)
        return
    for p in progs:
        s = mm[mm.prog == p]
        rep = s[s.verdict == "REPRODUCIBLE-PATTERN"]
        nr = s[s.verdict != "REPRODUCIBLE-PATTERN"]
        axes[0].scatter(nr.A8_shuffle_med_1e3, nr.A8_1e3, s=8, alpha=0.5, color=colors[p], label=f"{p} no-repro")
        axes[0].scatter(rep.A8_shuffle_med_1e3, rep.A8_1e3, s=18, marker="*", color=colors[p], label=f"{p} REPRO")
    lim = [0.5 * np.nanmin([*mm.A8_1e3, *mm.A8_shuffle_med_1e3]),
           2 * np.nanmax([*mm.A8_1e3, *mm.A8_shuffle_med_1e3])]
    axes[0].plot(lim, lim, "k--", lw=0.6)
    axes[0].plot(lim, [2 * lim[0], 2 * lim[1]], "k:", lw=0.6)
    axes[0].set_xscale("log"); axes[0].set_yscale("log")
    axes[0].set_xlabel("shuffle median A8 (1e-3)"); axes[0].set_ylabel("real A8 (1e-3)")
    axes[0].legend(fontsize=4.5, ncol=2); axes[0].set_title("amplitude vs shuffle floor")
    for p in progs:
        s = mm[mm.prog == p]
        axes[1].scatter(s.r_shuffle_p95, s.r_split, s=8, alpha=0.6, color=colors[p])
    axes[1].axhline(0.5, color="crimson", lw=0.7, ls="--")
    axes[1].set_xlabel("shuffle r p95"); axes[1].set_ylabel("real r_split")
    axes[1].set_title("visit-split reproducibility vs null")
    bins = np.linspace(-1, 1, 41)
    axes[2].hist(S.r_sh.dropna(), bins=bins, alpha=0.6, label="shuffled", density=True)
    axes[2].hist(mm.r_split.dropna(), bins=bins, alpha=0.6, label="real", density=True)
    axes[2].axvline(0.5, color="crimson", lw=0.7, ls="--")
    axes[2].set_xlabel("split-half r"); axes[2].legend(fontsize=5)
    axes[2].set_title("r distributions")
    fig.tight_layout()
    fig.savefig(f"{W}/fig_rms_split.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


def fig_focalplane():
    FP = pd.read_csv(f"{W}/focalplane_summary.csv")
    Z = np.load(f"{W}/focalplane_store.npz")
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
    for ax, prog in zip(axes, (1049, 1062, 1084)):
        sub = FP[FP.prog == prog]
        if len(sub) == 0:
            ax.set_title(f"{prog}: no FP data"); continue
        r = sub.loc[sub.C_fp.idxmax()]
        k = f"{int(r.prog)}_{r.filt}"
        dbar = Z[f"{k}_dbar"] * 1e3
        xy = Z[f"{k}_xy"]
        sc = ax.scatter(xy[0] / 3600, xy[1] / 3600, c=dbar, cmap="RdBu_r",
                        s=90, vmin=-np.nanmax(np.abs(dbar)), vmax=np.nanmax(np.abs(dbar)))
        for i, d in enumerate(DET_ORDER):
            ax.annotate(d[-2:], (xy[0][i] / 3600, xy[1][i] / 3600), fontsize=4, ha="center", va="center")
        ax.set_title(f"{int(r.prog)} {r.filt}: C_fp={r.C_fp:.2f} (null p99 {r.C_fp_null_p99:.2f})"
                     + (" FP-PATTERN" if r.fp_pattern else ""), fontsize=6)
        ax.set_xlabel("focal-plane x (deg)"); ax.set_aspect("equal")
        fig.colorbar(sc, ax=ax, shrink=0.8, label="delta x1e3")
    fig.tight_layout()
    fig.savefig(f"{W}/fig_focalplane.png", dpi=100, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig_maps()
    fig_rms_split()
    fig_focalplane()
    for f in ("fig_maps.png", "fig_rms_split.png", "fig_focalplane.png"):
        p = f"{W}/{f}"
        print(f, os.path.getsize(p), "bytes", "OK<=150KB" if os.path.getsize(p) <= 150 * 1024 else "TOO BIG")
