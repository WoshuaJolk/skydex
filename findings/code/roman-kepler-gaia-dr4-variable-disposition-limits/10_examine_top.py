import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
cols=["source_id","tier","verdict","unexplained","ra_prop","dec_prop","phot_g_mean_mag","g_bp_rp","classifier_best_class_name","classifier_best_class_prob","period_d","period_src","roman_mag","roman_ext","roman_sharp","roman_n_exp","roman_n_good","roman_snr","roman_tier","v1_n_good","v1_chi2dof","v1_blockdiff_mag","v1_blockdiff_sig","v1_extpair_mag","skydex_hit","in_rrlyrae_table","in_cepheid_table","in_eclipsing_table","in_long_period_table","in_short_timescale_table","in_rotation_table","in_flaring_table","in_yso_table","in_agn_table"]
D=pd.read_csv(os.path.join(OUT,"disposition.csv"),dtype={"source_id":str},usecols=cols,low_memory=False)
U=D[D.verdict=="UNEXPLAINED_VERIFIED_VAR"].copy()
print(f"unexplained verified n={len(U)}")
print("by period_src:"); print(U.period_src.value_counts(dropna=False).to_string())
print("by classifier:"); print(U.classifier_best_class_name.value_counts(dropna=False).head(15).to_string())
print("roman_mag describe:"); print(U.roman_mag.describe().to_string())
print("ext true:",int((U.roman_ext==True).sum())," blockdiff describe:"); print(U.v1_blockdiff_mag.describe().to_string())
U=U.sort_values("v1_blockdiff_sig",ascending=False)
print(U[["source_id","ra_prop","dec_prop","phot_g_mean_mag","roman_mag","classifier_best_class_name","period_d","period_src","v1_n_good","v1_blockdiff_mag","v1_blockdiff_sig","roman_ext"]].head(25).to_string(index=False))
U.to_csv(os.path.join(OUT,"unexplained_verified110.csv"),index=False)
V=D[D.verdict=="VERIFIED_VAR"]
print(f"\nverified (explained/classified) n={len(V)} by period_src:"); print(V.period_src.value_counts(dropna=False).to_string())
# unexplained composition overall
X=D[D.unexplained]
print(f"\nunexplained total={len(X)} by period_src:"); print(X.period_src.value_counts(dropna=False).head(12).to_string())
print("unexplained in rotation table:",int(X.in_rotation_table.sum())," short:",int(X.in_short_timescale_table.sum())," eclipsing:",int(X.in_eclipsing_table.sum()))
# V0b
try:
    L=pd.read_csv(os.path.join(OUT,"v0b_l4check.csv"),dtype={"source_id":str}); print("\nV0b:\n",L.to_string(index=False))
except Exception as e: print("v0b",e)
print("EXAMINE DONE")
