import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4")
v=pd.read_csv(os.path.join(W,"verdicts_all.csv"),dtype={"source_id":str})
summ=json.load(open(os.path.join(W,"verdict_summary.json")))
med=summ["ensemble_GminusF213_median"]
FIG=os.path.join(W,"figs"); os.makedirs(FIG,exist_ok=True)
A=v[v.tier=="A"]
# fig1 obs vs pred
fig,ax=plt.subplots(figsize=(7.2,5.2))
lims=[-0.2,0.8]
ax.plot(lims,lims,"k--",lw=1,label="1:1 (single-star lens prediction)")
sub=A.dropna(subset=["obs_F213_E3E5","pred_F213_E3E5"])
for lab,sel,col,mk in [("consistent / no DR4 flag",sub[~sub.lens_inconsistent],"tab:blue","o"),
                       ("ROMAN_LENS_INCONSISTENT",sub[sub.lens_inconsistent],"red","X")]:
    if len(sel): ax.scatter(sel.pred_F213_E3E5,sel.obs_F213_E3E5,marker=mk,c=col,s=70,label="%s (n=%d)"%(lab,len(sel)),edgecolors="k",linewidths=0.4)
for _,r in sub.iterrows():
    ax.annotate(str(int(r.group)),(r.pred_F213_E3E5,r.obs_F213_E3E5),fontsize=7,xytext=(3,3),textcoords="offset points")
ax.set_xlim(lims); ax.set_ylim(-0.25,0.85)
ax.set_xlabel("Predicted F213 E3->E5 dm (mag), bulge2 known_recovery")
ax.set_ylabel("Observed F213 E3->E5 dm (mag)")
ax.set_title("Tier A: Roman observed vs predicted dm\n(%d/%d Tier A groups have both; rest in table)"%(len(sub),len(A)))
ax.legend(fontsize=8); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig_obs_vs_pred.png"),dpi=115); plt.close(fig)
# fig2 verdict bars (TierA) + G vs F213
fig,axes=plt.subplots(1,2,figsize=(10.5,4.6))
vc=A.verdict.value_counts()
order=["CONSISTENT_SINGLE","ANOMALY_CANDIDATE","ANOMALY_CANDIDATE_CROWDED","NO-DR4-COUNTERPART","AMBIGUOUS-DR4","NO-ROMAN-SOURCE"]
vals=[int(vc.get(o,0)) for o in order]
axes[0].barh(range(len(order)),vals,color=["tab:blue","red","darkred","gray","orange","gray"])
axes[0].set_yticks(range(len(order))); axes[0].set_yticklabels(order,fontsize=8)
axes[0].set_xlabel("Tier A groups (n=%d)"%len(A)); axes[0].invert_yaxis()
for i,x in enumerate(vals): axes[0].text(x+0.2,i,str(x),va="center",fontsize=9)
axes[0].set_title("Tier A verdicts"); axes[0].grid(alpha=0.3,axis="x")
p=v[(v.source_id!="")].dropna(subset=["G","ref_F213"])
anom=p[p.verdict.str.startswith("ANOMALY")]
norm=p[~p.verdict.str.startswith("ANOMALY")]
axes[1].scatter(norm.ref_F213,norm.G,s=14,c="tab:blue",label="primary, no anomaly (n=%d)"%len(norm),alpha=0.8)
if len(anom): axes[1].scatter(anom.ref_F213,anom.G,s=70,c="red",marker="X",label="ANOMALY* (n=%d)"%len(anom),edgecolors="k")
xs=np.linspace(p.ref_F213.min()-0.3,p.ref_F213.max()+0.3,10)
axes[1].plot(xs,xs+med,"k--",lw=1,label="G=F213%+.2f (ensemble median)"%med)
axes[1].set_xlabel("Roman ref_F213 (mag)"); axes[1].set_ylabel("Gaia DR4 G (mag)"); axes[1].invert_yaxis(); axes[1].invert_xaxis()
axes[1].set_title("DR4 source vs Roman source brightness"); axes[1].legend(fontsize=8); axes[1].grid(alpha=0.3)
fig.tight_layout(); fig.savefig(os.path.join(FIG,"fig_verdicts_GF213.png"),dpi=115); plt.close(fig)
print("figs done",os.listdir(FIG))
for f in sorted(os.listdir(FIG)): print(f,os.path.getsize(os.path.join(FIG,f)))
