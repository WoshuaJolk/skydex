import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"; AFIG=ROOT+"/skydex/muse_1061persistence/assets/"
os.makedirs(AFIG,exist_ok=True)
S=json.load(open(W+"summary_bracket.json"))
fig,axes=plt.subplots(2,2,figsize=(9,7))
ax=axes[0,0]
bins=["<15","15-16","16-17","17-18","18-19"]; xc=[14.5,15.5,16.5,17.5,18.5]
dom=[];se=[];paired=[];centre=[]
for b in bins:
    r=S["bracket"].get(f"A|True|{b}",{})
    dom.append(r.get("diff_of_medians",np.nan)); se.append(r.get("se_dom",np.nan) if r.get("se_dom") is not None else np.nan); paired.append(r.get("paired_diff_med",np.nan)); centre.append(r.get("centre_med",np.nan))
ax.errorbar(xc,dom,yerr=se,fmt="o",color="#c0392b",capsize=3,label="diff-of-medians +/- bootstrap SE")
ax.plot(xc,paired,"^",color="#2471a3",ms=7,label="median paired difference")
ax.plot(xc,centre,"s-",color="#7f8c8d",ms=4,label="raw centre median")
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("predecessor AB (kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
ax.set_title("(a) Sample A saturated bracket by brightness (same filter)",fontsize=10)
ax.legend(fontsize=7); ax.grid(alpha=.3)
ax=axes[0,1]
trans=S.get("per_transition_B",{})
labs=[]; vals=[]; errs=[]; pair=[]
for k in sorted(trans.keys()):
    e=trans[k].get("satlt19",{}); labs.append(trans[k].get("transition",k)); vals.append(e.get("diff_of_medians",np.nan)); errs.append(e.get("se_dom",np.nan) or np.nan); pair.append(e.get("paired_diff_med",np.nan))
x=np.arange(len(labs))
ax.errorbar(x,vals,yerr=errs,fmt="o",color="#6c3483",capsize=3,label="cross-filter diff-of-medians +/- SE")
ax.plot(x,pair,"^",color="#2471a3",ms=7,label="median paired difference")
ax.axhline(0,color="k",lw=0.8); ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=8,rotation=20)
ax.set_ylabel("lag-1 flux (nJy)"); ax.set_xlabel("Sample B transition (predecessor -> successor filter)")
ax.set_title("(b) Sample B cross-filter lag-1 bracket, saturated AB<19",fontsize=10); ax.legend(fontsize=7); ax.grid(alpha=.3,axis="y")
ax=axes[1,0]
dets=[f"{i:02d}" for i in range(1,19)]; vals=[];errs=[];ns=[]
pdA=S.get("per_detector",{}).get("A_satlt19",{})
for d in dets:
    r=pdA.get(str(int(d)),{})
    vals.append(r.get("diff_of_medians",np.nan)); errs.append(r.get("se_dom",np.nan) if r.get("se_dom") is not None else 0); ns.append(r.get("n",0))
x=np.arange(len(dets))
ax.errorbar(x,vals,yerr=errs,fmt="o",color="#1e8449",capsize=2,ms=5)
ax.axhline(0,color="k",lw=0.8); ax.set_ylabel("diff-of-medians (nJy)"); ax.set_xticks(x); ax.set_xticklabels(dets,fontsize=7)
ax.set_xlabel("detector (wfi)"); ax.set_title("(c) Sample A per-detector bracket, saturated AB<19",fontsize=10); ax.grid(alpha=.3,axis="y")
ax=axes[1,1]
for lab,col in [("A","#c0392b"),("B","#2471a3")]:
    dec=S.get("decay",{}).get(f"{lab}_satABlt19",{})
    lags=[1,2,3]; vals=[dec.get(f"lag{l}_DOM",np.nan) for l in lags]
    ax.plot(lags,vals,"o-",color=col,lw=1.5,ms=6,label=f"Sample {lab}")
    for xx,yy in zip(lags,vals):
        if np.isfinite(yy): ax.annotate(f"{yy:.0f}",(xx,yy),textcoords="offset points",xytext=(0,8),ha="center",fontsize=8)
ax.axhline(0,color="k",lw=0.8)
ax.set_xlabel("lag (exposures)"); ax.set_ylabel("centre median minus lag-1 shift median (nJy)")
ax.set_title("(d) Saturated AB<19 centre DOM by lag, separated rows",fontsize=10); ax.grid(alpha=.3); ax.set_xticks([1,2,3]); ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(AFIG+"persistence_1061.png",dpi=100)
print("fig1 bytes",os.path.getsize(AFIG+"persistence_1061.png"))
# stamps
M=pd.read_csv(W+"measurements.csv",dtype={"prog":str})
T=pd.read_csv(W+"targets.csv",dtype={"prog":str}); T["target_row"]=np.arange(len(T))
Td=T.drop(columns=["filt"],errors="ignore")
D=M.merge(Td,on=["target_row","prog"],suffixes=("","_t"))
_sh=D[(D.lag==1)&(D["shift"]!="centre")].groupby("target_row").flux02.mean()
D=D.join(_sh.rename("shiftmean"),on="target_row"); D["flux_corr"]=D.flux02-D.shiftmean
lag1=D[(D.lag==1)&(D["shift"]=="centre")&D.sat&(D.ndq==0)&(~D.contam1.astype(bool))&(D.shift1_arcsec>60)].copy()
lag1=lag1.sort_values("flux_corr",ascending=False)
JJ=pd.read_csv(W+"lag1_paired.csv")
lag1=lag1.merge(JJ[["dc","da","db","symclean"]].rename_axis("target_row").reset_index(),on="target_row",how="left")
lag1=lag1[lag1.symclean&(lag1.dc>12)&(lag1.da>12)&(lag1.db>12)]
lag1=lag1.sort_values("flux_corr",ascending=False)
band=lag1[(lag1.flux_corr>=20)&(lag1.flux_corr<=250)].copy()
band["near100"]=(band.flux_corr-100).abs()
chosen_parts=[]
for sample in ("A","B"):
    bs=band[band["sample"]==sample].sort_values("near100")
    pick=bs.drop_duplicates("quad_id").head(3)
    if len(pick)<3:
        rest=lag1[(lag1["sample"]==sample)&(~lag1.target_row.isin(pick.target_row))].sort_values("flux_corr",ascending=False)
        pick=pd.concat([pick,rest.drop_duplicates("quad_id").head(3-len(pick))])
    chosen_parts.append(pick)
chosen=pd.concat(chosen_parts) if chosen_parts else lag1.head(0)
print("stamp targets",chosen.target_row.tolist(),chosen.flux_corr.round(0).tolist())
def stamp(prog,exp,filtU,det,x,y):
    filt=str(filtU).lower()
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
    items=[(f"pred {q.pred_filt} "+str(q.pred_exp)[-9:],str(q.pred_exp),str(q.pred_filt)),(f"lag1 centre {q.succ1_filt}",str(q.succ1_exp),str(q.succ1_filt)),(f"lag1 shifted {q.succ1_filt}",str(q.succ1_exp),str(q.succ1_filt)),(f"lag2 centre {q.succ2_filt}",str(q.succ2_exp),str(q.succ2_filt))]
    coords=[(r.x,r.y),(r.x,r.y),(r.x+37,r.y-29),(r.x,r.y)]
    for j,((lab,exp,fu),(cx,cy)) in enumerate(zip(items,coords)):
        st=stamp(str(r.prog),exp,fu,int(r.det),cx,cy)
        ax=axes[i,j]; ax.imshow(st,cmap="inferno",vmin=np.nanpercentile(st,5),vmax=np.nanpercentile(st,99.5),origin="lower")
        ax.plot([12],[12],marker="+",color="cyan",ms=9,mew=1.5)
        ax.set_title(lab,fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        if j==0: ax.set_ylabel(f"{r.quad_id} {q.pred_filt}->{q.succ1_filt} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat",fontsize=7)
    axes[i,1].set_xlabel(f"paired diff={r.flux_corr:.0f} nJy (centre {r.flux02:.0f})",fontsize=7)
fig.tight_layout()
fig.savefig(AFIG+"latent_stamps.png",dpi=82)
print("fig2 bytes",os.path.getsize(AFIG+"latent_stamps.png"))
