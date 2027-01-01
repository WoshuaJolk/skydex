import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Figures (webp, <=150KB each asserted at staging): colour-mag COSMOS,
# funnel real vs controls, Kepler tier counts by mag, recovery staged bars.
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"
def save(fig,name):
    fig.tight_layout(); fig.savefig(f"{W}/{name}.png",dpi=110); plt.close(fig)
    im=Image.open(f"{W}/{name}.png").convert("RGB"); im.save(f"{W}/{name}.webp",quality=80)
    print(name,os.path.getsize(f"{W}/{name}.webp"),flush=True)
C=pd.read_parquet(f"{W}/loose_cosmos.parquet")
EMU=2.5/np.log(10)
def mag(f): return 31.4-2.5*np.log10(np.where(f>0,f,np.nan))
C["m158"]=mag(C.f158.values); C["c"]=mag(C.f062.values)-C.m158
C["sn158"]=C.f158/C.e158; C["sn062"]=C.f062/C.e062
par=C[(C.sn158>=10)&(C.sn062>=5)&C.m158.between(17.5,25)&(C.nn158>=0.8)]
P=pd.DataFrame()
if os.path.exists(f"{W}/passers_allcols.parquet"): P=pd.read_parquet(f"{W}/passers_allcols.parquet")
fig,ax=plt.subplots(figsize=(7,5))
s=par.sample(min(len(par),20000),random_state=1) if len(par) else par
ax.scatter(s.m158,s.c,s=2,alpha=0.35,label="COSMOS parent (sampled)")
if len(P):
    for t,col in [("EXT","red"),("PT","blue")]:
        g=P[P.tier==t]
        if len(g): ax.scatter(g.m158,g.c,s=14,c=col,label=f"{t} passers ({len(g)})")
ax.axhline(-0.90,color="k",ls="--",lw=1); ax.axhline(0.90,color="gray",ls=":",lw=1)
ax.set_xlabel("F158 mag (AB)"); ax.set_ylabel("F062-F158"); ax.set_title("COSMOS 1049: colour-magnitude, frozen box -0.90 (dashed)")
ax.set_ylim(-3,3); ax.legend(fontsize=8); save(fig,"colour_mag")
CT=pd.read_csv(f"{W}/control_counts_cosmos.csv")
fig,ax=plt.subplots(figsize=(8,5))
ctrls=["real_deduped","real_rows","shift_+0.30","shift_+0.15","shift_-0.15","shift_-0.30","mirror_ge_+0.90"]
x=np.arange(len(ctrls)); w=0.35
for i,t in enumerate(("EXT","PT")):
    vals=[]
    for k in ctrls:
        r=CT[(CT.tier==t)&(CT.control==k)]; vals.append(float(r.n.iloc[0]) if len(r) else 0)
    ax.bar(x+(i-0.5)*w,vals,width=w,label=t)
ax.set_xticks(x,ctrls,rotation=30,ha="right",fontsize=8); ax.set_yscale("log"); ax.set_ylabel("parent rows")
ax.set_title("COSMOS frozen box: real vs shifted/mirror controls (log)"); ax.legend()
save(fig,"funnel_controls")
KT=pd.read_csv(f"{W}/kepler_tier_counts.csv")
fig,ax=plt.subplots(figsize=(7,5))
for t,col in [("K-EXT","red"),("K-PT","blue")]:
    g=KT[(KT.tier==t)&KT.magbin.notna()]
    if len(g): ax.plot(g.magbin,g.n,marker="o",label=t,color=col)
ax.set_yscale("log"); ax.set_xlabel("F146 mag bin (best row)"); ax.set_ylabel("Kepler cells")
ax.set_title("Kepler 1087 morphology tiers per mag bin (no colour in F146-only field)"); ax.legend()
save(fig,"kepler_tiers")
try:
    KS=pd.read_csv(f"{W}/simbad_matched_staged_kepler.csv"); KSS=pd.read_csv(f"{W}/simbad_matched_staged_kepler_shift60.csv")
    fig,ax=plt.subplots(figsize=(7,4.5))
    labels=["PN","HII","Be*","Em*"]
    for nm,D,col in [("real",KS,"darkred"),("shift+60as",KSS,"gray")]:
        vals=[int(D[D.otype==o].matched.sum()) for o in labels]
        ax.bar([f"{a}\n{b}" for a,b in zip(labels,vals)],vals,alpha=0.6,label=nm,color=col)
    ax.set_ylabel("SIMBAD box objects matched <1as to a Kepler cell")
    ax.set_title("Kepler staged SIMBAD recovery (real vs +60as shifted control)"); ax.legend()
    save(fig,"recovery_staged")
except Exception as e:
    print("recovery fig skipped",e,flush=True)
if os.path.exists(f"{W}/pixel_montage.png"):
    im=Image.open(f"{W}/pixel_montage.png").convert("RGB"); im.save(f"{W}/pixel_montage.webp",quality=80)
    print("pixel_montage",os.path.getsize(f"{W}/pixel_montage.webp"),flush=True)
print("DONE06",flush=True)
