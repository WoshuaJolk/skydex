import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"; AFIG=ROOT+"/skydex/muse_m13persistence/assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
BINS=["<15","15-16","16-17","17-18","18-19","19-20","20-21"]; XC=[14.3,15.5,16.5,17.5,18.5,19.5,20.5]
fig,axes=plt.subplots(2,2,figsize=(9.5,7))
# (a) pooled lag1 bracket by AB bin, saturated
ax=axes[0,0]
dom=[];se=[];paired=[]
for b in BINS:
    r=S["bracket"].get(f"A|True|{b}",{})
    if r.get("n",0)<10: dom.append(np.nan); se.append(0); paired.append(np.nan); continue
    dom.append(r.get("diff_of_medians",np.nan)); se.append(r.get("se_dom",np.nan) if np.isfinite(r.get("se_dom",np.nan)) else 0); paired.append(r.get("paired_diff_med",np.nan))
ax.errorbar(XC,dom,yerr=se,fmt="o",color="#c0392b",capsize=3,label="saturated diff-of-medians +/- bootstrap SE")
ax.plot(XC,paired,"^",color="#2471a3",ms=7,label="saturated median paired difference")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(a) Program 1055, saturated lag-1 bracket by brightness",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3)
# (b) date split: saturated DOM by block
ax=axes[0,1]
for block,col,mk in (("oct","#1e8449","o"),("nov","#6c3483","s")):
    ds=[]; es=[]
    for b in BINS:
        r=S["bracket_by_block"].get(f"{block}|True|{b}",{})
        if r.get("n",0)<10: ds.append(np.nan); es.append(0); continue
        ds.append(r.get("diff_of_medians",np.nan)); es.append(r.get("se_dom",np.nan) if np.isfinite(r.get("se_dom",np.nan)) else 0)
    ax.errorbar(XC,ds,yerr=es,fmt=mk+"-",color=col,capsize=3,label=f"{block} block")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 diff-of-medians (nJy)")
ax.set_title("(b) Date split: saturated lag-1 bracket by block",fontsize=10)
ax.legend(fontsize=8); ax.grid(alpha=.3)
# (c) decay DOM by lag
ax=axes[1,0]
for lab,col,mk in (("decay_sat1619","#c0392b","o-"),("decay_alllt17","#2471a3","s-")):
    dd=S.get(lab,{})
    xs=[1,2,3]; ys=[dd.get(f"lag{l}",{}).get("diff_of_medians",np.nan) for l in xs]
    es=[dd.get(f"lag{l}",{}).get("se_dom",np.nan) if np.isfinite(dd.get(f"lag{l}",{}).get("se_dom",np.nan)) else 0 for l in xs]
    ax.errorbar(xs,ys,yerr=es,fmt=mk,color=col,capsize=3,ms=6,label=lab.replace("decay_",""))
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("lag (exposures; 82-136 s steps)"); ax.set_ylabel("diff-of-medians (nJy)")
ax.set_title("(c) Decay: diff-of-medians by lag",fontsize=10)
ax.set_xticks([1,2,3]); ax.legend(fontsize=8); ax.grid(alpha=.3)
# (d) per-detector DOM saturated AB<19
ax=axes[1,1]
dets=list(range(1,19)); vals=[]; errs=[]
for det in dets:
    r=S["per_detector"].get(str(det),{}).get("sat19",{})
    if r.get("n",0)<10: vals.append(np.nan); errs.append(0); continue
    vals.append(r.get("diff_of_medians",np.nan)); errs.append(r.get("se_dom",np.nan) if np.isfinite(r.get("se_dom",np.nan)) else 0)
ax.errorbar(dets,vals,yerr=errs,fmt="o",color="#1a5276",capsize=3,ms=5)
ax.axhline(0,color="k",lw=0.8); ax.set_ylabel("lag-1 diff-of-medians (nJy)")
ax.set_xlabel("detector (wfi number)"); ax.set_xticks(dets); ax.tick_params(labelsize=7)
ax.set_title("(d) Per-detector bracket, saturated AB<19",fontsize=10)
ax.grid(alpha=.3,axis="y")
fig.tight_layout()
fig.savefig(AFIG+"persistence_m13.png",dpi=110)
print("fig1 bytes",os.path.getsize(AFIG+"persistence_m13.png"))
# ---- stamps figure (strongest paired-difference saturated targets, lag1) ----
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str,"succ_exp":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
D=M.merge(T,on=["target_row","prog","filt","det"],suffixes=("","_t"))
_sh=D[D["shift"]!="centre"].groupby(["target_row","lag"]).flux02.mean()
D=D.join(_sh.rename("shiftmean"),on=["target_row","lag"]); D["flux_corr"]=D.flux02-D.shiftmean
lag1=D[(D.lag==1)&(D["shift"]=="centre")&(D["sample"]=="A")&D.sat&(D.ndq==0)&(~D.contam1.astype(bool))&(D.pred_aper02/D.kron>0.1)&(D.ab>=15)&(D.ab<18)].copy()
lag1=lag1.sort_values("flux_corr",ascending=False)
chosen=lag1.drop_duplicates("pred_id").head(6)
print("stamp targets",chosen.target_row.tolist(),chosen.flux_corr.round(0).tolist(),flush=True)
def stamp(exp,det,x,y):
    arr,meta=read_cal(f"roman/public/1055/L2/{exp}_wfi{det:02d}_f146_cal.asdf",names=("data",),nchunk=3)
    data=arr["data"].astype(float)*float(meta["njy_per_pix"]); del arr
    ix,iy=int(round(x)),int(round(y))
    return data[iy-12:iy+13,ix-12:ix+13]
P=pd.read_csv(W+"pairs.csv",dtype={"pred_exp":str,"succ1_exp":str,"succ2_exp":str,"succ3_exp":str}).set_index("pred_id")
fig,axes=plt.subplots(len(chosen),4,figsize=(10,2.2*len(chosen)))
if len(chosen)==1: axes=[axes]
for i,r in enumerate(chosen.itertuples()):
    q=P.loc[r.pred_id]
    items=[("pred",str(q.pred_exp)),("lag1 centre",str(q.succ1_exp)),("lag1 shifted+37,-29",str(q.succ1_exp)),("lag2 centre",str(q.succ2_exp))]
    coords=[(r.x,r.y),(r.x,r.y),(r.x+37,r.y-29),(r.x,r.y)]
    stamps=[stamp(exp,int(r.det),cx,cy) for (lab,exp),(cx,cy) in zip(items,coords)]
    for j,(st,(lab,exp)) in enumerate(zip(stamps,items)):
        ax=axes[i,j]; ax.imshow(st,cmap="inferno",vmin=np.nanpercentile(st,5),vmax=np.nanpercentile(st,99.5),origin="lower")
        ax.plot([12],[12],marker="+",color="cyan",ms=9,mew=1.5)
        ax.set_title(lab,fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        if j==0: ax.set_ylabel(f"{r.pred_id} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat",fontsize=7)
    axes[i,1].set_xlabel(f"paired diff={r.flux_corr:.0f} nJy (centre {r.flux02:.0f})",fontsize=7)
fig.tight_layout()
fig.savefig(AFIG+"latent_stamps.png",dpi=100)
print("fig2 bytes",os.path.getsize(AFIG+"latent_stamps.png"))
