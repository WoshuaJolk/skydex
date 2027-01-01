import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Figures (frozen RULES.md): bracket figure and pixel stamps at predecessor
pixels for the strongest clean Sample-A paired-difference targets.
Stamp images are read from the public L2 bucket by gated range reads."""
import sys, time, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"; SK = ROOT + "/skydex/muse_1043persistence/"
AFIG = SK + "assets/"; os.makedirs(AFIG, exist_ok=True)
S = json.load(open(W + "summary.json"))

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

def gate():
    while True:
        L = load1()
        if L >= 48.0: print("ABORT load>=48", flush=True); sys.exit(3)
        if L < 40.0: return
        print("GATE WAIT", L, flush=True); time.sleep(15)

bins = ["<15", "15-16", "16-17", "17-18", "18-19"]
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
ax = axes[0, 0]
for sat, lab, mk in [(True, "A saturated", "o"), (False, "A unsaturated", "s")]:
    xs, dom, se, pdm = [], [], [], []
    for i, b in enumerate(bins):
        br = S["bracket"].get(f"A|{sat}|{b}")
        if br and br["n"] >= 10:
            xs.append(i); dom.append(br["diff_of_medians"]); se.append(br["se_dom"]); pdm.append(br["paired_diff_med"])
    ax.errorbar(xs, dom, yerr=se, fmt=mk + "-", ms=4, capsize=3, label=lab + " DOM")
    if xs: ax.plot(xs, pdm, mk + "--", ms=3, alpha=0.7, label=lab + " paired-diff med")
ax.axhline(0, color="k", lw=0.8); ax.set_xticks(range(len(bins))); ax.set_xticklabels([f"AB {b}" for b in bins])
ax.set_ylabel("lag-1 latent flux02 (nJy)"); ax.set_title("Sample A (tile steps, ~35 min): saturated/unsaturated brackets by predecessor AB", fontsize=10); ax.legend(fontsize=8); ax.grid(alpha=0.3)
ax = axes[0, 1]
for sat, lab in [(True, "saturated"), (False, "unsaturated")]:
    xs, y1, y2 = [], [], []
    for i, b in enumerate(bins):
        d = S["decay_A"].get(f"A|{sat}|{b}")
        if d:
            xs.append(i); y1.append(d["centre_med_lag1"]); y2.append(d["centre_med_lag2"])
    if xs:
        ax.plot(xs, y1, "o-", label=f"{lab} lag1 centre med"); ax.plot(xs, y2, "s--", label=f"{lab} lag2 centre med")
ax.set_xticks(range(len(bins))); ax.set_xticklabels([f"AB {b}" for b in bins]); ax.set_ylabel("centre flux02 median (nJy)")
ax.set_title("Sample A centre medians by lag (raw; see bracket tables)", fontsize=10); ax.legend(fontsize=8); ax.grid(alpha=0.3)
ax = axes[1, 0]
labels, dom, se, col = [], [], [], []
for pid in ("A1", "A2", "A3"):
    br = S["per_pair_A"].get(pid)
    if br: labels.append(pid); dom.append(br["diff_of_medians"]); se.append(br["se_dom"]); col.append("tab:blue")
for f in ("f062", "f158"):
    br = S["per_filter_B"].get(f)
    if br: labels.append("B " + f); dom.append(br["diff_of_medians"]); se.append(br["se_dom"]); col.append("tab:orange")
x = np.arange(len(labels))
for i in range(len(labels)):
    ax.errorbar(x[i], dom[i], yerr=se[i], fmt="o", color=col[i], capsize=3)
ax.set_xticks(x); ax.set_xticklabels(labels); ax.axhline(0, color="k", lw=0.8)
ax.set_ylabel("DOM sat AB<18 (nJy)"); ax.set_title("Per-pair Sample A (blue) and Sample B per-filter (orange), saturated AB<18", fontsize=10); ax.grid(alpha=0.3)
ax = axes[1, 1]
dets = [f"wfi{i:02d}" for i in range(1, 19)]
dom = [S["per_detector_A"][d]["diff_of_medians"] if d in S["per_detector_A"] else np.nan for d in dets]
se = [S["per_detector_A"][d]["se_dom"] if d in S["per_detector_A"] else np.nan for d in dets]
ax.errorbar(range(18), dom, yerr=se, fmt="o-", ms=4, capsize=2)
ax.set_xticks(range(18)); ax.set_xticklabels(dets, rotation=60, fontsize=8); ax.axhline(0, color="k", lw=0.8)
ax.set_ylabel("DOM (nJy)"); ax.set_title("Sample A saturated AB<18 DOM per detector", fontsize=10); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(AFIG + "persistence_1043.png", dpi=90); plt.close(fig)
print("wrote persistence_1043.png", flush=True)

# stamps: strongest clean Sample-A targets (one per pair-detector, max 6)
L = pd.read_csv(W + "lag1_paired.csv", dtype={"pair_id": str})
cand = L[(L.samp == "A") & (L.clean1 if "clean1" in L else True)].copy()
cand["sig"] = cand.pdflux02 / cand.pderr02
cand = cand.sort_values("sig", ascending=False)
picked = []
seen = set()
for r in cand.itertuples():
    key = (r.pair_id, int(r.det))
    if key in seen: continue
    seen.add(key); picked.append(r)
    if len(picked) >= 6: break
PAIRS = pd.read_csv(W + "pairs.csv", dtype={"pair_id": str}).set_index("pair_id")
fig, axes = plt.subplots(len(picked), 4, figsize=(11, 2.4 * len(picked)))
if len(picked) == 1: axes = np.array([axes])
def stamp(exp, filt, det, x, y):
    gate()
    arr, meta = read_cal(f"roman/public/1043/L2/{exp}_wfi{int(det):02d}_{filt}_cal.asdf", names=("data",), nchunk=3)
    d = arr["data"].astype(float) * float(meta["njy_per_pix"]); del arr
    ix, iy = int(round(x)), int(round(y))
    return d[iy - 10:iy + 11, ix - 10:ix + 11], (x - ix, y - iy)
for i, r in enumerate(picked):
    q = PAIRS.loc[r.pair_id]
    panels = []
    st, off = stamp(str(q.pred_exp), str(q.pred_filt), r.det, r.x, r.y)
    panels.append((st, off, f"pred {q.pred_filt}"))
    st, off = stamp(str(q.succ1_exp), str(q.succ1_filt), r.det, r.x, r.y)
    panels.append((st, off, f"lag1 centre PD={r.pdflux02:.0f}+/-{r.pderr02:.0f} nJy"))
    st2, off2 = stamp(str(q.succ1_exp), str(q.succ1_filt), r.det, r.x + 37, r.y - 29)
    panels.append((st2, off2, "lag1 shiftA"))
    if isinstance(q.succ2_exp, str) and q.succ2_exp:
        st3, off3 = stamp(str(q.succ2_exp), str(q.succ2_filt), r.det, r.x, r.y)
        panels.append((st3, off3, "lag2 centre"))
    else:
        panels.append((np.full((21, 21), np.nan), (0, 0), ""))
    for j, (st, off, ttl) in enumerate(panels):
        ax = axes[i, j]
        fin = np.isfinite(st)
        if fin.any():
            sd = np.where(fin, st, np.nanmedian(st[fin]))
            v = np.percentile(sd[fin], [1, 99.5])
            lo, hi = min(v[0], np.median(sd[fin]) - 5 * np.std(sd[fin])), max(v[1], np.median(sd[fin]) + 5 * np.std(sd[fin]))
            ax.imshow(sd, cmap="inferno", origin="lower", vmin=lo, vmax=hi, interpolation="nearest")
        ax.plot([10 + off[0]], [10 + off[1]], "c+", ms=8)
        ax.set_title(f"{r.pair_id} wfi{int(r.det):02d} AB{float(r.ab):.1f} sat={bool(r.sat)}\n{ttl}", fontsize=8)
        ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig(AFIG + "latent_stamps.png", dpi=90); plt.close(fig)
print("wrote latent_stamps.png picked", [(r.pair_id, int(r.det)) for r in picked], flush=True)
print("DONE fig", flush=True)
