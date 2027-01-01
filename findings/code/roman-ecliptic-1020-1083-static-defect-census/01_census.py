import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import sys, time, csv
sys.path.insert(0,"code/muse_ecliptichotpixels")
import numpy as np
from calio import read_cal
from seedlib import seed_list

OUT="work/muse_ecliptichotpixels"
def gate():
    waits=0
    while True:
        load=float(open("/proc/loadavg").read().split()[0])
        if load<40: return waits,load
        waits+=1; time.sleep(20)

def main():
    os.makedirs(f"{OUT}/chunks",exist_ok=True)
    sel=[]
    for line in open(f"{OUT}/selected_exposures.txt"):
        g,prog,exp,filt,start,exptime,ra,dec=line.rstrip("\n").split("\t")
        sel.append((g,prog,exp,filt))
    byprog={}
    for g,prog,exp,filt in sel: byprog.setdefault(prog,[]).append((g,exp,filt))
    for prog in byprog: assert len(byprog[prog])==6, (prog,len(byprog[prog]))
    logpath=f"{OUT}/census_log.csv"
    done=set()
    if os.path.exists(logpath):
        for r in csv.DictReader(open(logpath)): done.add((r["prog"],r["exp"],int(r["det"])))
    logf=open(logpath,"a",newline=""); w=csv.writer(logf)
    if logf.tell()==0: w.writerow(["prog","idx","group","exp","filt","det","nloose","nseed10","ninv10","ninv_loose","nvalid","dq_hot","dq_warm","dq_dnu","gate_waits","load_at_launch","seconds","exptime"])
    for prog in ("1020","1083"):
        for idx,(g,exp,filt) in enumerate(byprog[prog]):
            for det in range(1,19):
                out=f"{OUT}/chunks/{prog}_{exp}_wfi{det:02d}.npz"
                if os.path.exists(out) and (prog,exp,det) in done:
                    print("skip",out,flush=True); continue
                waits,load=gate(); t0=time.time()
                key=f"roman/public/{prog}/L2/{exp}_wfi{det:02d}_{filt}_cal.asdf"
                a,meta=read_cal(key,names=("data","dq","err"),nchunk=3)
                data=np.asarray(a["data"],dtype=np.float32); err=np.asarray(a["err"],dtype=np.float32); dq=np.asarray(a["dq"]).astype(np.uint32)
                y,x,sg,ex,nvalid=seed_list(data,err,sigmin=5.0)
                yi,xi,sgi,exi,_=seed_list(-data,err,sigmin=5.0)
                def coords(bit):
                    yy,xx=np.nonzero((dq&bit)!=0); return yy.astype(np.int32),xx.astype(np.int32)
                hy,hx=coords(2048); wy,wx=coords(4096); ny,nx=coords(1)
                np.savez_compressed(out,prog=prog,idx=idx,group=g,exp=exp,filt=filt,det=det,exptime=float(meta["exptime"]),
                    y=y,x=x,sig=sg,yi=yi,xi=xi,sigi=sgi,hy=hy,hx=hx,wy=wy,wx=wx,ny=ny,nx=nx,nvalid=nvalid)
                w.writerow([prog,idx,g,exp,filt,det,len(y),int((sg>=10).sum()),int((sgi>=10).sum()),len(yi),nvalid,len(hy),len(wy),len(ny),waits,load,round(time.time()-t0,1),meta["exptime"]]); logf.flush()
                print(prog,idx,exp,det,"loose",len(y),"seed10",int((sg>=10).sum()),"inv10",int((sgi>=10).sum()),"load",round(load,1),"s",round(time.time()-t0,1),flush=True)
                del a,data,err,dq
    logf.close(); print("CENSUS COMPLETE",flush=True)
if __name__=="__main__": main()
