import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results"); RAW=os.path.join(ROOT,"work/muse_kepvar4/raw")
# classifier check
cls=pd.read_csv(os.path.join(RAW,"classifier.csv"),dtype={"source_id":str})
print("classifier rows",len(cls)); print(cls.classifier_best_class_name.value_counts(dropna=False).head(20).to_string())
print("prob describe:"); print(cls.classifier_best_class_prob.describe().to_string())
print("prob>=0.9:",int((cls.classifier_best_class_prob>=0.9).sum())," name nonnull:",int(cls.classifier_best_class_name.notna().sum()))
# offsets
P=pd.read_csv(os.path.join(OUT,"v1_points.csv"))
good=np.isfinite(P.mag.values)&(P.snr.values>=5)&(P.sharp.values>=0.3)&(P.sharp.values<=1.3)&(P.mag.values>10)&(P.mag.values<27)
P=P.loc[good].copy(); print("good points",len(P))
med=P.groupby("idx").mag.transform("median"); P["resid"]=P.mag-med
print("\nper-date-block resid median:")
P["block"]=(P.tR>2026.81).astype(int); print(P.groupby("block").resid.agg(["median","count"]).to_string())
print("\nper-ie resid median (first/last 10 by ie):")
g=P.groupby("ie").resid.median(); print(g.head(10).to_string()); print(g.tail(10).to_string()); print(f"ie offset std={g.std():.4f} min={g.min():.4f} max={g.max():.4f} n_ie={len(g)}")
print("\nper (block,det) resid median:")
print(P.groupby(["block","det"]).resid.median().unstack().round(4).to_string())
print("\nper-ie tR range sample:")
print(P.groupby("ie").tR.agg(["min","max","count"]).head(12).to_string())
# corrected scatter check: resid after per-ie subtraction
off=P.groupby("ie").resid.transform("median"); P["resid_c"]=P.resid-off
print(f"\nresid MAD std raw={1.4826*np.median(np.abs(P.resid-np.median(P.resid))):.4f} corrected={1.4826*np.median(np.abs(P.resid_c-np.median(P.resid_c))):.4f}")
P.to_parquet(os.path.join(OUT,"v1_points_good.parquet"))
print("OFFSET CHECK DONE")
