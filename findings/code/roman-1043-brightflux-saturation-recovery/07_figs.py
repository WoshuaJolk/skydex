import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Figures (viewed by agent afterwards) + tables bundle.
Fig1 onset: resid vs Gaia G per filter (controls grey, bright coloured, bin medians).
Fig2 bright-only resid vs G with 0.10/0.20 gates per filter.
Fig3 per-epoch residuals for capped loss outliers (from epoch_table.csv).
Fig4 pixel stamp sheet from stamps.npz (value asinh + SAT dq overlay).
Outputs PNGs in work/muse_1043brightflux/figs/ and tables.txt bundle."""
import warnings, json
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1043brightflux"; FIG = f"{W}/figs"; os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#333333"})
S = pd.read_csv(f"{W}/star_filter.csv")
coef = json.load(open(f"{W}/fit_coefficients.json"))
FILTS = [f for f in ["f062", "f158", "f213"] if f in coef]
cols = {"f062": "#2166ac", "f158": "#d95f02", "f213": "#1b9e77"}

# Fig1
fig, axes = plt.subplots(1, len(FILTS), figsize=(4.2 * len(FILTS), 4.0), sharey=True)
if len(FILTS) == 1: axes = [axes]
for ax, filt in zip(axes, FILTS):
    a = S[(S.filt == filt) & np.isfinite(S.resid_psf)]
    ctrl = a[(a.gaia_g >= 15) & (a.gaia_g < 18)]
    ax.scatter(ctrl.gaia_g, ctrl.resid_psf, s=3, color="#bbbbbb", alpha=0.6, rasterized=True, label="controls 15-18")
    near = a[(a.gaia_g >= 13) & (a.gaia_g < 15)]
    ax.scatter(near.gaia_g, near.resid_psf, s=8, color="#666666", label="near-bright 13-15")
    br = a[a.gaia_g < 13]
    ax.scatter(br.gaia_g, br.resid_psf, s=36, color="#e7298a", edgecolor="k", lw=0.4, label="bright G<13", zorder=5)
    for lo in range(13, 18):
        b = a[(a.gaia_g >= lo) & (a.gaia_g < lo + 1)]
        if len(b) >= 5: ax.plot([lo + 0.5], [b.resid_psf.median()], "ko", ms=4)
    ax.axhline(0, color="k", lw=0.8); ax.axhline(0.10, color="r", ls="--", lw=0.9)
    ax.axhline(max(0.20, 5 * coef[filt]["sigma"]), color="darkred", ls=":", lw=1.1)
    ax.set_xlim(12.7, 18.2); ax.set_ylim(-0.6, 2.2)
    ax.set_xlabel("Gaia DR4 G (mag)"); ax.set_title(f"{filt.upper()}  sigma={coef[filt]['sigma']:.3f}", loc="left")
    ax.grid(alpha=0.25); ax.legend(fontsize=7, loc="upper left")
axes[0].set_ylabel("Roman psf mag - predicted from Gaia (mag)\npositive = flux missing")
fig.suptitle("Program 1043: catalogue flux loss vs Gaia brightness, per filter", x=0.02, ha="left", fontsize=11)
fig.tight_layout(rect=[0, 0, 1, 0.93]); fig.savefig(f"{FIG}/fig1_onset.png", dpi=130); plt.close(fig)

# Fig2 bright only
fig, axes = plt.subplots(1, len(FILTS), figsize=(4.2 * len(FILTS), 4.0), sharey=True)
if len(FILTS) == 1: axes = [axes]
for ax, filt in zip(axes, FILTS):
    br = S[(S.filt == filt) & (S.gaia_g < 13) & np.isfinite(S.resid_psf)]
    for cat, lab, col in [("RECOVERED", "recovered", "#1a9850"), ("FLUX-LOSS-OUTLIER", "flux-loss outlier", "#d73027"),
                          ("FLUX-EXCESS-OUTLIER", "flux-excess outlier", "#4575b4"), ("INTERMEDIATE", "intermediate", "#999999")]:
        b = br[br.category == cat]
        if len(b): ax.scatter(b.gaia_g, b.resid_psf, s=55, color=col, label=f"{lab} ({len(b)})", edgecolor="k", lw=0.4)
    # sat-flagged outline
    sf = br[br.sat_flagged == True]
    if len(sf): ax.scatter(sf.gaia_g, sf.resid_psf, s=110, facecolor="none", edgecolor="k", lw=1.2, label="image_flags bit1 >=50%")
    ax.axhline(0.10, color="r", ls="--", lw=0.9); ax.axhline(max(0.20, 5 * coef[filt]["sigma"]), color="darkred", ls=":", lw=1.1)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xlabel("Gaia DR4 G (mag)"); ax.set_title(f"{filt.upper()} bright stars", loc="left")
    ax.grid(alpha=0.25); ax.legend(fontsize=7, loc="upper left")
axes[0].set_ylabel("residual (mag), positive = flux missing")
fig.tight_layout(); fig.savefig(f"{FIG}/fig2_bright_gates.png", dpi=130); plt.close(fig)

# Fig3 epoch residuals for loss outliers cap 6
try:
    E = pd.read_csv(f"{W}/epoch_table.csv")
    O = pd.read_csv(f"{W}/outlier_table.csv")
    loss = O[O.category == "FLUX-LOSS-OUTLIER"].sort_values("resid_psf", ascending=False).head(6)
    fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharex=False)
    axes = axes.ravel()
    for ax, r in zip(axes, loss.itertuples()):
        e = E[(E.source_id == r.source_id) & (E.filt == r.filt)].sort_values("date")
        ax.plot(pd.to_datetime(e.date), e.resid, "o-", color=cols.get(r.filt, "k"), ms=4, lw=1)
        ax.axhline(0.10, color="r", ls="--", lw=0.9); ax.axhline(0, color="k", lw=0.8)
        ax.set_title(f"{int(r.source_id)} {r.filt.upper()} G={r.gaia_g:.2f}\nmed resid {r.resid_psf:+.2f} mag", fontsize=9)
        ax.grid(alpha=0.25); ax.tick_params(labelsize=7)
        for lbl in ax.get_xticklabels(): lbl.set_rotation(35)
    for ax in axes[len(loss):]: ax.axis("off")
    fig.suptitle("Per-epoch (per-date) residuals, headline flux-loss outliers", x=0.02, ha="left")
    fig.tight_layout(rect=[0, 0, 1, 0.93]); fig.savefig(f"{FIG}/fig3_epochs.png", dpi=130); plt.close(fig)
except Exception as ex:
    print("fig3 skipped:", ex)

# Fig4 stamps
try:
    z = np.load(f"{W}/stamps.npz")
    keys = [k for k in z.files if not k.endswith("__dq")]
    if keys:
        fig, axes = plt.subplots(2, 3, figsize=(11, 6.5)); axes = axes.ravel()
        for ax, k in zip(axes, keys):
            data = z[k].astype(float); dq = z[k + "__dq"]
            med = np.nanmedian(data); mad = 1.4826 * np.nanmedian(np.abs(data - med)) or 1.0
            v = np.arcsinh((data - med) / (5 * mad))
            ax.imshow(v, origin="lower", cmap="gray", vmin=-1, vmax=np.nanpercentile(v, 99.9))
            yy, xx = np.nonzero((dq & 2) > 0)
            if len(xx): ax.plot(xx, yy, "s", color="#ff3030", ms=2.5, alpha=0.9, mew=0)
            ax.set_title(k, fontsize=9); ax.set_xticks([]); ax.set_yticks([])
        for ax in axes[len(keys):]: ax.axis("off")
        fig.suptitle("L2 cal stamps (asinh stretch), red squares = DQ SATURATED pixels", x=0.02, ha="left")
        fig.tight_layout(rect=[0, 0, 1, 0.93]); fig.savefig(f"{FIG}/fig4_stamps.png", dpi=130); plt.close(fig)
except Exception as ex:
    print("fig4 skipped:", ex)

# tables.txt bundle
parts = []
for name in ["gates_summary.json", "controls_summary.txt", "planted_summary.txt", "fit_coefficients.json"]:
    p = f"{W}/{name}"
    if os.path.exists(p): parts.append(f"### {name}\n" + open(p).read())
for name in ["outlier_table.csv", "bright_measurements.csv", "epoch_outliers.csv", "pixel_vet.csv", "skydex_checks.csv"]:
    p = f"{W}/{name}"
    if os.path.exists(p):
        df = pd.read_csv(p)
        if name == "skydex_checks.csv":
            hits = df[df.skydex.str.contains(r": [1-9]\d* match", regex=True)]
            parts.append(f"### {name} ({len(df)} rows total, {len(hits)} with >=1 match within 10 arcsec; "
                         f"non-matching rows are '0 match(es) in 0 Skydex finding(s)' and are omitted)\n" + hits.to_string(index=False))
            continue
        if name == "bright_measurements.csv":
            cols = ["source_id", "filt", "gaia_g", "bp_rp", "vari_flag", "n_det", "n_dates", "mag_psf_med",
                    "mag_aper02_med", "pred_psf", "resid_psf", "resid_aper02", "sat_frac", "sharp_med",
                    "nn_med", "sep_med", "category", "sat_flagged"]
            df = df[[c for c in cols if c in df.columns]].round(4)
        parts.append(f"### {name} ({len(df)} rows)\n" + df.to_string(index=False))
open(f"{W}/tables.txt", "w").write("\n\n".join(parts))
print("figs done; tables.txt bytes", os.path.getsize(f"{W}/tables.txt"))
