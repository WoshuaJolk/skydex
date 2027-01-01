import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT="the project root"; W=ROOT+"/work/muse_keppersistence/"; AFIG=ROOT+"/skydex/muse_keppersistence/assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
fig,axes=plt.subplots(2,2,figsize=(9,7))
# (a) saturated brackets by AB
ax=axes[0,0]
bins=["<15","15-16","16-17","17-18","18-19"]; xc=[14.5,15.5,16.5,17.5,18.5]
dom=[];se=[];paired=[];centre=[]
for b in bins:
    r=S["bracket"].get(f"True|{b}",{})
    dom.append(r.get("diff_of_medians",np.nan)); se.append(r.get("se_dom",np.nan) if r.get("se_dom") is not None else np.nan); paired.append(r.get("paired_diff_med",np.nan)); centre.append(r.get("centre_med",np.nan))
ax.errorbar(xc,dom,yerr=se,fmt="o",color="#c0392b",capsize=3,label="diff-of-medians +/- bootstrap SE")
ax.plot(xc,paired,"^",color="#2471a3",ms=7,label="median paired difference")
ax.plot(xc,centre,"s-",color="#7f8c8d",ms=4,label="raw centre median")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(a) Saturated bracket by brightness (1087 F146, 28 s)",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3)
# (b) decay pooled sat AB<19 centre DOM by lag
ax=axes[0,1]
dec=S["decay"]["satABlt19"]
lags=[1,2,3]; vals=[dec.get(f"lag{l}_DOM",np.nan) for l in lags]; ns=[dec.get(f"lag{l}_n",0) for l in lags]
ax.plot(lags,vals,"o-",color="#6c3483",lw=1.5,ms=6)
for x,y,n in zip(lags,vals,ns): ax.annotate(f"{y:.0f}\n(n={n})",(x,y),textcoords="offset points",xytext=((4,-24) if x==1 else (-4,8) if x==3 else (0,8)),ha=("left" if x==1 else "right" if x==3 else "center"),fontsize=8)
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("lag (exposures)"); ax.set_ylabel("centre median minus lag-1 shift median (nJy)")
ax.set_title("(b) Saturated AB<19 centre DOM by lag (diagnostic)",fontsize=10)
ax.grid(alpha=.3); ax.set_xticks(lags)
# (c) per-detector DOM sat AB<19
ax=axes[1,0]
dets=[f"{i:02d}" for i in range(1,19)]
vals=[];errs=[];ns=[]
for d in dets:
    r=S["per_detector_satlt19"].get(str(int(d)),{})
    vals.append(r.get("diff_of_medians",np.nan)); errs.append(r.get("se_dom",np.nan) if r.get("se_dom") is not None else 0); ns.append(r.get("n",0))
x=np.arange(len(dets))
ax.errorbar(x,vals,yerr=errs,fmt="o",color="#1e8449",capsize=2,ms=5)
ax.axhline(0,color="k",lw=0.8); ax.set_ylabel("diff-of-medians (nJy)"); ax.set_xticks(x); ax.set_xticklabels(dets,fontsize=7)
ax.set_xlabel("detector (wfi)"); ax.set_title("(c) Per-detector bracket, saturated AB<19",fontsize=10); ax.grid(alpha=.3,axis="y")
# annotate n=0 detectors
for i,n in enumerate(ns):
    if n==0: ax.annotate("n=0",(i,0),textcoords="offset points",xytext=(0,6),ha="center",fontsize=6)
# (d) unsaturated brackets control
ax=axes[1,1]
bins2=["<15","15-16","16-17","17-18","18-19","19-20","20-21"]; xc2=np.arange(len(bins2))+14.3
dom=[];se=[];paired=[]
for b in bins2:
    r=S["bracket"].get(f"False|{b}",{})
    dom.append(r.get("diff_of_medians",np.nan)); se.append(r.get("se_dom",np.nan) if r.get("se_dom") is not None else np.nan); paired.append(r.get("paired_diff_med",np.nan))
ax.errorbar(xc2,dom,yerr=se,fmt="o",color="#7d6608",capsize=3,label="unsat. diff-of-medians")
ax.plot(xc2,paired,"^",color="#2471a3",ms=6,label="unsat. paired-diff median")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(d) Unsaturated control bracket by brightness",fontsize=10); ax.legend(fontsize=7); ax.grid(alpha=.3)
fig.tight_layout()
fig.savefig(AFIG+"persistence_kep1087.png",dpi=110)
print("fig1 bytes",os.path.getsize(AFIG+"persistence_kep1087.png"))
# stamps: strongest paired-diff saturated targets, one per quad max
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"))
_sh=D[(D.lag==1)&(D["shift"]!="centre")].groupby("target_row").flux02.mean()
D=D.join(_sh.rename("shiftmean"),on="target_row"); D["flux_corr"]=D.flux02-D.shiftmean
lag1=D[(D.lag==1)&(D["shift"]=="centre")&D.sat&(D.ndq==0)&(~D.contam1.astype(bool))].copy()
lag1=lag1.sort_values("flux_corr",ascending=False)
chosen=lag1.drop_duplicates("quad_id").head(6)
print("stamp targets",chosen.target_row.tolist(),chosen.flux_corr.round(0).tolist())
def stamp(prog,exp,filt,det,x,y):
    arr,meta=read_cal(f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf",names=("data",),nchunk=3)
    data=arr["data"].astype(float)*float(meta["njy_per_pix"]); del arr
    ix,iy=int(round(x)),int(round(y))
    return data[iy-12:iy+13,ix-12:ix+13]
Q=pd.read_csv(W+"quads.csv",dtype={"prog":str})
if len(chosen)==0:
    fig,ax=plt.subplots(figsize=(8,2)); ax.text(0.5,0.5,"no saturated clean targets",ha="center"); fig.savefig(AFIG+"latent_stamps.png",dpi=100); print("fig2 empty"); raise SystemExit
fig,axes=plt.subplots(len(chosen),4,figsize=(10,2.2*len(chosen)))
if len(chosen)==1: axes=[axes]
for i,r in enumerate(chosen.itertuples()):
    q=Q[Q.quad_id==r.quad_id].iloc[0]
    items=[("pred "+str(q.pred_exp)[-9:],str(q.pred_exp)),("lag1 centre",str(q.succ1_exp)),("lag1 shifted+37,-29",str(q.succ1_exp)),("lag2 centre",str(q.succ2_exp))]
    coords=[(r.x,r.y),(r.x,r.y),(r.x+37,r.y-29),(r.x,r.y)]
    for j,((lab,exp),(cx,cy)) in enumerate(zip(items,coords)):
        st=stamp(str(r.prog),exp,str(r.filt),int(r.det),cx,cy)
        ax=axes[i,j]; ax.imshow(st,cmap="inferno",vmin=np.nanpercentile(st,5),vmax=np.nanpercentile(st,99.5),origin="lower")
        ax.plot([12],[12],marker="+",color="cyan",ms=9,mew=1.5)
        ax.set_title(lab,fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        if j==0: ax.set_ylabel(f"{r.quad_id} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat",fontsize=7)
    axes[i,1].set_xlabel(f"paired diff={r.flux_corr:.0f} nJy (centre {r.flux02:.0f})",fontsize=7)
fig.tight_layout()
fig.savefig(AFIG+"latent_stamps.png",dpi=100)
print("fig2 bytes",os.path.getsize(AFIG+"latent_stamps.png"))
