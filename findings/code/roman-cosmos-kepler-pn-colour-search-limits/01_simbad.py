import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
import requests, urllib.parse, io, datetime
import pandas as pd
H={"User-Agent":"astro-catalog-client/1.0"}
EP="https://simbad.harvard.edu/simbad/sim-tap/sync"
W="work/muse_pndeep"
def tap(q):
    url=EP+"?"+urllib.parse.urlencode({"request":"doQuery","lang":"ADQL","query":q,"format":"csv"})
    r=requests.get(url,headers=H,timeout=180); print("status",r.status_code,flush=True)
    if r.status_code!=200: print(r.text[:400]); return pd.DataFrame()
    t=r.text.strip(); return pd.read_csv(io.StringIO(t)) if len(t.splitlines())>=2 else pd.DataFrame()
print(datetime.datetime.now(datetime.timezone.utc).isoformat(),flush=True)
ctrl=tap("SELECT main_id, ra, dec, otype FROM basic WHERE main_id='NGC 6543'")
print("CONTROL NGC6543:",ctrl.to_string() if len(ctrl) else ctrl,flush=True)
assert len(ctrl) and "6543" in str(ctrl.main_id.iloc[0]), "must-return control failed"
# COSMOS 1049 footprint from exposures_1049.csv ra_ref 150.03..150.44 dec 2.16..2.54
# (mosaic ~0.5deg2 plus detector extent), padded 0.3deg.
q=("SELECT TOP 10000 main_id, ra, dec, otype, sp_type FROM basic "
   "WHERE ra BETWEEN 149.4 AND 151.1 AND dec BETWEEN 1.6 AND 3.1 "
   "AND otype IN ('PN','HII','Be*','Em*','WR')")
res=tap(q); print("COSMOS box rows",len(res)); print(res.otype.value_counts().to_dict() if len(res) else "",flush=True)
if len(res): print(res[res.otype=="PN"].to_string(),flush=True)
res.to_csv(f"{W}/simbad_cosmos_box.csv",index=False)
# Kepler tile 1087 sampled footprint ra 283.3..301.1 dec 40.3..46.4, padded 0.5deg.
q2=("SELECT TOP 10000 main_id, ra, dec, otype, sp_type FROM basic "
    "WHERE ra BETWEEN 282.5 AND 301.8 AND dec BETWEEN 39.5 AND 47.2 "
    "AND otype IN ('PN','HII','Be*','Em*','WR')")
res2=tap(q2); print("KEPLER box rows",len(res2)); print(res2.otype.value_counts().to_dict() if len(res2) else "",flush=True)
if len(res2): print(res2[res2.otype=="PN"].to_string(),flush=True)
res2.to_csv(f"{W}/simbad_kepler_box.csv",index=False)
print("DONE01")
