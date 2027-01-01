import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import pandas as pd, pathlib
OUT=pathlib.Path("work/muse_kepxp4")
U=pd.read_parquet(OUT/"classified_unique_dedupe.parquet")
non=U[~U.overlap_any_prior].copy()
sel=[]
# (i) strong HR WD
a=non[non.hr_strong_wd].sort_values("plxsn",ascending=False)
sel.append(a); print("(i) strong HR WD non-overlap",len(a),flush=True)
# (ii) top subdwarf-like by plxsn until cap 30 total
need=max(0,30-len(a))
b=non[(non.xp_class=="subdwarf-like")&(~non.gaia_source_id.isin(a.gaia_source_id))].sort_values("plxsn",ascending=False).head(need)
sel.append(b); print("(ii) subdwarf-like fill",len(b),flush=True)
# (iii) frozen WD-like fill
need2=max(0,30-len(a)-len(b))
picked=set(a.gaia_source_id)|set(b.gaia_source_id)
c=non[(non.xp_class=="WD-like")&(~non.gaia_source_id.isin(picked))].sort_values("plxsn",ascending=False).head(need2)
sel.append(c); print("(iii) WD-like fill",len(c),flush=True)
P=pd.concat(sel,ignore_index=True).drop_duplicates("gaia_source_id")
# ranked order: strong first then rest as concatenated
P.to_csv(OUT/"pixel_set_kepxp4.csv",index=False)
print("pixel set total",len(P),P.xp_class.value_counts().to_dict() if len(P) else {},flush=True)
print(P[["ra","dec","gaia_source_id","xp_class","plxsn","MG_plx","gaia_bp_rp","mag_f146","best_exp","best_det","best_x","best_y"]].to_string() if len(P) else "none",flush=True)
print("single-date in pixel set:",int((P.n_dates<=1).sum()) if len(P) else 0,flush=True)
print("DONE08")
