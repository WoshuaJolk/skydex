import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pathlib
sys.path.insert(0,"code/muse_kepxp4")
from kepxplib import match
OUT=pathlib.Path("work/muse_kepxp4")
roman=pd.read_parquet(OUT/"roman_bright_1087.parquet")
gaia=pd.read_csv(OUT/"gaia_dr4_cones_union.csv",dtype={"source_id":str})
print("roman",len(roman),"gaia union",len(gaia),flush=True)
for label,(dra,ddec) in [("real",(0,0)),("shift_ra60",(60,0)),("shift_dec_60",(0,-60))]:
    hit,sep,gg=match(roman,gaia,dra,ddec)
    print(f"{label}: matched {int(hit.sum())} median_sep_matched {float(np.nanmedian(sep[hit])) if hit.any() else float('nan'):.4f} arcsec",flush=True)
    if label=="real":
        r=roman.copy(); r["gaia_sep"]=np.where(hit,sep,np.nan); r["gaia_source_id"]=np.where(hit,gg.source_id.values,"")
        for c in ["phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","bp_rp","parallax","parallax_error","pmra","pmra_error","pmdec","pmdec_error","ref_epoch","ruwe"]:
            r[f"gaia_{c}"]=np.where(hit,gg[c].values,np.nan)
        for c in ["ra","dec"]:
            r[f"gaia_cat_{c}"]=np.where(hit,gg[c].values,np.nan)
        r.to_parquet(OUT/"matched_real_1087.parquet",index=False)
        ids=sorted(set(r.loc[hit,"gaia_source_id"].astype(str))); print(" unique gaia ids",len(ids),flush=True)
        (OUT/"matched_ids_real.txt").write_text("\n".join(ids))
    else:
        ids=sorted(set(gg.loc[hit,"source_id"].astype(str))); print(" unique gaia ids",len(ids),flush=True)
        (OUT/f"matched_ids_{label}.txt").write_text("\n".join(ids))
        # also save control matched roman rows (minimal) for classify script reuse without rematching
        rr=roman.copy(); rr["gaia_sep"]=np.where(hit,sep,np.nan); rr["gaia_source_id"]=np.where(hit,gg.source_id.values,"")
        for c in ["phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","bp_rp","parallax","parallax_error","pmra","pmra_error","pmdec","pmdec_error","ref_epoch","ruwe"]:
            rr[f"gaia_{c}"]=np.where(hit,gg[c].values,np.nan)
        rr.loc[hit].to_parquet(OUT/f"matched_{label}_1087.parquet",index=False)
print("DONE03")
