import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Frozen figure list (see RULES). All PNGs viewed after generation."""
import json, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_kepbrightflux"
summ = json.load(open(f"{W}/analysis_summary.json"))
m = pd.read_csv(f"{W}/measurements_with_ratios.csv")
thr = float(summ["gate_thr_dex"]); med_c = float(summ["control_median_logR"])
bright = m[m["kind"] == "bright"]; ctrl = m[m["kind"] == "control"]

def save(fig, name, dpi=110):
    fig.tight_layout(); fig.savefig(f"{W}/{name}", dpi=dpi); plt.close(fig)
    print("fig", name, flush=True)

# ratio vs G
fig, ax = plt.subplots(figsize=(7, 5))
ax.axhspan(med_c - thr, med_c + thr, color="0.85", label=f"gate ±{thr:.2f} dex")
ax.axhline(med_c, color="k", lw=0.8)
ax.scatter(ctrl["phot_g_mean_mag"], ctrl["logR"], s=28, label="unsaturated controls", edgecolor="k", linewidth=0.4)
out_mask = np.abs(bright["logR"] - med_c) > thr
ax.scatter(bright.loc[~out_mask, "phot_g_mean_mag"], bright.loc[~out_mask, "logR"], s=28, label="bright G<13", edgecolor="k", linewidth=0.4)
if out_mask.any():
    ax.scatter(bright.loc[out_mask, "phot_g_mean_mag"], bright.loc[out_mask, "logR"], s=90, marker="x", color="red", label="gate outliers")
ax.set_xlabel("Gaia DR4 G (mag)"); ax.set_ylabel("log10(F_L2_recovered / F_Gaia-predicted)")
ax.set_title("Kepler tile 1087: saturated flux recovery vs Gaia prediction (F146)")
ax.legend(fontsize=8); save(fig, "fig_ratio_vs_G.png")

# growth
fig, ax = plt.subplots(figsize=(7, 5))
for kind, lab in [("bright", "bright G<13"), ("control", "controls")]:
    g = m[(m["kind"] == kind) & np.isfinite(m.get("logR", np.nan))]
    xs, ys = [], []
    for R in [3, 5, 8, 12, 20, 35, 60, 100]:
        c = f"disk{R}"
        if c in g and len(g):
            xs.append(R); ys.append(float(np.median(g[c] / g["F_rec"])))
    if xs:
        ax.plot(xs, ys, "o-", label=lab)
ax.set_xscale("log"); ax.set_xlabel("disk radius (pix)"); ax.set_ylabel("median F_disk(R) / F_rec")
ax.set_title("Aperture growth (F_rec includes bleed corridor beyond R=100)")
ax.legend(fontsize=8); save(fig, "fig_growth.png")

# per-detector (numeric positions 1..18; regenerated after first version rendered clipped)
fig, ax = plt.subplots(figsize=(8, 4.5))
try:
    t = pd.read_csv(f"{W}/split_by_detector_bright.csv")
    t = t.assign(detnum=t["split"].astype(int)).sort_values("detnum")
    ax.axhspan(med_c - thr, med_c + thr, color="0.88", label="control gate band")
    ax.axhline(med_c, color="k", lw=0.8)
    ax.bar(t["detnum"], t["median_logR"], width=0.7, color="#4a7fb5")
    ax.set_xticks(range(1, 19)); ax.set_xticklabels([f"{i:02d}" for i in range(1, 19)], fontsize=8)
    ax.set_ylim(-0.95, 0.45)
    for _, r in t.iterrows():
        ax.text(int(r["detnum"]), float(r["median_logR"]) + 0.04, f"{int(r['n'])}", fontsize=7, ha="center", va="bottom", color="w")
    ax.legend(fontsize=8)
except Exception as e:
    ax.text(0.1, 0.5, f"no data: {e}")
ax.set_xlabel("detector WFI## (F146, single filter); numbers in bars = n"); ax.set_ylabel("median logR (bright)")
ax.set_title("Per-detector median flux ratio, Kepler tile 1087")
save(fig, "fig_ratio_detector.png")

# colour transform
fig, axes = plt.subplots(1, 2, figsize=(9, 4.5))
cal = pd.read_csv(f"{W}/calib_catalogue.csv")
fit = summ["fit"]
u = cal["phot_g_mean_mag"] - 16.0; c = cal["bp_rp"] - 1.0
pred = fit["a"] + fit["b"] * u + fit["c"] * c + fit["d"] * c * c
sc = axes[0].scatter(cal["phot_g_mean_mag"], cal["mag_f146"], c=cal["bp_rp"], s=6, cmap="viridis")
axes[0].set_xlabel("Gaia G"); axes[0].set_ylabel("Roman F146 psf mag"); axes[0].set_title("Catalogue calibration (unsaturated)")
fig.colorbar(sc, ax=axes[0], label="BP-RP")
axes[1].scatter(cal["bp_rp"], cal["mag_f146"] - pred, s=6, c=np.where(cal["cal_inlier"], "#4a7fb5", "red"))
axes[1].axhline(0, color="k", lw=0.8); axes[1].set_xlabel("BP-RP"); axes[1].set_ylabel("residual (mag)")
axes[1].set_title("Transform residuals (red = clipped)")
save(fig, "fig_colour_transform.png", dpi=85)

# corridor
fig, ax = plt.subplots(figsize=(7, 5))
for kind, lab in [("bright", "bright"), ("control", "control")]:
    g = m[m["kind"] == kind]
    if len(g):
        ax.scatter(g["disk60"], g["corr_plus"], s=24, label=f"{lab} corr +y", edgecolor="k", linewidth=0.3)
        ax.scatter(g["disk60"], g["corr_minus"], s=24, marker="s", label=f"{lab} corr -y", edgecolor="k", linewidth=0.3)
        ax.scatter(g["disk60"], g["rowcorr"], s=24, marker="^", label=f"{lab} row corr (control)")
lim = [1e5, 1e8]
ax.plot(lim, lim, "k--", lw=0.8); ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("F_disk(60) (nJy)"); ax.set_ylabel("corridor sum beyond R=100 (nJy)"); ax.set_xlim(8e4, 2e8); ax.set_ylim(5e2, 2e6)
ax.set_title("Bleed corridor (+/-y) vs rotated row control"); ax.legend(fontsize=7)
save(fig, "fig_corridor.png")

# stamps of outliers (or brightest 6 bright exemplars if none)
fig, axes = plt.subplots(2, 3, figsize=(8, 5.2))
targets = bright.copy()
if out_mask.any():
    targets = targets[out_mask]
targets = targets.sort_values("phot_g_mean_mag").head(6)
shown = 0
for ax in axes.flat:
    ax.axis("off")
    if shown < len(targets):
        r = targets.iloc[shown]
        try:
            import measlib
            import calio
            a, meta = calio.read_cal(measlib.l2_key(str(r["exp"]), int(r["det"])), names=("data",))
            img = a["data"].astype(float) * float(meta["njy_per_pix"])
            cx, cy = int(round(float(r["x"]))), int(round(float(r["y"])))
            stamp = img[max(0, cy - 60):cy + 190, max(0, cx - 60):cx + 61]
            ax.imshow(np.log10(np.clip(stamp, 1, None)), origin="lower", cmap="magma")
            ax.plot(60, 60, "c+", ms=12)
            ax.set_title(f"sid {int(r['source_id'])} G={r['phot_g_mean_mag']:.2f}\nlogR={r['logR']:.2f} {r['exp'][-4:]} wfi{int(r['det']):02d}", fontsize=8)
        except Exception as e:
            ax.text(0.1, 0.5, f"stamp failed: {e}", fontsize=8)
        shown += 1
fig.suptitle("L2 F146 stamps (log nJy/pix; cyan cross = catalogue centre; y-extent = bleed corridor)")
save(fig, "fig_stamps_outliers.png", dpi=75)
print("shown stamps:", shown, flush=True)
