import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from calio import read_cal
from loadgate import gate
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
AFIG = os.path.join(ROOT, "skydex", "muse_eclipticpersistence", "assets") + "/"
os.makedirs(AFIG, exist_ok=True)
S = json.load(open(W+"summary.json"))
fig, axes = plt.subplots(2, 2, figsize=(10, 7.5))
bins = ["<15", "15-16", "16-17", "17-18"]; xc = np.array([14.5, 15.5, 16.5, 17.5])
colors = {"S120": "#2471a3", "S294": "#c0392b", "S307": "#1e8449", "S307Q": "#7d3c98"}
# (a) saturated DOM by brightness, per sample
ax = axes[0, 0]
for samp in ("S120", "S294", "S307", "S307Q"):
    dom = []; se = []; paired = []
    for b in bins:
        r = S["bracket"].get(f"{samp}|True|{b}", {})
        dom.append(r.get("diff_of_medians", np.nan)); se.append(r.get("se_dom", np.nan) or np.nan); paired.append(r.get("paired_diff_med", np.nan))
    ax.errorbar(xc, dom, yerr=se, fmt="o", color=colors[samp], capsize=3, label=f"{samp} diff-of-medians +/- SE")
    ax.plot(xc, paired, "^", color=colors[samp], ms=7, label=f"{samp} paired median")
ax.axhline(0, color="k", lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(a) Saturated lag-1 brackets by brightness", fontsize=10)
ax.legend(fontsize=6.5); ax.grid(alpha=.3)
# (b) raw centre medians by lag, saturated AB<19, per sample
ax = axes[0, 1]
for samp in ("S120", "S294", "S307", "S307Q"):
    meds = []; lags = []
    for lag in (1, 2, 3):
        r = S.get("raw_centre_by_lag_sat19", {}).get(samp, {}).get(f"lag{lag}", {})
        if r.get("n", 0):
            lags.append(lag); meds.append(r.get("med", np.nan))
    ax.plot(lags, meds, "o-", color=colors[samp], lw=1.5, ms=6, label=samp)
ax.axhline(0, color="k", lw=0.8)
ax.set_xlabel("lag (exposures)"); ax.set_ylabel("raw centre median flux (nJy), sat AB<19")
ax.set_title("(b) Saturated AB<19 centre medians by lag", fontsize=10)
ax.legend(fontsize=8); ax.grid(alpha=.3); ax.set_xticks([1, 2, 3])
# (c) per-filter DOM saturated AB<19 (S120 and S294, common filter axis, offset)
ax = axes[1, 0]
allfilts = sorted(set().union(*[set(S.get(f"per_filter_{s}_sat19", {}).keys()) for s in ("S120", "S294")]))
for samp, yoff in (("S120", 0.25), ("S294", -0.25)):
    rows = S.get(f"per_filter_{samp}_sat19", {})
    filts = [f for f in allfilts if f in rows]
    x = np.array([allfilts.index(f) for f in filts], dtype=float) + yoff
    vals = [rows[f].get("diff_of_medians", np.nan) for f in filts]
    errs = [(rows[f].get("se_dom") or np.nan) for f in filts]
    ax.errorbar(x, vals, yerr=errs, fmt="o", color=colors[samp], capsize=3, ms=5, label=samp)
ax.axhline(0, color="k", lw=0.8)
ax.set_ylabel("diff-of-medians (nJy)")
ax.set_xticks(np.arange(len(allfilts))); ax.set_xticklabels(allfilts, fontsize=7)
ax.set_title("(c) Per-filter DOM, saturated AB<19", fontsize=10)
ax.legend(fontsize=8); ax.grid(alpha=.3, axis="y")
# (d) shifted controls raw medians by sample (lag1)
ax = axes[1, 1]
for i, samp in enumerate(("S120", "S294", "S307", "S307Q")):
    for j, shn in enumerate(("shiftA", "shiftB")):
        r = S.get("shifted", {}).get(f"{samp}|{shn}", {})
        ax.plot(i + (j-0.5)*0.3, r.get("med", np.nan), "o" if j == 0 else "s", color=colors[samp], ms=7)
        ax.errorbar(i + (j-0.5)*0.3, r.get("med", np.nan),
                    yerr=[[max(0, (r.get("med", 0)-r.get("p16", 0)))], [max(0, (r.get("p84", 0)-r.get("med", 0)))]],
                    color=colors[samp], capsize=3)
ax.axhline(0, color="k", lw=0.8)
ax.set_xticks([0, 1, 2, 3]); ax.set_xticklabels(["S120\n120s", "S294\n294s", "S307\n307s", "S307Q\n307s"])
ax.set_ylabel("lag-1 shifted-control raw median (nJy)")
ax.set_title("(d) Shifted controls (circles A, squares B)", fontsize=10)
ax.grid(alpha=.3, axis="y")
fig.tight_layout()
fig.savefig(AFIG+"persistence_ecliptic.png", dpi=110)
print("fig1 bytes", os.path.getsize(AFIG+"persistence_ecliptic.png"))

# ---- stamps: strongest paired-difference saturated targets, up to 2 per sample ----
gate()
J = pd.read_csv(W+"lag1_paired.csv", dtype={"prog": str})
Q = pd.read_csv(W+"quads.csv", dtype={"prog": str}).set_index("item_id")
chosen = []
for samp in ("S120", "S294", "S307", "S307Q"):
    g = J[(J["sample"] == samp) & (J.sat == True) & (J.ndq == 0) & (~J.contam1.astype(bool)) & (J.dc > 10) & (J.da > 10) & (J.db > 10) & (J.centre < 600) & (J.centre > 0)].copy()
    g = g.sort_values("diff", ascending=False)
    top = g.drop_duplicates("item_id").head(2)
    chosen.append(top)
chosen = pd.concat(chosen) if chosen else pd.DataFrame()
print("stamp targets", chosen.index.tolist() if len(chosen) else [], flush=True)
def stamp(prog, exp, filt, det, x, y):
    arr, meta = read_cal(f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf", names=("data",), nchunk=3)
    data = arr["data"].astype(float)*float(meta["njy_per_pix"]); del arr
    ix, iy = int(round(x)), int(round(y))
    return data[iy-12:iy+13, ix-12:ix+13]
if len(chosen):
    fig, axes = plt.subplots(len(chosen), 4, figsize=(10, 2.2*len(chosen)))
    if len(chosen) == 1: axes = [axes]
    for i, (tid, r) in enumerate(chosen.iterrows()):
        q = Q.loc[r.item_id]
        items = [(f"pred {str(q.pred_exp)[-9:]}", str(q.pred_exp), str(q.pred_filt)),
                 ("lag1 centre", str(q.succ1_exp), str(q.succ1_filt)),
                 ("lag1 shifted+37,-29", str(q.succ1_exp), str(q.succ1_filt)),
                 ("lag2 centre", str(q.succ2_exp), str(q.succ2_filt))]
        coords = [(r.cx, r.cy), (r.cx, r.cy), (r.cx+37, r.cy-29), (r.cx, r.cy)]
        for j, ((lab, exp, filt), (cx, cy)) in enumerate(zip(items, coords)):
            gate()
            st = stamp(str(r.prog), exp, filt, int(r.det), cx, cy)
            ax = axes[i, j]
            ax.imshow(st, cmap="inferno", vmin=np.nanpercentile(st, 5), vmax=np.nanpercentile(st, 99.5), origin="lower")
            ax.plot([12], [12], marker="+", color="cyan", ms=9, mew=1.5)
            ax.set_title(lab, fontsize=7); ax.set_xticks([]); ax.set_yticks([])
            if j == 0: ax.set_ylabel(f"{r.item_id} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat", fontsize=7)
        axes[i, 1].set_xlabel(f"paired diff={r['diff']:.0f} nJy (centre {r.centre:.0f})", fontsize=7)
    fig.tight_layout()
    fig.savefig(AFIG+"latent_stamps.png", dpi=72)
    print("fig2 bytes", os.path.getsize(AFIG+"latent_stamps.png"))
