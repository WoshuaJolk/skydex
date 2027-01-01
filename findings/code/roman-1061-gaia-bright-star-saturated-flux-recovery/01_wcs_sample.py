import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, io, json, re
sys.path.insert(0,"code")
import requests, asdf
from s3util import B
out="work/muse_1061brightflux"; os.makedirs(f"{out}/cache/wcs_sample",exist_ok=True)
# one exp per imaging filter, det wfi01 and wfi05 (centre-ish)
samples={
 "F062":"r0106101001001004001_0001","F106":"r0106101001001005001_0001",
 "F146":"r0106101001001007001_0001","F158":"r0106101001001006001_0001",
 "F213":"r0106101001001003001_0001"}
info={}
for filt,exp in samples.items():
    for det in ("wfi01","wfi05","wfi09"):
        key=f"roman/public/1061/L2/{exp}_{det}_{filt.lower()}_wcs.asdf"
        dest=f"{out}/cache/wcs_sample/{exp}_{det}_{filt.lower()}_wcs.asdf"
        if not os.path.exists(dest):
            r=requests.get(B+key,headers={"User-Agent":"brightflux1061/1.0"},timeout=120); r.raise_for_status()
            open(dest,"wb").write(r.content)
        with asdf.open(dest) as af:
            R=af["roman"]; m=R["meta"]
            rec={}
            for kk in m.keys():
                v=m[kk]
                try:
                    if kk=="wcs": rec["wcs_type"]=type(v).__name__
                    elif kk in ("exposure","pointing","wcsinfo","cal_step","photometry","observation","program"):
                        rec[kk]={str(a):str(b)[:300] for a,b in dict(v).items()}
                    else: rec[kk]=str(v)[:300]
                except Exception as e: rec[kk]=f"ERR {e!r:.100}"
            info[f"{filt}_{det}"]=rec
            print(filt,det, rec.get("exposure"), rec.get("pointing"), rec.get("wcsinfo"), flush=True)
json.dump(info,open(f"{out}/wcs_sample.json","w"),indent=1)
print("done")
