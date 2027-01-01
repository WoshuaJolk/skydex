import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Figures for muse_lmcebsat from 01_measure outputs.
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT="the project root"; W=f"{ROOT}/work/muse_lmcebsat"; FIG=f"{W}/fig"; os.makedirs(FIG,exist_ok=True)
u=pd.read_csv(f"{W}/matched_ECL_all.csv"); st=pd.read_csv(f"{W}/tier_stats.csv"); bn=pd.read_csv(f"{W}/binned.csv")
def get(tier,pred,obs):
    s=st[(st["sample"]=="ECL_all")&(st.tier==tier)&(st.pred==pred)&(st.obs==obs)]
    return s.iloc[0].to_dict() if len(s) else {}
sat=u[u.tier=="SAT"]; uns=u[u.tier=="UNSAT"]
ss=get("SAT","pred_exp","dD21_psf"); uu=get("UNSAT","pred_exp","dD21_psf")
ss_k=float(ss.get("k_origin",float("nan"))); uu_k=float(uu.get("k_origin",float("nan")))
fig,ax=plt.subplots(figsize=(6.4,4.6),dpi=110)
ax.scatter(uns.pred_exp,uns.dD21,s=26,color="#7f7f7f",alpha=0.55,label=f"UNSAT control (n={len(uns)})",edgecolors="white",linewidths=0.4,zorder=2)
ax.scatter(sat.pred_exp,sat.dD21,s=58,color="#1f77b4",alpha=0.9,label=f"SAT saturated primary (n={len(sat)})",edgecolors="white",linewidths=0.5,zorder=3)
x=np.array([-0.5,0.5]); ax.plot(x,x,"--",color="gray",lw=1,label="1:1 (I-band model scale)")
if np.isfinite(ss.get("k_origin",np.nan)): ax.plot(x,ss["k_origin"]*x,"-",color="#1f77b4",lw=1.8,label="SAT fit k=%.2f" % ss_k)
if np.isfinite(uu.get("k_origin",np.nan)): ax.plot(x,uu["k_origin"]*x,"-",color="#444444",lw=1.2,label="UNSAT fit k=%.2f" % uu_k)
ax.axhline(0,color="gray",lw=0.7); ax.axvline(0,color="gray",lw=0.7)
ax.set_xlabel("Predicted Dmag B-A (OGLE EB ephemeris, frozen eclipse model, I scale)")
ax.set_ylabel("Observed Dmag B-A (F146 PSF, field-offset corrected)")
ax.set_title("Known LMC eclipsing binaries in 1018: obs vs pred",fontsize=11)
txt=("SAT n=%d: k=%.3f+/-%.3f, r=%.3f\nUNSAT n=%d: k=%.3f+/-%.3f, r=%.3f\nRMS resid SAT %.3f / UNSAT %.3f mag; field MAD 0.011-0.027" % (int(ss.get("n",0)), ss_k, float(ss.get("k_bootse",float("nan"))), float(ss.get("pearson_r",float("nan"))), int(uu.get("n",0)), uu_k, float(uu.get("k_bootse",float("nan"))), float(uu.get("pearson_r",float("nan"))), float(ss.get("rms_resid",float("nan"))), float(uu.get("rms_resid",float("nan")))))
ax.text(0.98,0.03,txt,transform=ax.transAxes,fontsize=7.5,ha="right",va="bottom",bbox=dict(boxstyle="round",fc="white",ec="gray",alpha=0.9))
fig.tight_layout(); f1=f"{FIG}/obs_vs_pred.png"; fig.savefig(f1); plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(8.8,3.7),dpi=110)
ax=axes[0]; centers={"0-0.05":0.025,"0.05-0.15":0.10,"0.15-0.3":0.225,"0.3-0.5":0.40,"0.5-inf":0.55}
for tier,col,lab in [("SAT","#1f77b4",f"SAT primary (n={len(sat)})"),("UNSAT","#7f7f7f",f"UNSAT control (n={len(uns)})")]:
    b=bn[(bn["sample"]=="ECL_all")&(bn.tier==tier)&(bn.kind=="abs_pred_exp")]
    xs=np.array([centers[v] for v in b.bin]); ys=b.med_abs_dD21.values
    ax.plot(xs,ys,"o-",color=col,lw=1.6,ms=6,label=lab)
    for xi,yi,ni in zip(xs,ys,b.n.values): ax.annotate(f"n={int(ni)}",(xi,yi),fontsize=7,color=col,xytext=(2,5),textcoords="offset points")
ax.axhspan(0.008,0.020,color="orange",alpha=0.25,label="field |D21| scale (~MAD 0.011-0.027)")
ax.set_xlabel("Frozen |predicted Dmag| bin centre (I scale)"); ax.set_ylabel("median |observed D21| (mag)")
ax.set_title("Binned amplitude vs prediction"); ax.legend(fontsize=7.5)
ax2=axes[1]
labels=["pred_exp_x05","pred_exp","pred_exp_x2","pred_med"]; labs={"pred_exp_x05":"width x0.5","pred_exp":"primary width","pred_exp_x2":"width x2","pred_med":"median-MJD"}
for tier,col,mk in [("SAT","#1f77b4","o"),("UNSAT","#444444","s")]:
    ks=[]; es=[]
    for pn in labels:
        g=get(tier,pn,"dD21_psf"); ks.append(g.get("k_origin",np.nan)); es.append(g.get("k_bootse",np.nan))
    ax2.errorbar(np.arange(len(labels)),ks,yerr=es,color=col,marker=mk,lw=1.6,ms=6,capsize=3,label=tier)
ax2.set_xticks(range(len(labels))); ax2.set_xticklabels([labs[v] for v in labels],fontsize=8,rotation=12)
ax2.axhline(1.0,color="gray",ls="--",lw=1,label="k=1"); ax2.axhline(0,color="gray",lw=0.7)
ax2.set_ylabel("slope k (through origin)"); ax2.set_title("Frozen width / estimator sensitivity"); ax2.legend(fontsize=7.5)
fig.tight_layout(); f2=f"{FIG}/binned_controls.png"; fig.savefig(f2); plt.close(fig)
from PIL import Image
for f in [f1,f2]:
    im=np.asarray(Image.open(f)); print(f, im.shape, "bytes", os.path.getsize(f), "pixel_std", float(im.std()))
print("DONE figs")
