import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'): os.environ[v]='1'
import warnings; warnings.filterwarnings('ignore')
import sys, math, csv
sys.path.insert(0,'code')
from s3util import get, ls
import asdf
def meta(exp):
    k=f"roman/public/1087/L2/{exp}_wfi01_f146_f146_wcs.asdf".replace("_f146_f146","_f146")
    dest="work/muse_kepcosmic/cal/"+exp+"_wfi01_f146_wcs.asdf"
    get(k,dest)
    with asdf.open(dest) as af:
        m=af["roman"]["meta"]
        return dict(exp=exp,start=str(m["exposure"]["start_time"]),exptime=float(m["exposure"]["effective_exposure_time"]),
            filt=str(m["instrument"]["optical_element"]),target_ra=float(m["pointing"]["target_ra"]),target_dec=float(m["pointing"]["target_dec"]),
            dither=str(m["visit"]["dither"]["primary_name"]) if "visit" in m and "dither" in m["visit"] else "")
_,keys=ls("roman/public/1087/L2/")
exps=sorted(set(k.split('/')[-1].split('_wfi')[0] for k,_,_ in keys if k.endswith("_cal.asdf")))
print("exposures",len(exps),flush=True)
rows=[]
for e in exps:
    try: rows.append(meta(e))
    except Exception as ex: print("FAIL",e,ex,flush=True)
with open("work/muse_kepcosmic/inventory1087.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
mods={}
for r in rows: mods.setdefault(r["start"][:10],0); mods[r["start"][:10]]+=1
print("by-date",mods)
ephA=[r for r in rows if r["start"][:10]=="2026-10-09"][:2]
# frozen rule: first two exposures of epoch A (sorted by start), epoch B closest target to A[0] among other-date rows + its pair _0002 mate if exists
rows_sorted=sorted(rows,key=lambda r:r["start"])
a_first=rows_sorted[0]
print("A first",a_first)
def dist(r): return math.hypot((r["target_ra"]-a_first["target_ra"])*math.cos(math.radians(a_first["target_dec"])), r["target_dec"]-a_first["target_dec"])
others=[r for r in rows if r["start"][:10]!=a_first["start"][:10]]
others.sort(key=dist)
print("closest other-date:",others[:3])
b_first=others[0]
# pair: both _0001/_0002 of same tile prefix (A0)
pref=b_first["exp"].rsplit("_",1)[0]
b=[r for r in rows if r["exp"].rsplit("_",1)[0]==pref] or others[:2]
b=sorted(b,key=lambda r:r["start"])[:2]
main=[r for r in rows_sorted if r["exp"] in (a_first["exp"],)]  # placeholder replaced below
# epoch A pair: _0002 mate of a_first
a_mate_id=a_first["exp"].rsplit("_",1)[0]+"_0002"
a_mate=[r for r in rows if r["exp"]==a_mate_id]
A=[a_first]+a_mate if a_mate else [a_first, rows_sorted[1]]
sel=A+b
with open("work/muse_kepcosmic/main_sample.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(sel)
for r in sel: print("MAIN",r,flush=True)
print("n_main_exp",len(sel),"detexp",len(sel)*18)
