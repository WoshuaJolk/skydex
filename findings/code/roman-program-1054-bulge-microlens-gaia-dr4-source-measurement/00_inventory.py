import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from taplib import tap, log
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
CACHE=os.path.join(ROOT,"work/muse_bulgemicrolensdr4/gaia_cones"); os.makedirs(CACHE,exist_ok=True)
Q=chr(39)
want_cols=["source_id","ra","dec","ref_epoch","pmra","pmdec","pmra_error","pmdec_error","parallax","parallax_error","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ruwe","astrometric_excess_noise","astrometric_excess_noise_sig","ipd_frac_multi_peak","ipd_frac_odd_win","duplicated_source","non_single_star"]
tables=["gaiadr4.gaia_source","gaiadr4.nss_two_body_orbit","gaiadr4.nss_multiple_orbits"]
res={}
for t in tables:
    s=t.split(".")[-1]
    d,st=tap(CACHE,"schema_"+s,"SELECT column_name, datatype, description FROM TAP_SCHEMA.columns WHERE table_name="+Q+t+Q+" ORDER BY column_name")
    res[s]={"schema_status":st,"columns":list(d.column_name.values) if d is not None else []}
    log(CACHE,s+" status="+st+" ncols="+str(len(res[s]["columns"])))
cols=[c for c in want_cols if c in res["gaia_source"]["columns"]]
res["gaia_source_usable_cols"]=cols
# canary by-id Gaia19axw
sid=4063395376815938176
collist=",".join(cols) if cols else "source_id,ra,dec"
d,st=tap(CACHE,"canary_19axw_byid","SELECT "+collist+" FROM gaiadr4.gaia_source WHERE source_id="+str(sid))
res["canary_byid_status"]=st; res["canary_byid_rows"]=0 if d is None else len(d); res["canary_byid_hit"]=bool(d is not None and len(d) and str(sid) in set(d.source_id.astype(str)))
# canary cone at Gaia19axw position
d2,st2=tap(CACHE,"canary_19axw_cone","SELECT TOP 50 "+collist+" FROM gaiadr4.gaia_source WHERE CONTAINS(POINT(ra,dec),CIRCLE(268.36420,-28.31992,0.0013889))=1")
res["canary_cone_status"]=st2; res["canary_cone_rows"]=0 if d2 is None else len(d2); res["canary_cone_hit"]=bool(d2 is not None and len(d2) and str(sid) in set(d2.source_id.astype(str)))
json.dump(res,open(os.path.join(CACHE,"inventory_summary.json"),"w"),indent=1,default=str)
print(json.dumps(res,indent=1)[:6000])
if not (res["canary_byid_hit"] and res["canary_cone_hit"]):
    print("CANARY FAIL - stop before cones"); sys.exit(3)
print("CANARY PASS")
