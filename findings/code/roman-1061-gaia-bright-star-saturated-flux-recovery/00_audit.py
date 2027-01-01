import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, re, json, collections
sys.path.insert(0,"code")
import s3util
out="work/muse_1061brightflux"
os.makedirs(out,exist_ok=True)
report={}
for level in ("L2","L3","L4"):
    pre,keys=s3util.ls(f"roman/public/1061/{level}/")
    report[level]={"nkeys":len(keys),"bytes":sum(s for k,m,s in keys)}
    suf=collections.Counter(); filt=collections.Counter(); exps=set(); dets=collections.Counter()
    for k,m,s in keys:
        mm=re.search(r"_(wfi\d+)_([a-z]\d+)_([a-z]+)(\.[a-z]+)?$",k)
        if mm: suf[mm.group(3)]+=1; filt[mm.group(2).upper()]+=1; dets[mm.group(1)]+=1
        mm2=re.match(r".*/(r\d+_\d+)_",k)
        if mm2: exps.add(mm2.group(1))
    report[level].update(suffix=dict(suf),filters=dict(filt),nexp_ids=len(exps),ndet_keys=dict(dets),
                         exp_ids=sorted(exps)[:5], sample_keys=[k for k,m,s in keys[:3]])
    print(level, report[level]["nkeys"], report[level]["filters"], report[level]["suffix"], "expids",len(exps), flush=True)
    with open(f"{out}/keys_{level}.tsv","w") as f:
        for k,m,s in keys: f.write(f"{k}\t{m}\t{s}\n")
json.dump(report,open(f"{out}/audit.json","w"),indent=1)
print("done",out)
