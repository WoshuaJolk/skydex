import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import warnings; warnings.filterwarnings("ignore")
import sys, numpy as np, asdf, csv, time
sys.path.insert(0,"code/muse_kepcosmic"); import detect_fast as dm
rng=np.random.default_rng(20261213)
exp="r0108701001001001001_0001"; det=1
key=f"roman/public/1087/L2/{exp}_wfi{det:02d}_f146_cal.asdf"
url="https://stpubdata.s3.amazonaws.com/"+key
try:
    with asdf.open(url) as af:
        r=af.tree["roman"]; sci0=np.asarray(r["data"],dtype=np.float64); err=np.asarray(r["err"],dtype=np.float64); dq=np.asarray(r["dq"])
    print("remote read ok",flush=True)
except Exception as e:
    print("remote failed",e,"full download",flush=True)
    sys.path.insert(0,"code"); from s3util import get
    dest="work/muse_kepcosmic/cal/pilot.asdf"; get(key,dest)
    with asdf.open(dest,memmap=True) as af:
        r=af.tree["roman"]; sci0=np.asarray(r["data"],dtype=np.float64); err=np.asarray(r["err"],dtype=np.float64); dq=np.asarray(r["dq"]).copy()
    os.remove(dest)
med=np.nanmedian(sci0); pos=[]; tries=0
while len(pos)<40 and tries<300000:
    tries+=1; y=int(rng.integers(10,4078)); x=int(rng.integers(10,4078))
    if np.isfinite(sci0[y,x]) and sci0[y,x]<med+4*err[y,x] and (int(dq[y,x])&(2048|4096))==0 and np.all(np.isfinite(sci0[y-3:y+4,x-3:x+4])):
        if all(abs(y-y2)+abs(x-x2)>14 for y2,x2 in pos): pos.append((y,x))
print("positions",len(pos),flush=True)
def moffat_stamp(amp):
    yy,xx=np.mgrid[-3:4,-3:4]; fwhm=1.7; alpha=fwhm/2.3548/np.sqrt(2**(1/2.5)-1)
    s=(1+(yy**2+xx**2)/alpha**2)**(-2.5); return amp*s/s.max()
rows=[]
for shape in ["single","pair_h","triple_L"]:
    for sig in [12,20,40]:
        sci=sci0.copy()
        for (y,x) in pos:
            a=sig*err[y,x]
            if shape=="single": sci[y,x]+=a
            elif shape=="pair_h": sci[y,x]+=a; sci[y,x+1]+=0.8*a
            else: sci[y,x]+=a; sci[y,x+1]+=0.7*a; sci[y+1,x]+=0.6*a
        t=time.time(); out=dm.detect(sci,err,dq,sign=+1); cl=out["clusters"]; del sci
        clean=[c for c in cl if not any((int(dq[yy,xx])&(2048|4096))!=0 for yy,xx in zip(c["ys"],c["xs"]))]
        rec=sum(1 for (y,x) in pos if any(abs(c["y"]-y)<=1 and abs(c["x"]-x)<=1 for c in clean))
        print(shape,sig,"rec",rec,"/",len(pos),"cleanclusters",len(clean),"sec",round(time.time()-t,1),flush=True)
        rows.append((shape,sig,rec,len(pos),len(clean)))
for sig in [20,40]:
    sci=sci0.copy()
    for (y,x) in pos:
        stamp=moffat_stamp(sig*err[y,x]); sci[y-3:y+4,x-3:x+4]+=stamp
    t=time.time(); out=dm.detect(sci,err,dq,sign=+1); cl=out["clusters"]; del sci
    clean=[c for c in cl if not any((int(dq[yy,xx])&(2048|4096))!=0 for yy,xx in zip(c["ys"],c["xs"]))]
    rec=sum(1 for (y,x) in pos if any(abs(c["y"]-y)<=1 and abs(c["x"]-x)<=1 for c in clean))
    print("psf_moffat",sig,"rec_as_sharp",rec,"/",len(pos),"cleanclusters",len(clean),"sec",round(time.time()-t,1),flush=True)
    rows.append(("psf_moffat_FWHM1.7",sig,rec,len(pos),len(clean)))
with open("work/muse_kepcosmic/planted.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow(["shape","sig","rec","n","clean_clusters_total"]); w.writerows(rows)
print("PLANTED DONE")
