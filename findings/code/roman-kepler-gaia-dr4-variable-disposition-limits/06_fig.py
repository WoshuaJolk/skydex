import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results"); FIG=os.path.join(ROOT,"work/muse_kepvar4/fig"); os.makedirs(FIG,exist_ok=True)
cols=["tier","unexplained","ra_prop","dec_prop","sep_prop","v1_chi2dof","v1_range_mag","roman_tier"]
D=pd.read_csv(os.path.join(OUT,"disposition.csv"),dtype={"source_id":str},usecols=cols,low_memory=False)
rng=np.random.default_rng(20261213)
fig,ax=plt.subplots(1,3,figsize=(15,4.5))
p=D[D.tier=="primary_pm"]; u=D[D.unexplained]
ps=p.sample(min(20000,len(p)),random_state=1); us=u.sample(min(6000,len(u)),random_state=2) if len(u) else u
ax[0].scatter(ps.ra_prop,ps.dec_prop,s=1,alpha=0.35,label=f"primary n={len(p)} (20k shown)")
if len(us): ax[0].scatter(us.ra_prop,us.dec_prop,s=3,c="red",alpha=0.7,label=f"unexplained n={len(u)} (6k shown)")
ax[0].set_xlabel("RA deg"); ax[0].set_ylabel("Dec deg"); ax[0].legend(markerscale=3,fontsize=8); ax[0].set_title("Kepler tile 1087: DR4 vari primary matches")
ax[1].hist(p.sep_prop.dropna(),bins=np.linspace(0,0.3,31)); ax[1].set_xlabel("separation arcsec"); ax[1].set_ylabel("n"); ax[1].set_title("Primary match separations")
v=D[np.isfinite(D.v1_chi2dof)&np.isfinite(D.v1_range_mag)&(D.v1_range_mag<=2)&(D.v1_chi2dof<=1e4)&(D.v1_chi2dof>0)]
if len(v)>60000: v=v.sample(60000,random_state=3)
ax[2].scatter(v.v1_range_mag,v.v1_chi2dof,s=2,alpha=0.35)
ver=D[D.roman_tier=="V2_VERIFIED"]
if len(ver): ax[2].scatter(ver.v1_range_mag.clip(upper=2),ver.v1_chi2dof.clip(upper=1e4),s=18,c="red",label=f"V2 headline n={len(ver)}")
ax[2].axhline(5,color="k",lw=0.8); ax[2].axvline(0.15,color="k",lw=0.8); ax[2].set_yscale("log")
ax[2].set_xlabel("V1 range mag (clipped at 2)"); ax[2].set_ylabel("chi2/dof"); ax[2].legend(fontsize=8); ax[2].set_title("Roman V1 test, per-ie corrected (1087)")
fig.tight_layout(); fig.savefig(os.path.join(FIG,"kepvar4.png"),dpi=60)
print("fig saved",os.path.getsize(os.path.join(FIG,"kepvar4.png")))
from PIL import Image; im=np.asarray(Image.open(os.path.join(FIG,"kepvar4.png")).convert("L")); print("fig pixel std",float(im.std()),"mean",float(im.mean()))
