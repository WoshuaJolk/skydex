import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Bucket census of program 1007 (L2/L3/L4 keys) + release visit-index rows.
Writes work/muse_1007nss/audit.json and keys_<level>.txt (resume inputs)."""
import sys, re, json, collections, csv
sys.path.insert(0,"code")
import s3util
sys.path.insert(0,"code/muse_1007nss")
from common import gate
out="work/muse_1007nss"; os.makedirs(out,exist_ok=True)
report={}
for level in ("L2","L3","L4"):
    gate(f"audit {level}")
    pre,keys=s3util.ls(f"roman/public/1007/{level}/")
    suf=collections.Counter(); filt=collections.Counter(); exps=set()
    for k,m,s in keys:
        mm=re.search(r"_(wfi\d+)_([a-z]\d+)_([a-z]+)(\.[a-z]+)?$",k)
        if mm: suf[mm.group(3)]+=1; filt[mm.group(2)]+=1
        mm2=re.match(r".*/(r\d+_\d+)_",k)
        if mm2: exps.add(mm2.group(1))
    report[level]={"nkeys":len(keys),"bytes":sum(s for k,m,s in keys),"suffix":dict(suf),
                   "filters":dict(filt),"nexp_ids":len(exps),"sample_keys":[k for k,m,s in keys[:5]]}
    with open(f"{out}/keys_{level}.txt","w") as f:
        for k,m,s in keys: f.write(f"{k}\t{m}\t{s}\n")
    print(level,report[level]["nkeys"],report[level]["filters"],"expids",len(exps),flush=True)
rows=[r for r in csv.DictReader(open("work/transients/followup/CT1_third_roman_visits.csv")) if r["prog"]=="1007"]
report["visit_index"]={"nrows":len(rows),"filters":dict(collections.Counter(r["filt"] for r in rows)),
  "exptimes":dict(collections.Counter(r["exptime"] for r in rows)),
  "ra_ref_range":[min(float(r["ra_ref"]) for r in rows),max(float(r["ra_ref"]) for r in rows)],
  "dec_ref_range":[min(float(r["dec_ref"]) for r in rows),max(float(r["dec_ref"]) for r in rows)],
  "first":rows[0]["start"],"last":rows[-1]["start"],"nexp_ids":len(set(r["exp"] for r in rows))}
print(report["visit_index"]); json.dump(report,open(f"{out}/audit.json","w"),indent=1); print("done")
