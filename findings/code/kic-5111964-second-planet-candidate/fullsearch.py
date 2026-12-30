"""Blind search of every prepared star: 4 noise-only versions for its own false-alarm level, then up to 4 signals removed one after another. Graphics card."""
import glob,os,time,numpy as np,pandas as pd
from fastbox import scan,best
OUT="../data/full_signals.csv"; NUL="../data/full_noise.csv"; done=set(pd.read_csv(NUL).kic) if os.path.exists(NUL) else set(); T0=time.time(); n=0
for f in sorted(glob.glob("../data/prep/c*.npz")):
    d={k:v for k,v in np.load(f).items()}; S=[];N=[]
    for s,k in enumerate(d["kic"]):
        if k in done: continue
        a,b=d["start"][s],d["start"][s+1]; t,y,e,q=(d[x][a:b].astype(float) for x in "tyeq"); rng=np.random.default_rng(int(k)); row=dict(kic=int(k),nq=int(d["nq"][s]),points=b-a)
        for i in range(4):
            z=y.copy()
            for u in np.unique(q):
                j=np.where(q==u)[0]; z[j]=np.roll(z[j],rng.integers(100,max(101,len(j)-100)))
            o=scan(t,z,e); row[f"d{i}"]=best(o)[0]; row[f"r{i}"]=best(o,1)[0]
        lv=np.mean([np.median([row[f"{c}{i}"] for i in range(4)]) for c in "dr"]); row["lv"]=lv; N.append(row); keep=np.ones(len(t),bool)
        for it in range(4):
            o=scan(t[keep],y[keep],e[keep]); g,P,ph,w=best(o); r=best(o,1); S.append(dict(kic=int(k),it=it,gain=g,P=P,phase=ph,dur=w,rise=r[0],rise_P=r[1],lv=lv))
            if g<1.7*lv: break
            keep&=np.abs((t/P-ph+.5)%1-.5)*P>w*.75
            if keep.sum()<.6*len(t): break
        n+=1
    if N:
        for x,p in ((S,OUT),(N,NUL)): pd.DataFrame(x).to_csv(p,mode="a",header=not os.path.exists(p),index=False)
    print(os.path.basename(f),"stars",n,round(time.time()-T0),"s",flush=True)
print("SEARCH DONE")
