"""muse_kepskyflat 05_figs: figures from frozen tables/maps. No new statistics."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
W="work/muse_kepskyflat"
DET=[f"wfi{d:02d}" for d in range(1,19)]

def main():
    M=pd.read_csv(f"{W}/maps_summary.csv")
    Z=np.load(f"{W}/maps_store.npz")
    meas=M[M.measurable==True]
    rep=set(M[M.verdict=="REPRODUCIBLE-PATTERN"].det) if "verdict" in M else set()
    # fig_maps
    allv=np.concatenate([np.asarray(Z[f"F146_{d}"]).ravel() for d in DET if f"F146_{d}" in Z]) if len(Z) else np.array([0.0])
    vmax=float(np.nanpercentile(np.abs(allv[np.isfinite(allv)]),98)) if np.isfinite(allv).any() else 1.0
    fig,axes=plt.subplots(3,6,figsize=(11,6))
    for ax,det in zip(axes.ravel(),DET):
        if f"F146_{det}" in Z:
            im=ax.imshow(np.asarray(Z[f"F146_{det}"])*1e3,cmap="RdBu_r",vmin=-vmax*1e3,vmax=vmax*1e3,origin="lower")
        ax.set_title(det+("*" if det in rep else ""),fontsize=9)
        ax.set_xticks([]); ax.set_yticks([])
        if det in rep:
            for s in ax.spines.values(): s.set_edgecolor("red"); s.set_linewidth(2)
    fig.suptitle("Kepler 1087 F146 mean post-plane fractional residual map x1e3 per detector (* = passes all frozen gates)")
    cax = fig.add_axes([0.935,0.18,0.018,0.64])
    fig.colorbar(im,cax=cax,label="fractional x1e3")
    fig.tight_layout(rect=[0,0,0.92,0.94]); fig.savefig(f"{W}/fig_maps.png",dpi=110); plt.close(fig)
    # fig_rms_split
    fig,axes=plt.subplots(1,3,figsize=(12,4))
    ax=axes[0]
    ax.scatter(meas.A8_shuffle_med_1e3,meas.A8_1e3,s=35)
    lim=[0,max(float(meas.A8_shuffle_med_1e3.max()),float(meas.A8_1e3.max()))*1.15]
    ax.plot(lim,[x for x in lim],color="grey",ls="--",label="A8 = shuffle floor")
    ax.plot(lim,[2*x for x in lim],color="red",ls=":",label="frozen gate 2x floor")
    rrep=meas[meas.det.isin(rep)]
    if len(rrep): ax.scatter(rrep.A8_shuffle_med_1e3,rrep.A8_1e3,marker="*",s=220,color="red",label="passes all gates")
    ax.set_xlabel("median shuffle A8 x1e3"); ax.set_ylabel("real A8 x1e3"); ax.set_title("A amplitude vs shuffle floor"); ax.legend(fontsize=8)
    ax=axes[1]
    ax.scatter(meas.r_shuffle_p95,meas.r_split,s=35)
    ax.plot([-0.2,1],[-0.2,1],color="grey",ls="--"); ax.axhline(0.5,color="red",ls=":",label="frozen r>=0.5")
    if len(rrep): ax.scatter(rrep.r_shuffle_p95,rrep.r_split,marker="*",s=220,color="red")
    ax.set_xlabel("shuffle r_split p95"); ax.set_ylabel("real r_split"); ax.set_title("B chronological split-half"); ax.legend(fontsize=8)
    ax=axes[2]
    ax.scatter(meas.r_epoch_shuffle_p95,meas.r_epoch,s=35)
    ax.plot([-0.2,1],[-0.2,1],color="grey",ls="--"); ax.axhline(0.5,color="red",ls=":",label="frozen r>=0.5")
    if len(rrep): ax.scatter(rrep.r_epoch_shuffle_p95,rrep.r_epoch,marker="*",s=220,color="red")
    ax.set_xlabel("shuffle r_epoch p95"); ax.set_ylabel("real r_epoch"); ax.set_title("C epoch A vs B"); ax.legend(fontsize=8)
    fig.suptitle("Kepler 1087 F146 per-detector amplitude and reproducibility vs block-shuffle nulls")
    fig.tight_layout(rect=[0,0,1,0.92]); fig.savefig(f"{W}/fig_rms_split.png",dpi=110); plt.close(fig)
    # fig_focalplane
    FZ=np.load(f"{W}/focalplane_store.npz"); dbar=np.asarray(FZ["dbar"])*1e3; xy=np.asarray(FZ["xy"]); dets=[str(x) for x in FZ["dets"]]
    D=pd.read_csv(f"{W}/exposure_deltas.csv")
    eA=D[D.epoch=="A"].groupby("det")["level_offset"].mean(); eB=D[D.epoch=="B"].groupby("det")["level_offset"].mean()
    fig,axes=plt.subplots(1,2,figsize=(11,4.5))
    ax=axes[0]; sc=ax.scatter(xy[0]/3600.0,xy[1]/3600.0,c=dbar,cmap="RdBu_r",s=180)
    for x,y,t,v in zip(xy[0]/3600.0,xy[1]/3600.0,dets,dbar): ax.annotate(f"{t}\n{v:.2f}",(x,y),fontsize=7,ha="center")
    ax.set_xlabel("slot x deg (gnomonic)"); ax.set_ylabel("slot y deg"); ax.set_title("A mean focal-plane delta x1e3 per detector")
    fig.colorbar(sc,ax=ax,label="delta x1e3")
    ax=axes[1]; common=[d for d in dets if d in eA.index and d in eB.index]
    ax.scatter([eA[d]*1e3 for d in common],[eB[d]*1e3 for d in common],s=45)
    for d in common: ax.annotate(d,(eA[d]*1e3,eB[d]*1e3),fontsize=7)
    lim=np.array([-max(abs(eA[common].max()*1e3),abs(eB[common].max()*1e3),1),max(abs(eA[common].min()*1e3),abs(eB[common].min()*1e3),1)])
    ax.plot(lim,lim,color="grey",ls="--"); ax.set_xlabel("epoch A mean delta x1e3"); ax.set_ylabel("epoch B mean delta x1e3"); ax.set_title("B epoch A vs B delta per detector")
    fig.suptitle("Kepler 1087 F146 focal-plane (tile-scale) post-plane level offsets")
    fig.tight_layout(rect=[0,0,1,0.92]); fig.savefig(f"{W}/fig_focalplane.png",dpi=110); plt.close(fig)
    for fn in ("fig_maps.png","fig_rms_split.png","fig_focalplane.png"):
        print(fn, os.path.getsize(f"{W}/{fn}"))
if __name__=="__main__":
    main()
