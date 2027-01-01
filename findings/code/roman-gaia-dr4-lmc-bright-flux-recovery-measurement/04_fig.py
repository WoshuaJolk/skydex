import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[k]="1"
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT="the project root"; W=ROOT+"/work/muse_gaiadr4lmcbright/"; FIG=W+"fig/"; os.makedirs(FIG,exist_ok=True)
M=pd.read_csv(W+"measurements_with_ratios.csv")
UNK=pd.read_csv(W+"UNKNOWN-OBJECTS.csv") if os.path.exists(W+"UNKNOWN-OBJECTS.csv") else pd.DataFrame()
bright=M[(M.kind=="bright")&M.quality.astype(bool)]
ctrl=M[(M.kind=="control")&M.quality.astype(bool)]
def save(fig,name,dpi=100):
    fig.tight_layout(); fig.savefig(FIG+name,dpi=dpi); plt.close(fig)
    print(name, os.path.getsize(FIG+name))
# growth
fig,axes=plt.subplots(1,2,figsize=(9,3.6),sharey=True)
RADII=[3,5,10,20,40,70,100,160]
for ax,kind in [(axes[0],"bright"),(axes[1],"control")]:
    df=bright if kind=="bright" else ctrl
    for (prog,filt),g in df.groupby(["prog","filt"]):
        med=[np.nanmedian(g[f"F{R}"]/g.F_pred) for R in RADII]
        ax.plot(RADII,med,"o-",ms=3,lw=1,label=f"{prog} {filt} n={len(g)}")
    ax.set_xscale("log"); ax.set_xlabel("radius px"); ax.set_title(kind+" median F(R)/F_pred")
    ax.axhline(1,color="k",lw=0.7); ax.legend(fontsize=5,ncol=2); ax.grid(alpha=0.3)
axes[0].set_ylabel("median ratio")
save(fig,"fig_growth.png")
# ratio vs G and pred AB
bright=bright.copy(); bright["predAB"]=31.4-2.5*np.log10(bright.F_pred)
fig,axes=plt.subplots(1,2,figsize=(9,3.6))
for (prog,filt),g in bright.groupby(["prog","filt"]):
    axes[0].scatter(g.G,g.R_corr,s=8,alpha=0.6,label=f"{prog} {filt}")
    axes[1].scatter(g.predAB,g.R_corr,s=8,alpha=0.6)
    axes[0].plot([g.G.min(),g.G.max()],[np.median(g.R_corr)]*2,lw=2)
axes[0].set_xlabel("Gaia G"); axes[0].set_ylabel("R_corr"); axes[0].set_yscale("log"); axes[0].grid(alpha=0.3); axes[0].legend(fontsize=5,ncol=2)
axes[1].set_xlabel("predicted Roman AB"); axes[1].set_yscale("log"); axes[1].grid(alpha=0.3)
axes[0].set_title("R_corr vs G (lines=medians)"); axes[1].set_title("R_corr vs predicted AB")
if len(UNK):
    rep=UNK[UNK.repeatable.astype(bool)] if "repeatable" in UNK else UNK
    for sid in rep.source_id.values[:20]:
        g=bright[bright.source_id==sid]
        axes[0].scatter(g.G,g.R_corr,s=60,marker="x",color="k")
save(fig,"fig_ratio.png")
# detector
fig,ax=plt.subplots(figsize=(8,3.4))
rows=[]
for det,g in bright.groupby("det"):
    rows.append((int(det),len(g),float(np.nanmedian(g.R_corr))))
rows.sort()
ax.errorbar([r[0] for r in rows],[r[2] for r in rows],fmt="o-",ms=4,lw=1)
for d,n,m in rows: ax.annotate(str(n),(d,m),fontsize=6,textcoords="offset points",xytext=(0,4))
ax.axhline(1,color="k",lw=0.8); ax.set_xlabel("detector wfi"); ax.set_ylabel("median R_corr (bright pooled)"); ax.set_title("per-detector median R_corr; labels=n"); ax.grid(alpha=0.3)
ax.set_xticks(range(1,19))
save(fig,"fig_detector.png")
# montage from saved stamps: brightest bright per prog-filt + control, from targets montage selection in 02 (files exist)
T=pd.read_csv(W+"targets.csv")
sel=[]
for (prog,filt),q in T.groupby(["prog","filt"]):
    b=q[q.kind=="bright"].sort_values("G").head(2); c=q[q.kind=="control"].sort_values("G").head(1)
    sel.extend(list(b.target_id)+list(c.target_id))
sel=[int(x) for x in sel if os.path.exists(f"{W}stamps/stamp_{int(x):05d}.npy")]
sel=sel[:18]
ncol=6; nrow=int(np.ceil(len(sel)/ncol)) if sel else 1
fig,axes=plt.subplots(nrow,ncol,figsize=(10,2.2*nrow))
axes=np.atleast_1d(axes).ravel()
mmap={int(r.target_id):r for r in M.itertuples()}
for ax,tid in zip(axes,sel):
    a=np.load(f"{W}stamps/stamp_{tid:05d}.npy")
    v=np.nanpercentile(a[np.isfinite(a)],[1,99.5]) if np.isfinite(a).any() else (0,1)
    disp=np.arcsinh(a/max(v[1],1e-9))
    ax.imshow(disp,cmap="viridis",origin="lower",vmin=-0.2,vmax=1.2)
    r=mmap.get(tid)
    ttl=f"tid{tid} {r.prog}/{r.filt}\nG={r.G:.2f} {r.kind} Rcorr={r.R_corr:.2f}" if r is not None and np.isfinite(getattr(r,"R_corr",np.nan)) else f"tid{tid}"
    ax.set_title(ttl,fontsize=6); ax.axis("off")
for ax in axes[len(sel):]: ax.axis("off")
save(fig,"fig_stamps.png",dpi=80)
print("DONE04")
