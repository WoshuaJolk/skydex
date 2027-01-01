import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT="the project root"; W=ROOT+"/work/muse_lmcpersistence/"; AFIG=ROOT+"/skydex/muse_lmcpersistence/assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
fig,axes=plt.subplots(2,2,figsize=(9,7))
# (a) saturated A brackets by AB bin
ax=axes[0,0]
bins=["<15","15-16","16-17","17-18"]; xc=[14.5,15.5,16.5,17.5]
dom=[];se=[];paired=[];centre=[]
for b in bins:
    r=S["bracket"].get(f"A|True|{b}",{})
    dom.append(r.get("diff_of_medians",np.nan)); se.append(r.get("se_dom",np.nan)); paired.append(r.get("paired_diff_med",np.nan)); centre.append(r.get("centre_med",np.nan))
ax.errorbar(xc,dom,yerr=se,fmt="o",color="#c0392b",capsize=3,label="diff-of-medians +/- bootstrap SE")
ax.plot(xc,paired,"^",color="#2471a3",ms=7,label="median paired difference")
ax.plot(xc,centre,"s-",color="#7f8c8d",ms=4,label="raw centre median (crowding-biased)")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(a) Saturated bracket by brightness (1006)",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3)
# (b) AB<15 saturated centre medians by lag
ax=axes[0,1]
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"))
g=D[(D["sample"]=="A")&(D["shift"]=="centre")&(D.sat)&(D.ab<15)&(~D.contam1.astype(bool))&(D.ndq==0)]
lags=[1,2,3]; meds=[float(g[g.lag==l].flux02.median()) for l in lags]; ns=[int((g.lag==l).sum()) for l in lags]
ax.plot(lags,meds,"o-",color="#6c3483",lw=1.5,ms=6)
for x,y,n in zip(lags,meds,ns): ax.annotate(f"{y:.0f}\n(n={n})",(x,y),textcoords="offset points",xytext=(0,8),ha="center",fontsize=8)
b15=S["bracket"]["A|True|<15"]
ax.axhline(b15["shift_med"],color="#c0392b",ls="--",lw=1,label=f"lag-1 shift-mean median {b15['shift_med']:.0f}")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("lag (exposures, about 2 min steps)"); ax.set_ylabel("raw centre median flux (nJy)")
ax.set_title("(b) AB<15 saturated centre median by lag",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3); ax.set_xticks(lags)
# (c) per-filter DOM AB<15 saturated
ax=axes[1,0]
filts=["f213","f062","f106","f129","f158","f184","f146","f087"]
vals=[];errs=[]
for f in filts:
    r=S["per_filter_ABlt15sat"].get(f,{})
    vals.append(r.get("diff_of_medians",np.nan)); errs.append(r.get("se_dom",np.nan) if np.isfinite(r.get("se_dom",np.nan)) else 0)
ax.errorbar(filts,vals,yerr=errs,fmt="o",color="#1e8449",capsize=3,ms=6)
ax.axhline(0,color="k",lw=0.8); ax.set_ylabel("diff-of-medians (nJy)")
ax.set_title("(c) Per-filter bracket, AB<15 saturated",fontsize=10)
ax.grid(alpha=.3,axis="y"); ax.tick_params(labelsize=8)
# (d) B1 sparse-field brackets by AB bin (saturated)
ax=axes[1,1]
xs=[]; ds=[]; es=[]; ps=[]
for i,b in enumerate(["<15","15-16","16-17","17-18"]):
    r=S["bracket"].get(f"B1|True|{b}",{})
    xs.append(14.5+i); ds.append(r.get("diff_of_medians",np.nan)); es.append(r.get("se_dom",0) or 0); ps.append(r.get("paired_diff_med",np.nan))
ax.errorbar(xs,ds,yerr=es,fmt="o",color="#7d6608",capsize=3,label="B1 diff-of-medians +/- SE")
ax.plot(xs,ps,"^",color="#2471a3",ms=7,label="B1 paired-diff median")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("program 1018 predecessor AB bin centre"); ax.set_ylabel("lag-1 flux at tile jump (nJy)")
ax.set_title("(d) 1018 tile jump (10.7 min), sparse field",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3)
fig.tight_layout()
fig.savefig(AFIG+"persistence_lmc.png",dpi=110)
print("fig1 bytes",os.path.getsize(AFIG+"persistence_lmc.png"))
# ---- stamps figure (strongest paired-difference saturated targets) ----
_sh=D[(D.lag==1)&(D["shift"]!="centre")].groupby("target_row").flux02.mean()
D=D.join(_sh.rename("shiftmean"),on="target_row"); D["flux_corr"]=D.flux02-D.shiftmean
lag1=D[(D.lag==1)&(D["shift"]=="centre")&(D["sample"]=="A")&D.sat&(D.ndq==0)&(~D.contam1.astype(bool))].copy()
lag1=lag1.sort_values("flux_corr",ascending=False)
chosen=lag1.drop_duplicates("quad_id").head(6)
print("stamp targets",chosen.target_row.tolist(),chosen.flux_corr.round(0).tolist())
def stamp(prog,exp,filt,det,x,y):
    arr,meta=read_cal(f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf",names=("data",),nchunk=3)
    data=arr["data"].astype(float)*float(meta["njy_per_pix"]); del arr
    ix,iy=int(round(x)),int(round(y))
    return data[iy-12:iy+13,ix-12:ix+13],float(meta["njy_per_pix"])
Q=pd.read_csv(W+"quads.csv",dtype={"prog":str})
fig,axes=plt.subplots(len(chosen),4,figsize=(10,2.2*len(chosen)))
if len(chosen)==1: axes=[axes]
for i,r in enumerate(chosen.itertuples()):
    q=Q[Q.quad_id==r.quad_id].iloc[0]
    items=[(f"pred {str(q.pred_exp)[-9:]}",str(q.pred_exp)),(f"lag1 centre",str(q.succ1_exp)),(f"lag1 shifted+37,-29",str(q.succ1_exp)),(f"lag2 centre",str(q.succ2_exp))]
    coords=[(r.x,r.y),(r.x,r.y),(r.x+37,r.y-29),(r.x,r.y)]
    stamps=[]
    for (lab,exp),(cx,cy) in zip(items,coords):
        st,_=stamp(str(r.prog),exp,str(r.filt),int(r.det),cx,cy); stamps.append(st)
    for j,(st,(lab,exp)) in enumerate(zip(stamps,items)):
        ax=axes[i,j]; ax.imshow(st,cmap="inferno",vmin=np.nanpercentile(st,5),vmax=np.nanpercentile(st,99.5),origin="lower")
        ax.plot([12],[12],marker="+",color="cyan",ms=9,mew=1.5)
        ax.set_title(lab,fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        if j==0: ax.set_ylabel(f"{r.quad_id} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat",fontsize=7)
    axes[i,1].set_xlabel(f"paired diff={r.flux_corr:.0f} nJy (centre {r.flux02:.0f})",fontsize=7)
fig.tight_layout()
fig.savefig(AFIG+"latent_stamps.png",dpi=100)
print("fig2 bytes",os.path.getsize(AFIG+"latent_stamps.png"))
