import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Figures F1-F6 (frozen list in RULES). PNG, dpi tuned to stay <=150 KB."""
import json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_kepnonlin"
S = "skydex/muse_kepnonlin/roman-1087-f146-unsaturated-nonlinearity-curvature"
os.makedirs(S, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.titlesize": 10})

res = json.load(open(f"{W}/results.json"))
cal = json.load(open(f"{W}/calib.json"))
bp = pd.read_csv(f"{W}/bins_pooled.csv")
bd = pd.read_csv(f"{W}/bins_perdet.csv")
kd = pd.read_csv(f"{W}/k_perdet.csv")
U = pd.read_parquet(f"{W}/units_fit.parquet")
M = U[U["meas"]].copy()

def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"{S}/{name}", dpi=110)
    plt.close(fig)
    print(name, os.path.getsize(f"{S}/{name}"), flush=True)

# F1 pooled bin medians (populated bins only; [15,16) has n=0 headline units)
bp = bp[bp["n"].fillna(0) > 0].copy()
fig, ax = plt.subplots(figsize=(6.2, 4.0))
xc = bp["bin_lo"].to_numpy(float) + 0.5
ax.errorbar(xc, bp["dlogR"], yerr=bp["se_median"], marker="o", capsize=3, label="pooled median dlogR")
ax.axhline(0, color="gray", lw=0.8)
for _, r in bp.iterrows():
    ax.annotate(f"n={int(r['n'])}", (r["bin_lo"] + 0.5, r["dlogR"]), textcoords="offset points",
                xytext=(0, 8), ha="center", fontsize=8)
ax.set_xlabel("Predicted F146 mag bin centre (faint bin 19-20 = reference)")
ax.set_ylabel("dlogR = median log10(Roman/Gaia-pred) - faint-bin median")
ax.set_title("Kepler 1087 F146: pooled residual curvature (unsaturated)")
ax.legend()
save(fig, "fig1_pooled_bins.png")

# F2 per-detector heatmap of dlogR
piv = bd.pivot(index="det", columns="bin_lo", values="dlogR")
fig, ax = plt.subplots(figsize=(6.2, 4.6))
im = ax.imshow(piv.to_numpy(float), aspect="auto", cmap="RdBu_r", vmin=-0.1, vmax=0.1)
ax.set_xticks(range(5)); ax.set_xticklabels([f"{int(c)}-{int(c)+1}" for c in piv.columns])
ax.set_yticks(range(len(piv))); ax.set_yticklabels([f"wfi{int(i):02d}" for i in piv.index])
for i in range(piv.shape[0]):
    for j in range(piv.shape[1]):
        v = piv.to_numpy(float)[i, j]
        n = bd[(bd["det"] == piv.index[i]) & (bd["bin_lo"] == piv.columns[j])]["n"]
        ax.text(j, i, ("--" if not np.isfinite(v) else f"{v:+.3f}") + (f"\nn={int(n.iloc[0])}" if len(n) else ""),
                ha="center", va="center", fontsize=7)
ax.set_xlabel("Predicted F146 mag bin"); ax.set_ylabel("Detector")
ax.set_title("Per-detector differential logR by flux bin (dex)")
fig.colorbar(im, ax=ax, shrink=0.85)
save(fig, "fig2_perdet_heat.png")

# F3 k per detector
fig, ax = plt.subplots(figsize=(6.2, 4.0))
c2 = res.get("C2b", res["C2"])  # Amendment A7 valid null
ax.errorbar(kd["det"], kd["k"], yerr=kd["se_k"], fmt="o", capsize=3, label="k_det (OLS slope in flux)")
ax.axhline(0, color="gray", lw=0.8)
ax.axhline(float(c2["scramble_k_pooled_p99_abs"]), color="r", ls="--", lw=0.9, label="scramble |k| p99 (pooled)")
ax.axhline(-float(c2["scramble_k_pooled_p99_abs"]), color="r", ls="--", lw=0.9)
ax.axhline(float(res["pooled_k"]), color="k", ls=":", lw=1.0, label=f"pooled k = {float(res['pooled_k']):.5f}")
ax.set_xlabel("Detector"); ax.set_ylabel("k_det [dex per unit x; x=1 at pred mag 19.5]")
ax.set_title("Per-detector flux-slope coefficients")
ax.legend(fontsize=8)
save(fig, "fig3_k_perdet.png")

# F4 calibration: residuals vs colour and vs mag (faint units)
fig, axes = plt.subplots(1, 2, figsize=(6.4, 3.6))
calu = M[(M["mag_unit"] >= 19.0) & (M["mag_unit"] <= 20.0)]
axes[0].scatter(M["dr4_bp_rp"], M["logR"] * -2.5, s=2, alpha=0.25)
axes[0].axhline(0, color="gray", lw=0.8)
axes[0].set_xlabel("Gaia BP-RP"); axes[0].set_ylabel("mag residual (Roman - pred)")
axes[0].set_title(f"vs colour (A5 transform, MAD {cal['resid_mad_mag']:.3f} mag)")
axes[1].scatter(M["mag_pred"], M["logR"] * -2.5, s=2, alpha=0.25)
axes[1].axhline(0, color="gray", lw=0.8)
axes[1].set_xlabel("Predicted F146 mag"); axes[1].set_ylabel("mag residual")
axes[1].set_title("vs predicted mag (meas units)")
axes[1].set_xlim(15, 21)
for a in axes:
    a.set_xlim(a.get_xlim())
save(fig, "fig4_calibration.png")

# F5 epoch split + colour split slopes
octb = pd.read_csv(f"{W}/bins_epoch_oct.csv"); novb = pd.read_csv(f"{W}/bins_epoch_nov.csv")
fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.errorbar(octb["bin_lo"] + 0.5, octb["dlogR"], yerr=octb["se_median"], marker="o", capsize=3, label="Oct epoch")
ax.errorbar(novb["bin_lo"] + 0.5, novb["dlogR"], yerr=novb["se_median"], marker="s", capsize=3, label="Nov epoch")
ax.axhline(0, color="gray", lw=0.8)
ax.set_xlabel("Predicted F146 mag bin centre"); ax.set_ylabel("dlogR (differential)")
if octb["n"].fillna(0).sum() == 0 and novb["n"].fillna(0).sum() == 0:
    ax.text(0.5, 0.5, "C4 not measurable:\n0 units with >=2 detections in both epochs", ha="center", va="center", fontsize=10, transform=ax.transAxes)
    ax.set_title("Epoch split (control C4): not measurable in this tile")
else:
    ax.set_title("Epoch split (control C4): same curvature on both dates?")
ax.legend()
save(fig, "fig5_epoch_split.png")

# F6 pixel subset
try:
    P = pd.read_csv(f"{W}/pixel_subset.csv")
    fig, ax = plt.subplots(figsize=(6.2, 4.0))
    okp = P[P["pixel_pass"] == True]
    bad = P[P["pixel_pass"] != True]
    if len(okp):
        ax.scatter(okp["mag_unit"], okp["peak_njy_pix"] / 1e6, label=f"pixel PASS ({len(okp)})")
    if len(bad):
        ax.scatter(bad["mag_unit"], bad["peak_njy_pix"] / 1e6, marker="x", label=f"pixel FAIL ({len(bad)})")
    ax.set_xlabel("Catalogue unit mag (median)"); ax.set_ylabel("L2 peak pixel (M nJy/pix)")
    ax.set_title("Pixel second way: peak signal vs brightness (1087 bright subset)")
    ax.legend(fontsize=8)
    save(fig, "fig6_pixel_peak.png")
except Exception as e:
    print("F6 skipped:", e, flush=True)
print("DONE 07_figs")
