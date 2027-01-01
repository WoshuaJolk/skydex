import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W = "./work/muse_bulgebrightflux"
ID = "roman-gaia-dr4-bulge-bright-flux-recovery-measurement"
S = f"./skydex/muse_bulgebrightflux/{ID}"
os.makedirs(S, exist_ok=True)
meas = pd.read_csv(f"{W}/measurements_ratio.csv")
_mf = ("matchfail_filt" in meas) and (meas.matchfail_filt==True)
brightA = meas[(meas.kind=="bright") & meas.quality & (meas.tier=="A") & (~_mf) & np.isfinite(meas.R_crowd_corr)].copy()
brightB = meas[(meas.kind=="bright") & meas.quality & (meas.tier=="B") & (~_mf) & np.isfinite(meas.R_crowd_corr)].copy()
unk = pd.read_csv(f"{W}/UNKNOWN-OBJECTS.csv") if os.path.exists(f"{W}/UNKNOWN-OBJECTS.csv") else pd.DataFrame()
unk_ids = set(unk.source_id) if len(unk) else set()

# fig_ratio
fig, axes = plt.subplots(1,2, figsize=(9,3.6))
for filt, g in brightA.groupby("filt"):
    axes[0].scatter(g.G, g.R_crowd_corr, s=7, alpha=0.6, label=filt)
    axes[1].scatter(g.pred_AB, g.R_crowd_corr, s=7, alpha=0.6, label=filt)
if len(brightB):
    axes[0].scatter(brightB.G, brightB.R_crowd_corr, s=7, alpha=0.25, marker="x", label="tierB")
    axes[1].scatter(brightB.pred_AB, brightB.R_crowd_corr, s=7, alpha=0.25, marker="x")
for ax, lab in ((axes[0],"Gaia G (mag)"), (axes[1],"Gaia-predicted Roman AB")):
    ax.axhline(1.0, color="k", lw=0.8); ax.set_yscale("log"); ax.set_xlabel(lab); ax.set_ylabel("R_crowd_corr = F(Rc)/F_pred/C_Rc (A5 headline)")
    ax.set_ylim(0.02,5); ax.grid(alpha=0.3)
axes[0].legend(markerscale=2, fontsize=8, ncol=2)
fig.suptitle("Bulge 1054 bright DR4 stars: Tier A (dots) vs Tier B (x), frozen NN gates")
fig.tight_layout(); fig.savefig(f"{S}/fig_ratio.png", dpi=100); plt.close(fig)

# fig_growth
grow = pd.read_csv(f"{W}/growth.csv")
fig, ax = plt.subplots(figsize=(6,3.8))
radii=[5,10,20,40,70,100]
for _, r in grow.iterrows():
    y=[r[f"med_F{rr}_over_pred"] for rr in radii]
    sty="-" if r.kind=="bright" else "--"
    ax.plot(radii,y,sty+"o",label=f"{r.kind} {r.filt} n={int(r.n)}")
ax.axhline(1.0,color="k",lw=0.8); ax.set_xscale("log"); ax.set_xlabel("aperture radius (px)")
ax.set_ylabel("median F(R)/F_pred (uncorrected)"); ax.grid(alpha=0.3); ax.legend(fontsize=7,ncol=2)
fig.tight_layout(); fig.savefig(f"{S}/fig_growth.png", dpi=100); plt.close(fig)

# fig_nn
nnb_p = f"{W}/law_nnbin.csv"
fig, ax = plt.subplots(figsize=(6,3.8))
if os.path.exists(nnb_p):
    nnb=pd.read_csv(nnb_p)
    x=np.arange(len(nnb))
    ax.bar(x, nnb.med_Rcrowd)
    ax.set_xticks(x); ax.set_xticklabels([f"{b} (n={int(n)})" for b,n in zip(nnb.nnbin, nnb.n)])
ax.axhline(1.0,color="k",lw=0.8); ax.set_ylabel("median R_corr (Tier A+B+C quality rows, by nn_sig bin)")
ax.set_xlabel("nearest significant neighbour distance (px)"); ax.grid(axis="y",alpha=0.3)
fig.tight_layout(); fig.savefig(f"{S}/fig_nn.png", dpi=100); plt.close(fig)

# fig_subfield: median R_corr table as bar per subfield x filter (Tier A)
fig, ax = plt.subplots(figsize=(7,3.8))
sfp=f"{W}/law_subfield_filter.csv"
if os.path.exists(sfp):
    sf=pd.read_csv(sfp); filts=sorted(sf.filt.unique()); subs=sorted(sf.subfield.unique())
    x=np.arange(len(subs)); wdt=0.8/max(1,len(filts))
    for i,filt in enumerate(filts):
        vals=[]; labs=[]
        for s in subs:
            r=sf[(sf.subfield==s)&(sf.filt==filt)]
            vals.append(float(r.med_Rcrowd.iloc[0]) if len(r) else np.nan)
        ax.bar(x+i*wdt, vals, width=wdt, label=filt)
    ax.set_xticks(x+wdt*len(filts)/2); ax.set_xticklabels([f"sub{s}" for s in subs])
    ax.legend(fontsize=8,ncol=2)
ax.axhline(1.0,color="k",lw=0.8); ax.set_ylabel("median R_crowd_corr (Tier A)"); ax.set_xlabel("bulge subfield")
ax.grid(axis="y",alpha=0.3); fig.tight_layout(); fig.savefig(f"{S}/fig_subfield.png", dpi=100); plt.close(fig)

# fig_detector
det=pd.read_csv(f"{W}/per_detector.csv") if os.path.exists(f"{W}/per_detector.csv") else pd.DataFrame()
fig, ax = plt.subplots(figsize=(7,3.6))
if len(det):
    ax.bar([f"wfi{int(d):02d}" for d in det.det], det.med_Rcrowd)
    for i,r in det.iterrows(): ax.text(list(det.index).index(i), r.med_Rcorr+0.02, str(int(r.n)), ha="center", fontsize=7)
    ax.set_ylim(0, max(1.3,float(det.med_Rcrowd.max())*1.15))
ax.axhline(1.0,color="k",lw=0.8); ax.set_ylabel("median R_crowd_corr (Tier A)"); ax.set_xlabel("detector"); ax.grid(axis="y",alpha=0.3)
fig.tight_layout(); fig.savefig(f"{S}/fig_detector.png", dpi=100); plt.close(fig)

# fig_stamps montage brightest per filter present
try:
    st=np.load(f"{W}/example_stamps.npz"); keys=sorted(st.files)[:6]
except Exception:
    keys=[]
fig, axes = plt.subplots(1, max(1,len(keys)), figsize=(2.4*max(1,len(keys)),2.4))
if len(keys)==1: axes=[axes]
for ax,k in zip(axes,keys):
    a=st[k][100:301,100:301]; v=np.nanpercentile(np.abs(a[np.isfinite(a)]),99.5) if np.isfinite(a).any() else 1
    ax.imshow(np.arcsinh(a/(0.02*v+1e-9)), cmap="gray", origin="lower")
    ax.set_title(f"brightest {k}", fontsize=9); ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig(f"{S}/fig_stamps.png", dpi=70); plt.close(fig)
for f in ("fig_ratio.png","fig_growth.png","fig_nn.png","fig_subfield.png","fig_detector.png","fig_stamps.png"):
    p=f"{S}/{f}"; print(f, os.path.getsize(p) if os.path.exists(p) else "MISSING", flush=True)
