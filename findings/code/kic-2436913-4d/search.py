"""Blind search with the glitch-proof input (robust.py): 4 noise-only versions per star for its own false-alarm level, then up to 5 signals. A few files per call, so the graphics card is shared. robsearch.py [files per call]"""
import glob,os,sys,time,numpy as np,pandas as pd
from fastbox import scan,best
from robust import clean,makemask,MASK
OUT="../data/rob_signals.csv"; NUL="../data/rob_noise.csv"; done=set(pd.read_csv(NUL).kic) if os.path.exists(NUL) else set(); T0=time.time(); lim=int(sys.argv[1]) if len(sys.argv)>1 else 4; n=0; used=0
M=np.load(MASK) if os.path.exists(MASK) else makemask()
for f in sorted(glob.glob("../data/prep/c*.npz")):
    kk=np.load(f)["kic"]
    if all(int(k) in done for k in kk): continue
    if used==lim: print("MORE LEFT",flush=True); sys.exit()
    used+=1; d={k:v for k,v in np.load(f).items()}; S=[];N=[]
    for s,k in enumerate(d["kic"]):
        k=int(k)
        if k in done: continue
        done.add(k); a,b=d["start"][s],d["start"][s+1]; t,y,e,q=clean(*(d[x][a:b].astype(float) for x in "tyeq"),mask=M)
        if len(t)<3000: continue
        rng=np.random.default_rng(k); row=dict(kic=k,nq=int(d["nq"][s]),points=len(t))
        for i in range(4):
            z=y.copy(); o=e.copy()
            for u in np.unique(q):
                j=np.where(q==u)[0]; r=rng.integers(min(100,len(j)//3),max(min(100,len(j)//3)+1,len(j)-100)); z[j]=np.roll(z[j],r); o[j]=np.roll(o[j],r)
            c=scan(t,z,o); row[f"d{i}"]=best(c)[0]; row[f"r{i}"]=best(c,1)[0]
        lv=np.mean([np.median([row[f"{c}{i}"] for i in range(4)]) for c in "dr"]); row["lv"]=lv; N.append(row); keep=np.ones(len(t),bool)
        for it in range(5):
            o=scan(t[keep],y[keep],e[keep]); g,P,ph,w=best(o); r=best(o,1); S.append(dict(kic=k,it=it,gain=g,P=P,phase=ph,dur=w,rise=r[0],rise_P=r[1],lv=lv))
            if g<1.4*lv: break
            keep&=np.abs((t/P-ph+.5)%1-.5)*P>w*.75
            if keep.sum()<.6*len(t): break
        n+=1
    for x,p in ((S,OUT),(N,NUL)):
        if x: pd.DataFrame(x).to_csv(p,mode="a",header=not os.path.exists(p),index=False)
    print(os.path.basename(f),"stars",n,round(time.time()-T0),"s",flush=True)
print("SEARCH DONE")
