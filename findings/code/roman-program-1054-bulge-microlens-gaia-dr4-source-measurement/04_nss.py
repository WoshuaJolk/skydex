import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from taplib import tap, log
import pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
W=os.path.join(ROOT,"work/muse_bulgemicrolensdr4"); CACHE=os.path.join(W,"gaia_cones")
prim=pd.read_csv(os.path.join(W,"primary_table.csv"),dtype={"source_id":str})
ids=sorted(set([s for s in prim.loc[prim.has_primary==True,"source_id"].astype(str) if s and s!="nan"]))
print("primary ids",len(ids),flush=True)
out={}
for tbl,short in [("gaiadr4.nss_two_body_orbit","nss_two_body_orbit"),("gaiadr4.nss_multiple_orbits","nss_multiple_orbits")]:
    got=[]
    for i in range(0,len(ids),200):
        chunk=ids[i:i+200]
        name="%s_byid_%04d"%(short,i//200)
        adql="SELECT source_id FROM "+tbl+" WHERE source_id IN ("+",".join(chunk)+")"
        d,st=tap(CACHE,name,adql,tries=3,timeout=180)
        if d is not None and len(d): got.extend([str(int(x)) for x in d.source_id.values])
        print(short,i//200,st,0 if d is None else len(d),flush=True)
    out[short]=sorted(set(got))
    print(short,"total distinct",len(out[short]),flush=True)
json.dump(out,open(os.path.join(W,"nss_byid.json"),"w"),indent=1)
