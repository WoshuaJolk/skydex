"""05 figures (Amendment A1): (1) onset - star-filter residual vs Gaia G,
per filter, with +/-0.10/0.20 mag gate lines; (2) per-cell median residuals.
Both <=150 KB PNG. Numbers come from star_filter_all.csv / cells.csv."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticbrightflux")
ID = "roman-ecliptic-bright-star-saturated-flux-recovery-measurement"
SKY = os.path.join(ROOT, "skydex/muse_eclipticbrightflux", ID)
os.makedirs(SKY, exist_ok=True)
sf = pd.read_csv(os.path.join(W, "star_filter_all.csv"))
if sf["in_colour_range"].dtype == object:
    sf["in_colour_range"] = sf.in_colour_range.astype(str).str.strip().str.lower().isin(["true", "1"])
sf = sf[np.isfinite(sf.resid) & (sf.in_colour_range == True)]
cells = pd.read_csv(os.path.join(W, "cells.csv"), dtype={"prog": str})

fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.9), sharey=True)
for ax, (lo, hi, title) in zip(axes, [(16.5, 19.0, "fit controls: binned medians (0.25 mag bins)"),
                                     (2.0, 13.0, "bright sample G<13 (scatter)")]):
    d = sf[(sf.phot_g_mean_mag >= lo) & (sf.phot_g_mean_mag < hi if hi == 13.0 else sf.phot_g_mean_mag <= hi)]
    for filt in sorted(d.filt.unique()):
        dd = d[d.filt == filt]
        if hi == 13.0:
            ax.scatter(dd.phot_g_mean_mag, dd.resid, s=8, alpha=0.55, label=filt)
        else:
            bins = np.arange(lo, hi + 0.25, 0.25)
            ctr = 0.5 * (bins[:-1] + bins[1:])
            med = [np.median(dd.resid[(dd.phot_g_mean_mag >= a) & (dd.phot_g_mean_mag < b)]) if ((dd.phot_g_mean_mag >= a) & (dd.phot_g_mean_mag < b)).any() else np.nan
                   for a, b in zip(bins[:-1], bins[1:])]
            ax.plot(ctr, med, "o-", ms=3, lw=1, label=filt)
    ax.axhline(0, color="k", lw=0.8)
    ax.axhline(0.10, color="k", ls="--", lw=0.8); ax.axhline(-0.10, color="k", ls="--", lw=0.8)
    ax.axhline(0.20, color="0.5", ls=":", lw=0.8); ax.axhline(-0.20, color="0.5", ls=":", lw=0.8)
    ax.set_title(title, fontsize=10); ax.set_xlabel("Gaia G (mag)")
    ax.set_ylim(-1.2, 8.0); ax.grid(alpha=0.3)
axes[0].set_ylabel("residual: measured AB - Gaia-predicted AB (mag)\n(+ = flux missing)")
axes[1].legend(fontsize=7, loc="upper left")
fig.suptitle("Onset of flux loss vs brightness, programs 1020/1083 (per star x filter medians)")
fig.tight_layout()
fig.savefig(os.path.join(SKY, "fig_resid_onset.png"), dpi=90)
plt.close(fig)

fig, ax = plt.subplots(figsize=(7.5, 4.4))
cc = cells[(cells.n_det > 0) & np.isfinite(cells.med_resid)].copy()
pool = pd.read_csv(os.path.join(W, "cells_pooled.csv"), dtype={"prog": str})
pf = pool[pool.level == "prog+filt"].copy()
# faint per-cell medians (332 cells; no labels - full table in bundle)
for prog, col in [("1020", "tab:blue"), ("1083", "tab:orange")]:
    d = cc[cc.prog == prog]
    ax.scatter(d.med_resid, np.random.default_rng(7).normal(0, 0.55, len(d)), s=7, alpha=0.35, c=col)
pf = pf.sort_values(["key"])
y = np.arange(len(pf))
ax.errorbar(pf.med_resid, y, xerr=pf.mad_sig.fillna(0), fmt="o", ms=5, capsize=3, color="k")
ax.axvline(0, color="k", ls="--", lw=1)
ax.axvline(0.10, color="0.5", ls=":", lw=0.9); ax.axvline(-0.10, color="0.5", ls=":", lw=0.9)
ax.set_yticks(y); ax.set_yticklabels([str(k).strip("()").replace("'", "").replace(", ", " ") for k in pf.key], fontsize=8)
ax.set_xlabel("bright residual (mag); black: pooled median +/- MAD; faint: per-cell medians")
ax.set_title("Bright residuals by program/filter, 1020/1083")
ax.grid(alpha=0.3, axis="x")
fig.tight_layout()
fig.savefig(os.path.join(SKY, "fig_cells.png"), dpi=90)
plt.close(fig)
for f in ("fig_resid_onset.png", "fig_cells.png"):
    print(f, os.path.getsize(os.path.join(SKY, f)), "bytes")
print("DONE 05_figures")
