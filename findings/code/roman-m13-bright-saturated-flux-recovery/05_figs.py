import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RES=os.path.join(ROOT,"work/muse_m13brightflux/results"); FIG=os.path.join(ROOT,"work/muse_m13brightflux/figs")
os.makedirs(FIG,exist_ok=True)
info=json.load(open(RES+"/catalogue_info.json")); thr=info["gate_thr"]
P=pd.read_csv(RES+"/bright_parent.csv"); S=pd.read_csv(RES+"/stamp_summary.csv")
tab=pd.read_csv(RES+"/strata_P.csv"); tabc=pd.read_csv(RES+"/strata_P_nn15.csv")
# fig1 recovery strata
fig,axes=plt.subplots(1,2,figsize=(10,4.2))
x=np.arange(len(tab)); labels=[s.replace("-","-") for s in tab.stratum]
axes[0].errorbar(x,tab.med_R,yerr=tab.mad_dm*0.921,fmt="o-",label="P all (catalogue R_cat)",color="tab:blue")
axes[0].errorbar(x,tabc.med_R,yerr=tabc.mad_dm*0.921,fmt="s--",label="P nn>=1.5",color="tab:cyan")
axes[0].axhline(1.0,color="k",lw=0.8); axes[0].axhline(0.75,color="r",lw=0.7,ls=":"); axes[0].axhline(1.33,color="r",lw=0.7,ls=":")
axes[0].set_xticks(x); axes[0].set_xticklabels(labels); axes[0].set_xlabel("radius (arcmin)"); axes[0].set_ylabel("median R_cat (m_f146 / Gaia-pred)"); axes[0].set_ylim(0,1.6); axes[0].legend(fontsize=8); axes[0].set_title("Catalogue psf recovery vs radius")
s1=S[S["set"].str.contains("S1")]
for i,(lo,hi) in enumerate([(0,2),(2,5),(5,8),(8,15),(15,30),(30,45)]):
    ss=s1[(s1.r_arcmin>=lo)&(s1.r_arcmin<hi)&np.isfinite(s1.R_stamp)]
    if len(ss): axes[1].plot([i],[np.nanmedian(ss.R_stamp)],"o",color="tab:orange",ms=9)
    for _,r in ss.iterrows(): axes[1].plot(i,r.R_stamp,"o",color="tab:orange",alpha=0.55,ms=5)
axes[1].axhline(1.0,color="k",lw=0.8); axes[1].axhline(0.75,color="r",ls=":"); axes[1].axhline(1.33,color="r",ls=":")
axes[1].set_xticks(range(6)); axes[1].set_xticklabels(labels); axes[1].set_xlabel("radius (arcmin)"); axes[1].set_ylabel("R_stamp (F8 aperture / pred, corr.)"); axes[1].set_ylim(0,2.2); axes[1].set_title("L2 stamp recovery, S1 stratified bright")
fig.tight_layout(); fig.savefig(FIG+"/fig_recovery_strata.png",dpi=110); plt.close(fig)
# fig2 dm vs G
fig,ax=plt.subplots(figsize=(8,4.6))
for i,(lo,hi) in enumerate([(0,2),(2,5),(5,8),(8,15),(15,200)]):
    ss=P[(P.r_arcmin>=lo)&(P.r_arcmin<hi)]
    ax.scatter(ss.G,ss.dm,s=14,alpha=0.55,label="r %s-%s"%(lo,hi if hi<200 else 45))
kv=P[P.known_any==True]
if len(kv): ax.scatter(kv.G,kv.dm,s=90,marker="x",color="k",label="known-var flags")
ax.axhline(thr,color="r",ls="--",lw=1); ax.axhline(-thr,color="r",ls="--",lw=1); ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("Gaia DR4 G"); ax.set_ylabel("dm = m_f146 - m_pred (mag)"); ax.set_title("Catalogue flux offset vs G (dashed = frozen gate %.2f mag)"%thr); ax.legend(fontsize=8,markerscale=1.2); ax.set_ylim(-3,3)
fig.tight_layout(); fig.savefig(FIG+"/fig_dm_G.png",dpi=110); plt.close(fig)
# fig3 growth
fig,ax=plt.subplots(figsize=(7.5,4.4))
RAD=[1.5,3.0,5.0,8.0]
for lab,mask,col in [("S1 bright",S["set"].str.contains("S1"),"tab:orange"),("S2 outliers",S["set"].str.contains("S2"),"tab:red"),("S3 controls",S["set"].str.contains("S3"),"tab:blue")]:
    sub=S[mask]
    med=[np.nanmedian(sub["F%s_med"%R]/sub.F_pred) for R in RAD]
    ax.plot(RAD,med,"o-",label=lab,color=col)
ax.axhline(1.0,color="k",lw=0.8); ax.set_xscale("log"); ax.set_xticks(RAD); ax.get_xaxis().set_major_formatter(matplotlib.ticker.ScalarFormatter())
ax.set_xlabel("aperture radius (px, 0.11 arcsec/px)"); ax.set_ylabel("median F(R)/F_pred"); ax.set_title("Aperture growth on L2 stamps (uncorrected for Acorr)"); ax.legend(fontsize=9); ax.set_ylim(0,1.6)
fig.tight_layout(); fig.savefig(FIG+"/fig_growth.png",dpi=110); plt.close(fig)
# fig4 stamps montage
try:
    U=pd.read_csv(RES+"/unknowns_all.csv"); unk=U[U.verdict.str.startswith("UNKNOWN")].head(8)
except Exception:
    unk=pd.DataFrame(columns=["det","sid"])
Z=np.load(RES+"/median_stamps.npz")
keys=[]
for _,r in unk.iterrows():
    k="%s_%s"%(r.det,int(r.sid))
    if k in Z: keys.append((k,"UNK%d"%int(r.unk_rank)))
s1s=S[S["set"].str.contains("S1")].sort_values("G").head(4)
for _,r in s1s.iterrows():
    k="%s_%s"%(r.det,int(r.sid))
    if k in Z and k not in [a for a,_ in keys]: keys.append((k,"S1 G=%.1f"%r.G))
keys=keys[:12]
if keys:
    ncol=4; nrow=int(np.ceil(len(keys)/ncol)); fig,axes=plt.subplots(nrow,ncol,figsize=(10,2.6*nrow))
    axes=np.atleast_1d(axes).ravel()
    for ax,(k,lab) in zip(axes,keys):
        im=Z[k]; v=np.nanpercentile(np.abs(im[np.isfinite(im)]),99.5) if np.isfinite(im).any() else 1
        ax.imshow(np.arcsinh(im/max(v,1e-9)),cmap="viridis",origin="lower"); ax.set_title(lab,fontsize=8); ax.set_xticks([]); ax.set_yticks([])
    for ax in axes[len(keys):]: ax.axis("off")
    fig.suptitle("Median L2 stamps (33x33 px, asinh, date1 F146 x5 exposures)")
    fig.tight_layout(); fig.savefig(FIG+"/fig_stamps.png",dpi=110); plt.close(fig)
print("figs done",os.listdir(FIG))
for f in sorted(os.listdir(FIG)): print(f,os.path.getsize(os.path.join(FIG,f)))
