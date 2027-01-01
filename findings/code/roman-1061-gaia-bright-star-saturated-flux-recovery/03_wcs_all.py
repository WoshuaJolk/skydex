import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, json, re, warnings, time
warnings.filterwarnings("ignore")
sys.path.insert(0,"code")
import requests, asdf
from s3util import B
out="work/muse_1061brightflux"; cache=f"{out}/cache/wcs01"; os.makedirs(cache,exist_ok=True)
# exp ids per filter from keys_L2
from collections import defaultdict
d=defaultdict(set)
for line in open(f"{out}/keys_L2.tsv"):
    k=line.split("\t")[0]
    m=re.search(r"/(r\d+_\d+)_wfi01_(f\d+)_wcs\.asdf$",k)
    if m: d[m.group(2).upper()].add(m.group(1))
rows=[]; t0=time.time()
for filt in sorted(d):
    for exp in sorted(d[filt]):
        key=f"roman/public/1061/L2/{exp}_wfi01_{filt.lower()}_wcs.asdf"
        dest=f"{cache}/{exp}_{filt.lower()}_wcs.asdf"
        if not os.path.exists(dest):
            r=requests.get(B+key,headers={"User-Agent":"brightflux1061/1.0"},timeout=120); r.raise_for_status()
            open(dest,"wb").write(r.content)
        with asdf.open(dest) as af:
            m=af["roman"]["meta"]
            e=dict(m["exposure"]); p=dict(m["pointing"]); w=dict(m["wcsinfo"])
            rows.append(dict(exp=exp,filt=filt,start=str(e.get("start_time")),end=str(e.get("end_time")),
                             exptime=float(e.get("effective_exposure_time")),target_ra=float(p.get("target_ra")),
                             target_dec=float(p.get("target_dec")),ra_v1=float(p.get("ra_v1")),dec_v1=float(p.get("dec_v1")),
                             pa_v3=float(p.get("pa_v3")),ra_ref01=float(w.get("ra_ref")),dec_ref01=float(w.get("dec_ref")),
                             roll_ref=float(w.get("roll_ref")),s_region01=str(w.get("s_region"))))
        print(filt,exp,rows[-1]["start"],round(rows[-1]["target_ra"],4),round(rows[-1]["target_dec"],4),"t",round(time.time()-t0,1),flush=True)
rows.sort(key=lambda r:r["start"])
import pandas as pd
pd.DataFrame(rows).to_csv(f"{out}/results/exposures_wcs01.csv",index=False)
json.dump(rows,open(f"{out}/cache/exposures_wcs01.json","w"),indent=1)
print("n",len(rows))
