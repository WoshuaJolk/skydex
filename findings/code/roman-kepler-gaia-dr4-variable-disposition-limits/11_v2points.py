import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
U=pd.read_csv(os.path.join(OUT,"unexplained_verified110.csv"),dtype={"source_id":str})
P=pd.read_parquet(os.path.join(OUT,"v1_points_good.parquet"))
off=pd.read_csv(os.path.join(OUT,"ensemble_offsets_ie_bothblock.csv"),index_col=0)["offset_mag"]
P["mag_corr"]=P.mag-P.ie.map(off).fillna(0.0); P["blk"]=(P.tR>2026.81).astype(int)
# need idx for U: from v1_results
R=pd.read_csv(os.path.join(OUT,"v1_results.csv"),dtype={"source_id":str})
m=R[R.source_id.isin(set(U.source_id))][["source_id","idx"]]
U=U.merge(m,on="source_id",how="left")
print(f"U with idx: {U.idx.notna().sum()}/{len(U)}")
rows=[]
for _,r in U.sort_values("v1_blockdiff_sig",ascending=False).head(12).iterrows():
    d=P[P.idx==r.idx].sort_values("tR")
    print(f"\n{r.source_id} idx={int(r.idx) if np.isfinite(r.idx) else None} G={r.phot_g_mean_mag:.2f} roman_mag={r.roman_mag:.2f} blockdiff={r.v1_blockdiff_mag:.3f} sig={r.v1_blockdiff_sig:.1f} period_src={r.period_src}")
    if len(d): print(d[["ie","det","mag","mag_corr","snr","sharp","ext","x","y","blk"]].round(3).to_string(index=False))
    else: print(" no good points")
# extreme-ie sharing across all 110: for each object, ie of min-mag and max-mag corrected points
from collections import Counter
cmin=Counter(); cmax=Counter(); dets=Counter()
for _,r in U.iterrows():
    d=P[P.idx==r.idx]
    if len(d)>=2:
        cmin[int(d.loc[d.mag_corr.idxmin(),"ie"])]+=1; cmax[int(d.loc[d.mag_corr.idxmax(),"ie"])]+=1; dets[int(d.loc[d.mag_corr.idxmax(),"det"])]+=1
print("\nmost common ie of brightest point:",cmin.most_common(10))
print("most common ie of faintest point:",cmax.most_common(10))
print("det of faintest point:",dets.most_common(10))
print("DONE")
