import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "./work/muse_gaiadr4brightflux"
S = "./skydex/muse_gaiadr4brightflux/roman-gaia-dr4-bright-star-flux-recovery-measurement"
os.makedirs(S, exist_ok=True)
meas = pd.read_csv(f"{W}/measurements_ratio.csv")
bright = meas[(meas.kind == "bright") & meas.quality & np.isfinite(meas.R_corr)].copy()

# fig_ratio
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6))
for filt, g in bright.groupby("filt"):
    axes[0].scatter(g.G, g.R_corr, s=6, alpha=0.55, label=filt)
    axes[1].scatter(g.pred_AB, g.R_corr, s=6, alpha=0.55, label=filt)
for ax, lab in ((axes[0], "Gaia G (mag)"), (axes[1], "Gaia-predicted Roman AB")):
    ax.axhline(1.0, color="k", lw=0.8); ax.set_yscale("log"); ax.set_xlabel(lab); ax.set_ylabel("R_corr = F_tot/F_pred/C")
    ax.set_ylim(0.02, 5); ax.grid(alpha=0.3)
axes[0].legend(markerscale=2, fontsize=8)
fig.tight_layout(); fig.savefig(f"{S}/fig_ratio.png", dpi=100); plt.close(fig)

# fig_growth
grow = pd.read_csv(f"{W}/growth.csv")
fig, ax = plt.subplots(figsize=(6, 3.8))
radii = [5, 10, 20, 40, 70, 100]
for _, r in grow.iterrows():
    y = [r[f"med_F{rr}_over_pred"] for rr in radii]
    sty = "-" if r.kind == "bright" else "--"
    ax.plot(radii, y, sty + "o", label=f"{r.kind} {r.filt} n={int(r.n)}")
ax.axhline(1.0, color="k", lw=0.8); ax.set_xscale("log"); ax.set_xlabel("aperture radius (px)")
ax.set_ylabel("median F(R)/F_pred/C"); ax.grid(alpha=0.3); ax.legend(fontsize=7, ncol=2)
fig.tight_layout(); fig.savefig(f"{S}/fig_growth.png", dpi=100); plt.close(fig)

# fig_detector
det = pd.read_csv(f"{W}/per_detector.csv")
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar([f"wfi{int(d):02d}" for d in det.det], det.med_Rcorr)
ax.axhline(1.0, color="k", lw=0.8); ax.set_ylabel("median R_corr"); ax.set_xlabel("detector")
ax.set_ylim(0, max(1.3, float(det.med_Rcorr.max()) * 1.15)); ax.grid(axis="y", alpha=0.3)
for i, r in det.iterrows():
    ax.text(i, r.med_Rcorr + 0.02, str(int(r.n)), ha="center", fontsize=7)
fig.tight_layout(); fig.savefig(f"{S}/fig_detector.png", dpi=100); plt.close(fig)

# fig_stamps montage from example stamps (brightest available per filter stored in 02)
st = np.load(f"{W}/example_stamps.npz")
keys = [k for k in st.files if not k.endswith("_b")][:4]
fig, axes = plt.subplots(1, len(keys), figsize=(3.2 * len(keys), 3.2))
if len(keys) == 1: axes = [axes]
for ax, k in zip(axes, keys):
    a = st[k]
    v = np.nanpercentile(np.abs(a[np.isfinite(a)]), 99.5) if np.isfinite(a).any() else 1
    ax.imshow(np.arcsinh(a / (0.02 * v + 1e-9)), cmap="gray", origin="lower")
    ax.set_title(k, fontsize=9); ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig(f"{S}/fig_stamps.png", dpi=90); plt.close(fig)
for f in ("fig_ratio.png", "fig_growth.png", "fig_detector.png", "fig_stamps.png"):
    p = f"{S}/{f}"; print(f, os.path.getsize(p), flush=True)
