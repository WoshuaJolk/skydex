import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import numpy as np, pandas as pd
from matchlib import propagate, seps, select_primary
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4"); CACHE=os.path.join(W,"gaia_cones")
sample=pd.read_csv(os.path.join(W,"sample_groups.csv"))
def process(name,ra,dec):
    p=os.path.join(CACHE,name+".csv")
    if not os.path.exists(p): return None,False,0,-1
    try: df=pd.read_csv(p,dtype={"source_id":str})
    except Exception: return None,False,0,-1
    if len(df)==0: return None,False,0,0
    df=propagate(df); df=seps(df,ra,dec)
    prim,amb,nle=select_primary(df)
    return prim,amb,nle,len(df)
rows=[]
for _,r in sample.iterrows():
    gid=int(r.group); name="g%03d"%gid
    prim,amb,nle,ncand=process(name,float(r.ra),float(r.dec))
    row=dict(group=gid,rep_name=r.rep_name,tier=r.tier,n_cand_cone5as=ncand,n_le1as=nle,ambiguous=amb,
             has_primary=prim is not None)
    if prim is not None:
        for c in ["source_id","ra","dec","ref_epoch","pmra","pmdec","pmra_error","pmdec_error","parallax","parallax_error","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ruwe","astrometric_excess_noise","ipd_frac_multi_peak","ipd_frac_odd_win","sep_prop_as","sep_raw_as","ra_prop","dec_prop"]:
            row[c]=prim[c] if c in prim else np.nan
        row["source_id"]=str(prim["source_id"]).strip() if pd.notna(prim["source_id"]) else ""
    else:
        for c in ["source_id","ra","dec","ref_epoch","pmra","pmdec","pmra_error","pmdec_error","parallax","parallax_error","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ruwe","astrometric_excess_noise","ipd_frac_multi_peak","ipd_frac_odd_win","sep_prop_as","sep_raw_as","ra_prop","dec_prop"]:
            row[c]= "" if c=="source_id" else np.nan
    rows.append(row)
df=pd.DataFrame(rows)
df.to_csv(os.path.join(W,"primary_table.csv"),index=False)
# shifted control TierA
sh=[]
for _,r in sample[sample.tier=="A"].iterrows():
    prim,amb,nle,ncand=process("g%03d_shift60"%int(r.group),float(r.ra),float(r.dec)+60/3600)
    sh.append(dict(group=int(r.group),n_cand=ncand,has_primary=prim is not None,n_le1as=nle))
sdf=pd.DataFrame(sh); sdf.to_csv(os.path.join(W,"shifted_control.csv"),index=False)
summ=dict(n_groups=len(df),n_primary=int(df.has_primary.sum()),
          tierA_n=int((df.tier=="A").sum()),tierA_primary=int(df[df.tier=="A"].has_primary.sum()),
          tierB_primary=int(df[df.tier=="B"].has_primary.sum()),
          ambiguous=int(df.ambiguous.sum()),
          shifted_tierA_primary=int(sdf.has_primary.sum()) if len(sdf) else 0,
          median_sep_prop_primary=float(df.loc[df.has_primary,"sep_prop_as"].median()) if df.has_primary.any() else None)
json.dump(summ,open(os.path.join(W,"match_summary.json"),"w"),indent=1)
print(summ)
print(df[df.tier=="A"][["group","rep_name","has_primary","ambiguous","source_id","sep_prop_as","phot_g_mean_mag","ruwe","parallax","pmra","pmdec"]].to_string())
