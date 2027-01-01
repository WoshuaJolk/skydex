import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
P=pd.read_parquet(os.path.join(OUT,"v1_points_good.parquet"))
print(P.columns.tolist(), len(P))
P["blk"]=(P.tR>2026.81).astype(int)
print("points per block:",P.blk.value_counts().to_dict())
print("tR quantiles:",P.tR.quantile([0,.25,.5,.75,1]).to_dict())
# per-object block median diff (both-block objects)
bm=P.groupby(["idx","blk"]).mag.median().unstack()
both=bm.dropna(); print(f"both-block objects={len(both)} median block1-block0={np.median(both[1]-both[0]):.4f} mean={np.mean(both[1]-both[0]):.4f}")
print("diff percentiles:",np.percentile(both[1]-both[0],[5,25,50,75,95]).round(3))
# points per both-block object per block
cnt=P.groupby(["idx","blk"]).size().unstack().fillna(0); bc=cnt[(cnt[0]>0)&(cnt[1]>0)]
print("both-block count table (n0,n1) value counts head:"); print(bc.value_counts().head(10).to_string())
# resid (vs all-points obj median) per ie for both-block objects, Oct ie first 15 and Nov ie sample
B=P[P.idx.isin(set(both.index.tolist()))]
g=B.groupby("ie").resid.median(); gb=B.groupby("ie").blk.first()
print("both-block resid per ie: median over Oct ie=",g[gb==0].median()," Nov ie=",g[gb==1].median())
print(g.head(15).round(3).to_string()); print("ie blk head:",gb.head(15).to_dict())
print("counts per ie (both-block):"); print(B.groupby("ie").size().head(15).to_string())
# how many both-block objects per Oct ie, and their resid distribution for ie=2 (offset +0.66 earlier)
for ie0 in [2,3]:
    d=B[B.ie==ie0]; print(f"ie {ie0} n={len(d)} resid median={d.resid.median():.3f} blk={d.blk.iloc[0] if len(d) else None}")
# check: obj median resid column - recompute sanity for one idx with both blocks
ex=both.index[0]; d=P[P.idx==ex]; print(f"example idx {ex}:\n",d[["ie","det","mag","snr","tR","blk","resid"]].to_string(index=False))
