import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
cols=["source_id","tier","verdict","roman_tier","roman_ext","roman_mag","roman_n_good","v1_n_good","v1_blockdiff_mag","dec_prop"]
D=pd.read_csv(os.path.join(OUT,"disposition.csv"),dtype={"source_id":str},usecols=cols,low_memory=False)
for lab,m in [("all primary",D.tier=="primary_pm"),("headline V2",D.roman_tier=="V2_VERIFIED"),("V2 primary",D.verdict.isin(["VERIFIED_VAR","UNEXPLAINED_VERIFIED_VAR"]))]:
    d=D[m]; print(f"{lab}: n={len(d)} ext_frac={np.mean(d.roman_ext.values==True):.3f} mag<17 frac={np.mean(d.roman_mag.values<17):.3f} v1_n_good median={np.nanmedian(d.v1_n_good.values) if 'v1_n_good' in d else np.nan}")
V=D[D.verdict.isin(["VERIFIED_VAR","UNEXPLAINED_VERIFIED_VAR"])]
print("V2 dec percentiles:",np.percentile(V.dec_prop.values,[0,25,50,75,100]).round(2))
print("V2 v1_n_good counts:"); print(pd.Series(V.v1_n_good.values).value_counts().head(8).to_string())
print("V2 with ext==False:",int((V.roman_ext.values==False).sum())," of ",len(V))
print("V2 ext==False list (source_id, verdict, mag, blockdiff):")
print(V[V.roman_ext==False][["source_id","verdict","roman_mag","v1_blockdiff_mag","v1_n_good"]].to_string(index=False))
# shifted control V2 count from v1_results
R=pd.read_csv(os.path.join(OUT,"v1_results.csv"),dtype={"source_id":str})
print(f"shift_V2 (headline emp) count={int(R.shift_V2.sum())} of {len(R)} targets with shift idx finite={int(np.isfinite(R.shift_idx).sum())}")
print("DONE")
