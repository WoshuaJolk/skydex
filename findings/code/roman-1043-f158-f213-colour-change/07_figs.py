import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Figures: (1) funnel original+amended, (2) D vs amended sigma scatter,
(3) colour vs date for capped finalists, (4) pixel contact sheet.
All PNG, sizes printed (target <=150KB each after WEBP conversion in 09)."""
import sys, json, warnings, glob
sys.path.insert(0, "code")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_1043colvar213"; FIG = f"{W}/figs"; os.makedirs(FIG, exist_ok=True)
cg = json.load(open(f"{W}/counts_gates.json"))
try: ca = json.load(open(f"{W}/counts_amended.json"))
except Exception: ca = {}

# 1 funnel
stages = [("parent", cg["funnel"]["parent"]), ("A1 range>=0.20", cg["funnel"]["A1"]),
          ("A1-A2", cg["funnel"]["A1A2"]), ("A1-A5", cg["funnel"]["A1A5all"]),
          ("A1-A6 (+aper)", cg["funnel"]["A1A6"]), ("A1-A7 (+split)", cg["funnel"]["A1A7"])]
if ca.get("funnel_amended"):
    fa = ca["funnel_amended"]
    stages += [("amended A1-A5+A9 (A10 sigmas)", fa.get("A1A5_A9", 0)),
               ("amended full A1-A7+A9", fa.get("full_A1A7A9", 0)),
               ("pixel cap", min(12, fa.get("full_A1A7A9", 0)))]
fig, ax = plt.subplots(figsize=(9, 4.4))
vals = [s[1] for s in stages]
ax.barh(range(len(vals))[::-1], np.log10(np.maximum(vals, 1)))
for i, (lab, v) in enumerate(stages):
    ax.text(np.log10(max(v, 1)) + 0.05, len(vals) - 1 - i, f"{v:,}", va="center", fontsize=8)
ax.set_yticks(range(len(vals))[::-1]); ax.set_yticklabels([s[0] for s in stages], fontsize=7.5)
ax.set_xlabel("log10 count"); ax.set_title("Program 1043 F158-F213 colour change: funnel (original gates, then Amendment 1)")
fig.tight_layout(); fig.savefig(f"{FIG}/fig1_funnel.png", dpi=130); plt.close(fig)

# 2 D vs amended sigD scatter
am = pd.read_csv(f"{W}/amended_stats.csv")
fin = pd.read_csv(f"{W}/finalists_amended.csv") if os.path.exists(f"{W}/finalists_amended.csv") else pd.DataFrame()
fig, ax = plt.subplots(figsize=(8.5, 5))
m = np.isfinite(am.D) & np.isfinite(am.sigD) & (am.sigD > 0)
ax.scatter(am.sigD[m], am.D[m], s=2, alpha=0.35, label=f"parent ({int(m.sum()):,})")
if len(fin):
    ax.scatter(fin.sigD, fin.D, s=28, color="red", edgecolors="k", linewidths=0.4, label=f"amended finalists ({len(fin)})")
    capf = fin[fin.pixel_cap] if "pixel_cap" in fin else fin.head(0)
    if len(capf): ax.scatter(capf.sigD, capf.D, s=60, facecolors="none", edgecolors="darkred", linewidths=1.2, label="pixel cap")
ax.axhline(0.20, color="r", ls="--", lw=1, label="A1: D=0.20 mag")
xx = np.logspace(np.log10(max(am.sigD[m].min(), 1e-3)), np.log10(am.sigD[m].max()), 50)
ax.plot(xx, 6 * xx, color="r", lw=1, label="A2: D=6 sigma (amended)")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("amended sigma_D (mag)"); ax.set_ylabel("colour range D (mag)")
ax.set_title("F158-F213 colour range vs amended error (A10 epoch-systematic floor included)")
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f"{FIG}/fig2_D_vs_sigma.png", dpi=130); plt.close(fig)

# 3 colour vs date for capped finalists
ec = pd.read_parquet(f"{W}/epoch_colours.parquet")
cap = fin[fin.pixel_cap].copy() if len(fin) and "pixel_cap" in fin else pd.DataFrame()
if len(cap):
    n = len(cap); ncol = 3; nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(11, 3.0 * nrow), squeeze=False)
    for ax, r in zip(axes.flat, cap.itertuples()):
        s = ec[ec.sid == int(r.sid)].sort_values("date")
        x = pd.to_datetime(s.date.values)
        ax.errorbar(x, s.C.values, yerr=s.sigma_C.values, fmt="o-", ms=3, lw=0.8, capsize=0)
        smin = s.loc[s.C.idxmin()]; smax = s.loc[s.C.idxmax()]
        ax.plot(pd.to_datetime([smin.date]), [smin.C], "v", color="blue", ms=7)
        ax.plot(pd.to_datetime([smax.date]), [smax.C], "^", color="red", ms=7)
        ax.set_title(f"sid {int(r.sid)} D={float(r.D):.2f} rank{int(r.rank)}", fontsize=8)
        ax.tick_params(labelsize=6); plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    for ax in axes.flat[n:]: ax.axis("off")
    fig.suptitle("Epoch F158-F213 colour (points, catalogue/repeat errors) for pixel-capped finalists; v=min epoch, ^=max epoch", fontsize=10)
    fig.tight_layout(); fig.savefig(f"{FIG}/fig3_colour_time.png", dpi=120); plt.close(fig)
else:
    fig, ax = plt.subplots(figsize=(8, 3)); ax.text(0.5, 0.5, "no capped finalists", ha="center"); ax.axis("off")
    fig.savefig(f"{FIG}/fig3_colour_time.png", dpi=120); plt.close(fig)

# 4 pixel contact sheet
sm = pd.read_csv(f"{W}/stamp_meta.csv") if os.path.exists(f"{W}/stamp_meta.csv") else pd.DataFrame()
if len(sm):
    n = len(sm); ncol = 4; nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(12, 2.7 * nrow), squeeze=False)
    for ax, r in zip(axes.flat, sm.itertuples()):
        z = np.load(r.stamp); img = z["img"]
        med = np.nanmedian(img); sd = 1.4826 * np.nanmedian(np.abs(img - med))
        ax.imshow(np.clip((img - med) / max(sd, 1e-9), -2, 12), cmap="inferno", origin="lower")
        ax.plot(30, 30, "+", color="cyan", ms=8)
        ax.set_title(f"sid {int(r.sid)} {r.tag} {str(r.filt)} {r.epoch_date}", fontsize=7); ax.set_xticks([]); ax.set_yticks([])
    for ax in axes.flat[len(sm):]: ax.axis("off")
    fig.suptitle("Pixel stamps 61x61 px (0.11 arcsec/px; + = catalogue centre) — min/max colour epochs x F158/F213", fontsize=10)
    fig.tight_layout(); fig.savefig(f"{FIG}/fig4_pixels.png", dpi=120); plt.close(fig)
else:
    fig, ax = plt.subplots(figsize=(8, 3)); ax.text(0.5, 0.5, "no stamps fetched", ha="center"); ax.axis("off")
    fig.savefig(f"{FIG}/fig4_pixels.png", dpi=120); plt.close(fig)
for f in sorted(glob.glob(f"{FIG}/*.png")):
    print(f, os.path.getsize(f) // 1024, "KB")
print("counts_gates", cg["funnel"], "amended", ca.get("funnel_amended"), "C2b", ca.get("C2b_displaced_A1A5A9"))
