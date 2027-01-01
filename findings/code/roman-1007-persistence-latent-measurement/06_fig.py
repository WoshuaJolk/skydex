import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, time, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep
AFIG=os.path.join(ROOT,"skydex","muse_1007persistence","assets")+os.sep; os.makedirs(AFIG,exist_ok=True)
def load1():
    try: return float(os.getloadavg()[0])
    except Exception: return 0.0
def gate():
    while load1()>=40.0: print("GATE WAIT",load1(),flush=True); time.sleep(15)
    if load1()>=48.0: raise SystemExit("load>=48")
S=json.load(open(W+"summary.json"))
fig,axes=plt.subplots(2,2,figsize=(9,7))
bins=["<15","15-16","16-17","17-18","18-19"]; xc=[14.5,15.5,16.5,17.5,18.5]
for ax,sat,lab in [(axes[0,0],True,"sat"),(axes[0,1],False,"unsat")]:
    dom=[S["bracket"].get(f"A|{sat}|{b}",{}).get("diff_of_medians",np.nan) for b in bins]
    se=[S["bracket"].get(f"A|{sat}|{b}",{}).get("se_dom",np.nan) or np.nan for b in bins]
    paired=[S["bracket"].get(f"A|{sat}|{b}",{}).get("paired_diff_med",np.nan) for b in bins]
    centre=[S["bracket"].get(f"A|{sat}|{b}",{}).get("centre_med",np.nan) for b in bins]
    ax.errorbar(xc,dom,yerr=se,fmt="o",color="#c0392b",capsize=3,label="diff-of-medians +/- boot SE")
    ax.plot(xc,paired,"^",color="#2471a3",ms=7,label="paired-diff median")
    ax.plot(xc,centre,"s-",color="#7f8c8d",ms=4,label="raw centre median")
    ax.axhline(0,color="k",lw=0.8); ax.set_xlabel("predecessor AB(kron) bin centre"); ax.set_ylabel("lag-1 flux (nJy)")
    ax.set_title(f"({chr(97+axes[0].tolist().index(ax))}) "+("Saturated bracket by brightness" if sat else "Unsaturated control bracket"),fontsize=10)
    ax.legend(fontsize=7); ax.grid(alpha=.3)
# map titles cleanly
axes[0,0].set_title("(a) Saturated bracket by brightness (program 1007)",fontsize=10)
axes[0,1].set_title("(b) Unsaturated control bracket (program 1007)",fontsize=10)
# (c) decay pooled sat<15 and sat<19
ax=axes[1,0]
for name,col in [("satABlt15","#c0392b"),("satABlt19","#2471a3")]:
    row=S["decay"].get(name,{})
    xs=[]; ys=[]
    for lag in (1,2,3,4):
        v=row.get(f"lag{lag}",{}).get("minus_lag1shift",np.nan); xs.append(lag); ys.append(v)
    ax.plot(xs,ys,"o-",color=col,lw=1.5,ms=6,label=name)
    for x,y in zip(xs,ys):
        if np.isfinite(y): ax.annotate(f"{y:.0f}",(x,y),textcoords="offset points",xytext=(0,7),ha="center",fontsize=8)
ax.axhline(0,color="k",lw=0.8); ax.set_xlabel("lag = successor-visit repeat 1-4 (elapsed times in tables.txt)"); ax.set_ylabel("centre median - lag1 shift median (nJy)")
ax.set_title("(c) Decay: centre medians by lag vs lag-1 shifted median",fontsize=10); ax.legend(fontsize=8); ax.set_xticks([1,2,3,4]); ax.grid(alpha=.3)
# (d) crowding + subfield splits: symclean vs not, succ_n16 low/high, per-field sat19
ax=axes[1,1]
cr=S.get("crowding_sat19",{})
names=["symclean","not_symclean"]; vals=[]; errs=[]; labs=[]
for n in names:
    r=cr.get(n,{}); vals.append(r.get("diff_of_medians",np.nan)); errs.append(r.get("se_dom",np.nan) or 0); labs.append(n)
x=np.arange(len(labs)); ax.errorbar(x,vals,yerr=errs,fmt="o",color="#1e8449",capsize=3,ms=7)
ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=8); ax.axhline(0,color="k",lw=0.8)
ax.set_ylabel("diff-of-medians, sat AB<19 (nJy)")
ax.set_title("(d) Crowding control: symmetric-clean vs not (sat AB<19)",fontsize=10); ax.grid(alpha=.3,axis="y")
fig.tight_layout(); fig.savefig(AFIG+"persistence_1007.png",dpi=110); plt.close(fig)
print("fig1 bytes",os.path.getsize(AFIG+"persistence_1007.png"),flush=True)
# stamps: strongest paired-diff saturated Sample-A targets, one per seq
gate()
J=pd.read_csv(W+"lag1_paired.csv")
lag1=J[(J["sample"]=="A")&(J.sat)&(J.clean1.astype(bool))].sort_values("diff",ascending=False)
chosen=lag1.drop_duplicates("quad_id").head(6)
seqs=pd.read_csv(W+"seqs.csv",dtype=str).set_index("quad_id")
print("stamp targets",chosen.target_row.tolist(),chosen["diff"].round(0).tolist(),flush=True)
def stamp(exp,filt,det,x,y):
    gate()
    arr,meta=read_cal(f"roman/public/1007/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf",names=("data",),nchunk=3)
    data=arr["data"].astype(float)*float(meta["njy_per_pix"]); del arr
    ix,iy=int(round(x)),int(round(y)); return data[iy-12:iy+13,ix-12:ix+13]
fig,axes=plt.subplots(len(chosen),4,figsize=(10,2.2*max(len(chosen),1)))
if len(chosen)==1: axes=[axes]
for i,r in enumerate(chosen.itertuples()):
    q=seqs.loc[r.quad_id]
    items=[("pred",str(q.pred_exp),str(q.pred_filt),r.cx,r.cy),("lag1 centre",str(q.succ1_exp),str(q.succ_filt),r.cx,r.cy),
           ("lag1 shifted+37,-29",str(q.succ1_exp),str(q.succ_filt),r.cx+37,r.cy-29),("lag2 centre",str(q.succ2_exp),str(q.succ_filt),r.cx,r.cy)]
    for j,(lab,exp,filt,cx,cy) in enumerate(items):
        st=stamp(exp,filt,int(r.det),cx,cy); ax=axes[i,j]
        ax.imshow(st,cmap="inferno",vmin=np.nanpercentile(st,5),vmax=np.nanpercentile(st,99.5),origin="lower")
        ax.plot([12],[12],marker="+",color="cyan",ms=9,mew=1.5); ax.set_title(lab,fontsize=7); ax.set_xticks([]); ax.set_yticks([])
        if j==0: ax.set_ylabel(f"{r.quad_id} wfi{int(r.det):02d}\nAB{r.ab:.1f} sat",fontsize=7)
    axes[i,1].set_xlabel(f"paired diff={r.diff:.0f} nJy (centre {r.centre:.0f})",fontsize=7)
fig.tight_layout(); fig.savefig(AFIG+"latent_stamps.png",dpi=100); plt.close(fig)
print("fig2 bytes",os.path.getsize(AFIG+"latent_stamps.png"))
print("DONE fig")
