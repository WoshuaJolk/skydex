import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_bulgehotpixels")+os.sep
D=pd.read_csv(W+"per_detector.csv"); E=pd.read_csv(W+"per_detexp.csv"); Sf=pd.read_csv(W+"per_subfield.csv")
# Fig1 per detector: empirical static vs DQ hot/warm union vs classic & shifted
fig,ax=plt.subplots(figsize=(9,4.2))
x=np.arange(18); w=0.22
ax.bar(x-1.5*w,D.static_ge3,w,label="empirical static (sharp-seed >=3/6)")
ax.bar(x-0.5*w,D.hw_any,w,label="DQ HOT/WARM any of 6")
ax.bar(x+0.5*w,D.classic_ge3,w,label="classic seed static >=3/6 (no sharp cuts)")
ax.bar(x+1.5*w,D.shifted_static_ge3,w,label="shifted-coincidence control >=3/6")
ax.set_xticks(x); ax.set_xticklabels([f"{int(d):02d}" for d in D.det]); ax.set_xlabel("detector (wfi number)"); ax.set_ylabel("pixels")
ax.set_title("Bulge 1054 static-defect census: per-detector empirical static counts vs controls")
ax.legend(fontsize=7,frameon=False); fig.tight_layout(); fig.savefig(W+"fig_perdetector.png",dpi=140); plt.close(fig)
# Fig2 per subfield stacked sharp clusters
fig,ax=plt.subplots(figsize=(8.5,4.2))
Sf=Sf.sort_values("sf"); x=np.arange(6)
clean=Sf.n_real_clean.values; atstatic=Sf.n_real_at_static.values
ax.bar(x,clean,label="clean (not static, not DQ union)")
ax.bar(x,atstatic,bottom=clean,label="peak at empirical-static pixel")
rest=Sf.n_real_raw.values-clean-atstatic
ax.bar(x,rest,bottom=clean+atstatic,label="excluded by DQ union only")
ax.plot(x,Sf.n_inv_clean.values,"k_",ms=12,label="inverted clean (ticks)")
for i,r in Sf.iterrows():
    ax.text(list(Sf.sf).index(r.sf),r.n_real_raw+ max(Sf.n_real_raw)*0.02,f"{int(r.n_real_raw)}",ha="center",fontsize=8)
ax.set_xticks(x); ax.set_xticklabels([f"sf{int(s)}" for s in Sf.sf])
ax.set_xlabel("subfield (one primary F146 exposure each, 18 detectors pooled)"); ax.set_ylabel("sharp clusters")
ax.set_title("Bulge 1054: sharp clusters per subfield, empirical-static and DQ components")
ax.legend(fontsize=7,frameon=False); fig.tight_layout(); fig.savefig(W+"fig_persubfield.png",dpi=140); plt.close(fig)
print("FIGS DONE",os.path.getsize(W+"fig_perdetector.png"),os.path.getsize(W+"fig_persubfield.png"),flush=True)
