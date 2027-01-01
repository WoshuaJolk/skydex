"""muse_m13skyflat 05_figs: three PNG figures from frozen outputs.
fig_maps.png       grand/early/late arcmin maps for primary passers (or top
                   measurable groups by A8/shuffle if none pass)
fig_rms_split.png  A8 vs shuffle floor; r_xdate vs shuffle p95; r_wdate vs r_xdate
fig_core.png       core-exclusion ratios and bright ratios per group
All <=150 KB. Figures are viewed by the agent (image read) after writing.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "work/muse_m13skyflat"
R = pd.read_csv(f"{W}/maps_summary.csv")
store = np.load(f"{W}/maps_store.npz")
OUT = f"{W}"
FILTS = ["F062", "F087", "F106", "F129", "F146", "F158", "F184", "F213"]


def get(filt, det, kind):
    k = f"{filt}_{det}_{kind}"
    return store[k] if k in store else np.full((8, 8), np.nan)


# ---- fig_maps
pas = R[R["verdict_primary"] == "REPRODUCIBLE-PATTERN"].copy()
if len(pas):
    show = pas.sort_values("A8_ratio_sh", ascending=False).head(6)
    title = "Primary passers, top 6 by A8/shuffle (1055 M13 stare)"
else:
    meas = R[R["measurable_primary"] == True].copy()
    meas["ratio"] = meas["A8_1e3"] / meas["A8_sh_med_1e3"]
    show = meas.sort_values("ratio", ascending=False).head(3)
    title = "No primary passer; top measurable by A8/shuffle (1055)"
fig, axes = plt.subplots(len(show), 3, figsize=(9, 3.1 * max(1, len(show))), squeeze=False)
for i, r in enumerate(show.itertuples()):
    for j, kind in enumerate(["grand", "early", "late"]):
        ax = axes[i][j]
        m = get(r.filt, r.det, kind) * 1e3
        v = np.nanpercentile(np.abs(m), 95) if np.isfinite(m).any() else 1.0
        im = ax.imshow(m, cmap="RdBu_r", vmin=-v, vmax=v, origin="lower")
        ax.set_title(f"{r.filt} {r.det} {kind}", fontsize=9)
        ax.set_xticks([]); ax.set_yticks([])
        fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
fig.suptitle(title + " - arcmin x1e3, detector frame", fontsize=11)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_maps.png", dpi=100)
plt.close(fig)

# ---- fig_rms_split
prim = R[R["measurable_primary"] == True].copy()
fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
ax = axes[0]
for f in FILTS:
    s = prim[prim["filt"] == f]
    if len(s):
        xs = s["A8_sh_med_1e3"]; ys = s["A8_1e3"]
        ax.scatter(xs, ys, s=28, label=f, alpha=0.8)
        ok = s["verdict_primary"] == "REPRODUCIBLE-PATTERN"
        if ok.any():
            ax.scatter(xs[ok], ys[ok], s=130, marker="*", color="k")
lim = [0.1, max(prim["A8_1e3"].max(), prim["A8_sh_med_1e3"].max()) * 1.3]
ax.plot(lim, lim, "k--", lw=1, label="A8 = shuffle floor")
ax.plot(lim, [2 * x for x in lim], "k:", lw=1, label="A8 = 2x floor (gate 1)")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlabel("median shuffle A8 (1e-3)"); ax.set_ylabel("real A8 (1e-3)")
ax.set_title("A: amplitude vs block-shuffle floor"); ax.legend(fontsize=7, ncol=2)
ax = axes[1]
for f in FILTS:
    s = prim[prim["filt"] == f]
    if len(s):
        ax.scatter(s["r_xdate_sh_p95"], s["r_xdate"], s=28, label=f, alpha=0.8)
        ok = s["verdict_primary"] == "REPRODUCIBLE-PATTERN"
        if ok.any():
            ax.scatter(s["r_xdate_sh_p95"][ok], s["r_xdate"][ok], s=130, marker="*", color="k")
ax.plot([-0.5, 1.0], [-0.5, 1.0], "k--", lw=1, label="r = shuffle p95")
ax.axhline(0.5, color="k", ls=":", lw=1, label="gate r>=0.5")
ax.set_xlabel("shuffle p95 r_xdate"); ax.set_ylabel("real r_xdate (split-half by date)")
ax.set_title("B: cross-date reproducibility vs null"); ax.legend(fontsize=7, ncol=2)
ax = axes[2]
s = prim[np.isfinite(prim["r_wdate"]) & np.isfinite(prim["r_xdate"])]
for f in FILTS:
    ss = s[s["filt"] == f]
    if len(ss):
        ax.scatter(ss["r_wdate"], ss["r_xdate"], s=28, label=f, alpha=0.8)
ax.plot([-1, 1], [-1, 1], "k--", lw=1)
ax.axhline(0.5, color="k", ls=":", lw=1); ax.axvline(0.5, color="k", ls=":", lw=1)
ax.set_xlabel("r_wdate (within-date exposure split)")
ax.set_ylabel("r_xdate (split-half by date)")
ax.set_title("C: within-date vs cross-date reproducibility")
ax.legend(fontsize=7, ncol=2)
fig.tight_layout()
fig.savefig(f"{OUT}/fig_rms_split.png", dpi=100)
plt.close(fig)

# ---- fig_core
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
m = R[np.isfinite(R["A8_1e3"]) & (R["A8_1e3"] > 0)].copy()
ax = axes[0]
ax.scatter(m["A8core_ratio"], m["A8_1e3"], s=26, alpha=0.8, label="core-excluded / primary A8")
ax.scatter(m["A8bright_ratio"], m["A8_1e3"], s=26, alpha=0.8, marker="s", label="bright-dilation / primary A8")
ok = m["verdict_primary"] == "REPRODUCIBLE-PATTERN"
if ok.any():
    ax.scatter(m["A8core_ratio"][ok], m["A8_1e3"][ok], s=140, marker="*", color="k")
ax.axvline(0.5, color="k", ls=":", lw=1, label="gate ratio 0.5")
ax.set_xlabel("variant A8 / primary A8"); ax.set_ylabel("primary A8 (1e-3)")
ax.set_title("A: core-exclusion and bright-dilation sensitivity"); ax.legend(fontsize=8)
ax = axes[1]
mm = m[np.isfinite(m["r_xdate_core"])]
ax.scatter(mm["r_xdate_core"], mm["r_xdate"], s=26, alpha=0.8)
if ok.any():
    ax.scatter(mm["r_xdate_core"][mm["verdict_primary"] == "REPRODUCIBLE-PATTERN"],
               mm["r_xdate"][mm["verdict_primary"] == "REPRODUCIBLE-PATTERN"], s=140, marker="*", color="k")
ax.plot([-1, 1], [-1, 1], "k--", lw=1)
ax.axhline(0.5, color="k", ls=":", lw=1); ax.axvline(0.5, color="k", ls=":", lw=1)
ax.set_xlabel("r_xdate core-excluded"); ax.set_ylabel("r_xdate primary")
ax.set_title("B: cross-date reproducibility with core blocks excluded")
fig.tight_layout()
fig.savefig(f"{OUT}/fig_core.png", dpi=100)
plt.close(fig)

for fn_ in ("fig_maps.png", "fig_rms_split.png", "fig_core.png"):
    p = f"{OUT}/{fn_}"
    print(fn_, os.path.getsize(p), "bytes", "OVER150K" if os.path.getsize(p) > 150000 else "ok")
print("primary passers:", len(pas), "measurable primary:", int(R["measurable_primary"].sum()),
      "within-date passers:", int((R["verdict_within"] == "WITHIN-DATE-REPRODUCIBLE").sum()))
