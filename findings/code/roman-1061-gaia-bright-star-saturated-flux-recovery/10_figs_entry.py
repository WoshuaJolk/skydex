import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
W="work/muse_1061brightflux"; RES=f"{W}/results"; SK=f"{W}/../skydex/muse_1061brightflux"
ENTRY_ID="roman-1061-gaia-bright-star-saturated-flux-recovery"
SKD=os.path.join("skydex/muse_1061brightflux",ENTRY_ID)
os.makedirs(SKD,exist_ok=True)
R=pd.read_csv(f"{RES}/l2_with_ratios.csv",dtype={"source_id":str})
law=json.load(open(f"{RES}/law_fits.json"))
def save(fig,name):
    fig.tight_layout(); fig.savefig(os.path.join(SKD,name),dpi=95); plt.close(fig)
    p=os.path.join(SKD,name)
    if os.path.getsize(p)>140000:
        from PIL import Image
        im=Image.open(p).convert("RGB"); im.save(p,format="JPEG",quality=72,optimize=True)
    print("fig",name,os.path.getsize(p),flush=True)
# Fig1 growth curves median per filter (B saturated)
fig,ax=plt.subplots(figsize=(7,4.5))
RADII=[2,4,7.3298,12,20,30,45,65,85]
for filt in ("F062","F106","F146","F158","F213"):
    sub=R[(R.filt==filt)&(R["sample"]=="B")&(R.tag=="rep")&(R.saturated)]
    if len(sub)<3: continue
    med=[np.nanmedian(sub[f"F_r{r:g}"].values/sub.fluxpred.values) for r in RADII]
    ax.plot(RADII,med,"o-",label=f"{filt} (n={len(sub)})")
ax.axhline(1,color="k",lw=0.8); ax.set_xscale("log"); ax.set_xlabel("aperture radius (px)"); ax.set_ylabel("median F(r)/F_Gaia-pred")
ax.set_title("1061 saturated growth curves (B stars, per filter)"); ax.legend(fontsize=8); ax.grid(alpha=0.3)
save(fig,"fig1_growth.png")
# Fig2 R_rec vs magpred per filter with law
fig,axes=plt.subplots(2,3,figsize=(10,6),sharex=True,sharey=True)
for ax,filt in zip(axes.ravel(),("F062","F106","F146","F158","F213",None)):
    if filt is None:
        ax.axis("off"); continue
    sub=R[(R.filt==filt)&(R["sample"].isin(["B","M"]))&(R.tag=="rep")&(~R.AP_LIM)]
    s1=sub[sub.saturated]; s0=sub[~sub.saturated]
    ax.scatter(s0.magpred,s0.R_rec,s=18,label="unsaturated",alpha=0.7)
    ax.scatter(s1.magpred,s1.R_rec,s=22,label="saturated (DQ)",alpha=0.85)
    if filt in law and "p" in law[filt]:
        xx=np.linspace(sub.magpred.min(),sub.magpred.max(),50)
        dm=law[filt]["p"]+law[filt]["q"]*(xx-law[filt]["med_magpred"])
        ax.plot(xx,10**(-dm/2.5),"k-",lw=1.2,label="law fit")
    ax.axhline(1,color="gray",lw=0.8); ax.set_yscale("log"); ax.set_ylim(0.05,5); ax.set_title(filt); ax.grid(alpha=0.3); ax.legend(fontsize=7)
axes[0,0].set_ylabel("F_rec / F_pred"); axes[1,0].set_ylabel("F_rec / F_pred")
for ax in axes[1,:3]: ax.set_xlabel("Gaia-predicted Roman mag")
fig.suptitle("Saturated-flux recovery vs predicted magnitude (1061, per filter)")
save(fig,"fig2_recovery_law.png")
# Fig3 dm resid vs magpred
fig,ax=plt.subplots(figsize=(7,4.5))
for filt in ("F062","F106","F146","F158","F213"):
    sub=R[(R.filt==filt)&(R["sample"].isin(["B","M"]))&(R.tag=="rep")&np.isfinite(R.dm_resid)]
    if len(sub): ax.scatter(sub.magpred,sub.dm_resid,s=16,label=filt,alpha=0.8)
ax.axhline(0,color="k",lw=0.8)
for filt,L in law.items():
    if "robust_sigma" in L: ax.axhline(4*L["robust_sigma"],color="gray",ls="--",lw=0.7)
ax.set_xlabel("Gaia-predicted Roman mag"); ax.set_ylabel("dm residual (mag)"); ax.set_title("Residuals from per-filter recovery law"); ax.legend(fontsize=8); ax.grid(alpha=0.3)
save(fig,"fig3_dm_resid.png")
# Fig4 per-detector splits (median dm_resid)
try:
    D=pd.read_csv(f"{RES}/per_detector.csv")
    fig,axes=plt.subplots(2,3,figsize=(10,5),sharey=True)
    for ax,filt in zip(axes.ravel(),("F062","F106","F146","F158","F213",None)):
        if filt is None: ax.axis("off"); continue
        s=D[D.filt==filt]
        ax.bar(s.det.astype(str),s.med_dm_resid)
        ax.axhline(0,color="k",lw=0.8); ax.set_title(f"{filt} median dm resid"); ax.tick_params(labelsize=6)
    fig.suptitle("Per-detector median law residuals (B+M)")
    save(fig,"fig4_per_detector.png")
except Exception as e:
    print("fig4 skip",e)
# Fig5 stamps: brightest B F158; UNKNOWN candidate 4735807210323698048 in F062 (faint) and F146 (saturated)
sel=[]
b158=R[(R["sample"]=="B")&(R.filt=="F158")&(R.tag=="rep")]
if len(b158): sel.append(("brightest B F158",b158.sort_values("fluxpred",ascending=False).iloc[0]))
cand=R[(R.source_id=="4735807210323698048")&(R.tag=="rep")]
for f in ("F062","F146"):
    s=cand[cand.filt==f]
    if len(s): sel.append((f"UNKNOWN cand. {f}",s.iloc[0]))
fig,axes=plt.subplots(1,len(sel),figsize=(3.6*len(sel),3.6))
if len(sel)==1: axes=[axes]
for ax,(lab,r) in zip(axes,sel):
    fn=os.path.join(W,"stamps",f"{r.source_id}_{r.filt}_rep.npz")
    if os.path.exists(fn):
        z=np.load(fn); data=z["data"].astype(float); px=float(z["px"]); py=float(z["py"])
        v=np.nanpercentile(data,[2,99.5])
        ax.imshow(data,vmin=v[0],vmax=v[1],origin="lower",cmap="inferno")
        ax.plot(px,py,"cyan",marker="+",ms=12)
        ax.set_title(f"{lab}\n{r.filt} src {r.source_id}\nG={r.G:.2f} Rrec={r.R_rec:.2f}",fontsize=8)
    else:
        ax.set_title(lab+" (no stamp)"); ax.axis("off")
save(fig,"fig5_stamps.png")
print("figs done")
