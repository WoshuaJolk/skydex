import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import json, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from taplib import tap, log
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4"); CACHE=os.path.join(W,"gaia_cones"); os.makedirs(CACHE,exist_ok=True)
inv=json.load(open(os.path.join(CACHE,"inventory_summary.json")))
cols=inv.get("gaia_source_usable_cols") or ["source_id","ra","dec","ref_epoch","pmra","pmdec","parallax","parallax_error","phot_g_mean_mag","phot_bp_mean_mag","phot_rp_mean_mag","ruwe","astrometric_excess_noise","ipd_frac_multi_peak","ipd_frac_odd_win","pmra_error","pmdec_error"]
collist=",".join(cols)
sample=pd.read_csv(os.path.join(W,"sample_groups.csv"))
def loadgate():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return 0.0
todo=[]
for _,r in sample.iterrows():
    todo.append(("g%03d"%int(r.group), float(r.ra), float(r.dec)))
    if r.tier=="A":
        todo.append(("g%03d_shift60"%int(r.group), float(r.ra), float(r.dec)+60.0/3600.0))
todo=[t for t in todo if not os.path.exists(os.path.join(CACHE,t[0]+".csv"))]
print("todo cones remaining",len(todo),"load",loadgate(),flush=True)
def one(t):
    name,ra,dec=t
    adql="SELECT TOP 50 "+collist+" FROM gaiadr4.gaia_source WHERE CONTAINS(POINT(ra,dec),CIRCLE(%.10f,%.10f,0.0013889))=1"%(ra,dec)
    d,st=tap(CACHE,name,adql,tries=3,timeout=120)
    return name,st
fails=[]; done=0
B=4
for i in range(0,len(todo),B):
    ld=loadgate()
    if ld>=27:
        log(CACHE,"LOADGATE abort batch %d load=%.2f"%(i,ld)); print("LOADGATE ABORT",i,len(todo),ld,flush=True); sys.exit(2)
    batch=todo[i:i+B]
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs={ex.submit(one,t):t[0] for t in batch}
        for f in as_completed(futs):
            name,st=f.result(); done+=1
            if st.startswith("UNAVAILABLE"): fails.append((name,st))
    if done%20<4 or done>=len(todo)-4: print("cones done %d/%d fails=%d load=%.1f"%(done,len(todo),len(fails),loadgate()),flush=True)
print("CONES DONE fails=%d"%len(fails))
for f in fails: print("FAIL",f)
json.dump({"fails":fails,"n_todo_initial":len(todo)+ (0)},open(os.path.join(W,"cones_summary.json"),"w"),indent=1)
