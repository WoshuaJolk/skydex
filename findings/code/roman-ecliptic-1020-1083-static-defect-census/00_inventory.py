import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import io, re, sys, time, math
from collections import Counter
import requests
import asdf

OUT="work/muse_ecliptichotpixels"
def gate():
    waits=0
    while True:
        load=float(open("/proc/loadavg").read().split()[0])
        if load<40: return waits,load
        print("GATE wait load",load,flush=True); waits+=1; time.sleep(20)

def wcs_meta(prog,exp,filt):
    key=f"roman/public/{prog}/L2/{exp}_wfi01_{filt}_wcs.asdf"
    r=requests.get("https://stpubdata.s3.amazonaws.com/"+key,headers={"User-Agent":"python-requests"},timeout=120)
    r.raise_for_status()
    with asdf.open(io.BytesIO(r.content)) as af:
        t=af.tree["roman"]["meta"]
        return dict(exp=exp,prog=prog,filt=filt,start=str(t["exposure"]["start_time"]),
            exptime=float(t["exposure"]["effective_exposure_time"]),
            ra=float(t["wcsinfo"]["ra_ref"]),dec=float(t["wcsinfo"]["dec_ref"]))

def angsep(a,b):
    dra=(a["ra"]-b["ra"])*math.cos(math.radians((a["dec"]+b["dec"])/2)); ddec=a["dec"]-b["dec"]
    return math.hypot(dra,ddec)*3600.0

pat=re.compile(r"roman/public/(1020|1083)/L2/(r\d+)_(\d{4})_wfi(\d{2})_([a-z0-9]+)_cal\.asdf")
segs={}
with open("data/index/keys.tsv") as fh:
    for line in fh:
        if "/1020/" not in line and "/1083/" not in line: continue
        m=pat.search(line)
        if not m: continue
        prog,seg,suf,det,filt=m.groups()
        if det!="01": continue
        segs.setdefault((prog,filt.lower(),seg),set()).add(suf)

lines=[]
def log(s):
    print(s,flush=True); lines.append(s)

for prog in ("1020","1083"):
    ns=[(k,v) for k,v in segs.items() if k[0]==prog]
    log(f"{prog}: wfi01 cal exposures={sum(len(v) for k,v in ns)} segments={len(ns)} classes={sorted(Counter((k[1],len(v)) for k,v in ns).items())}")

selected=[]
byvisit={}
for (prog,filt,seg),sufs in sorted(segs.items()):
    if prog=="1020" and filt=="f062" and len(sufs)==4:
        visit=seg[6:8]
        if visit in ("01","03","04") and visit not in byvisit:
            byvisit[visit]=seg
for visit in ("01","03","04"):
    seg=byvisit[visit]
    for suf in ("0001","0003"):
        exp=f"{seg}_{suf}"
        gate()
        meta=wcs_meta("1020",exp,"f062")
        selected.append((f"visit{visit}","1020",exp,"f062",meta))
        log(f"SEL1020 visit{visit} {exp} filt=f062 exptime={meta[chr(101)+chr(120)+chr(112)+chr(116)+chr(105)+chr(109)+chr(101)]} start={meta[chr(115)+chr(116)+chr(97)+chr(114)+chr(116)]} ra={meta[chr(114)+chr(97)]:.5f} dec={meta[chr(100)+chr(101)+chr(99)]:.5f}")
for i in (0,2,4):
    a=selected[i][4]; b=selected[i+1][4]
    log(f"STEP1020 {a[chr(101)+chr(120)+chr(112)]}->{b[chr(101)+chr(120)+chr(112)]} sep_arcsec={angsep(a,b):.1f}")
for filt in ("f062","f158"):
    seg=sorted([seg for (prog,f,seg),sufs in segs.items() if prog=="1083" and f==filt and len(sufs)==3])[0]
    for suf in ("0001","0002","0003"):
        exp=f"{seg}_{suf}"
        gate()
        meta=wcs_meta("1083",exp,filt)
        selected.append((filt,"1083",exp,filt,meta))
        log(f"SEL1083 {filt} {exp} exptime={meta[chr(101)+chr(120)+chr(112)+chr(116)+chr(105)+chr(109)+chr(101)]} start={meta[chr(115)+chr(116)+chr(97)+chr(114)+chr(116)]} ra={meta[chr(114)+chr(97)]:.5f} dec={meta[chr(100)+chr(101)+chr(99)]:.5f}")
for filt,idx in (("f062",(6,7,8)),("f158",(9,10,11))):
    ms=[selected[i][4] for i in idx]
    log(f"STEPS1083 {filt} sep_arcsec={[round(angsep(ms[i],ms[i+1]),1) for i in range(2)]}")

with open(f"{OUT}/selected_exposures.txt","w") as fh:
    for g,prog,exp,filt,meta in selected:
        fh.write(f"{g}\t{prog}\t{exp}\t{filt}\t{meta[chr(115)+chr(116)+chr(97)+chr(114)+chr(116)]}\t{meta[chr(101)+chr(120)+chr(112)+chr(116)+chr(105)+chr(109)+chr(101)]}\t{meta[chr(114)+chr(97)]}\t{meta[chr(100)+chr(101)+chr(99)]}\n")
open(f"{OUT}/inventory.txt","w").write("\n".join(lines)+"\n")
print("INVENTORY DONE",len(selected))
