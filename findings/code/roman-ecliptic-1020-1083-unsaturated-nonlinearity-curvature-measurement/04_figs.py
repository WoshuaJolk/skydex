#!/usr/bin/env python3
"""Figures for muse_eclipticnonlin (frozen RULES). PNG <=150 KB each. Kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WORK = "work/muse_eclipticnonlin"
ID = "roman-ecliptic-1020-1083-unsaturated-nonlinearity-curvature-measurement"
SK = f"skydex/muse_eclipticnonlin/{ID}"
os.makedirs(SK, exist_ok=True)
binned = pd.read_csv(f"{WORK}/binned_medians.csv", dtype={"prog": str, "tclass": str})
pooled = pd.read_csv(f"{WORK}/curvature_pooled.csv", dtype={"prog": str, "tclass": str})
diag = pd.read_csv(f"{WORK}/bright_excess_diag.csv", dtype={"prog": str, "tclass": str})
pix = pd.read_csv(f"{WORK}/pixel_subset.csv", dtype={"prog": str, "tclass": str})

units = sorted(pooled[["prog", "tclass"]].drop_duplicates().itertuples(index=False, name=None))

# fig1: binned medians per (prog,tclass) unit, one line per filter
fig, axes = plt.subplots(1, len(units), figsize=(4.2 * len(units), 3.4), sharey=True)
if len(units) == 1:
    axes = [axes]
p = binned[(binned["det"] == -1) & (binned["bin_lo"] < 21)]
for ax, (prog, tc) in zip(axes, units):
    for filt, g in p[(p["prog"] == prog) & (p["tclass"] == tc)].groupby("filt"):
        g = g.sort_values("bin_lo")
        ax.errorbar(g["bin_lo"] + 0.5, g["median"], yerr=g["se"], marker="o", ms=3, lw=1.1, label=filt)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_title(f"{prog} {tc}"); ax.set_xlabel("Gaia-predicted Roman mag")
    ax.set_xlim(16.8, 21.2); ax.grid(alpha=0.3); ax.legend(fontsize=6, ncol=2)
axes[0].set_ylabel("median r = mag_obs - mag_pred (mag)")
fig.suptitle("Residual vs Gaia-predicted magnitude, pooled per (program, exposure-time class, filter)\nclasses never pooled; bins 21-22 excluded (sample truncation, see tables)")
fig.tight_layout()
fig.savefig(f"{SK}/fig_binned.png", dpi=130)
plt.close(fig)

# fig2: pooled q per (prog,tclass,filt) with scramble SD
fig, ax = plt.subplots(figsize=(10, 4.2))
pp = pooled.copy()
pp["lab"] = pp["prog"] + " " + pp["tclass"] + " " + pp["filt"]
pp = pp.sort_values("q")
ax.errorbar(pp["q"], range(len(pp)), xerr=pp["scr_sd"], fmt="o", ms=4, lw=1, color="#257de0")
ax.axvline(0, color="k", lw=0.8)
for i, (_, r) in enumerate(pp.iterrows()):
    ax.text(r["q"] + (0.004 if r["q"] >= 0 else -0.004), i, r["lab"], va="center",
            ha="left" if r["q"] >= 0 else "right", fontsize=8, clip_on=False)
ax.set_yticks([])
ax.set_xlabel("pooled quadratic curvature q (mag per mag^2), fit domain mag_pred 17-21; bars = scramble SD (200 perms)")
ax.set_title("Curvature q per (program, exposure-time class, filter), pooled over detectors, never across classes")
ax.grid(alpha=0.3, axis="x")
fig.tight_layout()
fig.savefig(f"{SK}/fig_q.png", dpi=130)
plt.close(fig)

# fig3: bright-end excess diagnostic D1
fig, ax = plt.subplots(figsize=(10, 4.2))
rows = []
for _, r in diag.iterrows():
    lab = f"{r['prog']} {r['tclass']} {r['filt']}"
    if pd.notna(r.get("excess_18_19")):
        rows.append((lab + " [18,19)", r["excess_18_19"], r["se_18_19"]))
    if pd.notna(r.get("excess_17_18")):
        rows.append((lab + " [17,18)", r["excess_17_18"], r["se_17_18"]))
rows.sort(key=lambda t: t[1])
ax.errorbar([t[1] for t in rows], range(len(rows)), xerr=[t[2] for t in rows], fmt="o", ms=4, lw=1, color="#257de0")
ax.axvline(0, color="k", lw=0.8)
for i, t in enumerate(rows):
    ax.text(t[1] - 0.01, i, t[0], va="center", ha="right", fontsize=8, clip_on=False)
ax.set_yticks([])
ax.set_xlabel("bright-end excess r (mag): observed minus faint-linear extrapolation; positive = flux suppression")
ax.set_title("D1 diagnostic: bright-end excess beyond the faint-end relation, per exposure-time class")
ax.grid(alpha=0.3, axis="x")
fig.tight_layout()
fig.savefig(f"{SK}/fig_excess.png", dpi=130)
plt.close(fig)

# fig4: pixel subset aper8/psf vs catalogue mag, per (prog,tclass)
fig, axes = plt.subplots(1, len(units), figsize=(4.2 * len(units), 3.2), sharey=True)
if len(units) == 1:
    axes = [axes]
for ax, (prog, tc) in zip(axes, units):
    g = pix[(pix["prog"] == prog) & (pix["tclass"] == tc)]
    ok = g[g["aper8_over_psf"].notna()]
    ax.scatter(ok["mag"], ok["aper8_over_psf"], s=14, c="#257de0", label=f"n={len(ok)}")
    ax.axhline(1.0, color="k", lw=0.8); ax.axhspan(0.7, 1.4, color="g", alpha=0.12)
    ax.set_title(f"{prog} {tc} F158 pixel subset"); ax.set_xlabel("catalogue mag"); ax.grid(alpha=0.3)
    ax.set_ylim(0, 2.2)
axes[0].set_ylabel("L2 aperture (R=8 pix) / catalogue psf_flux")
fig.suptitle("Pixel second way (P1): aperture-to-catalogue flux ratio; shaded band is the frozen pass range 0.7-1.4")
fig.tight_layout()
fig.savefig(f"{SK}/fig_pixel.png", dpi=130)
plt.close(fig)
for f in ["fig_binned.png", "fig_q.png", "fig_excess.png", "fig_pixel.png"]:
    print(f, os.path.getsize(f"{SK}/{f}"))
print("FIGS_DONE")
