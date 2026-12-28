# own1.py: my own estimator from the light curves. In: ../lc/*.parquet (raw transits), ../deep/work2.parquet (only parameters and sample flags). Out: own.parquet
# pair difference = non-overlapping same-visit pairs only (each transit used once), plain median |d| (MAD), no weights; G, BP, RP
import glob,numpy as np,pandas as pd
H='../'; keep=set(pd.read_parquet(H+'deep/work2.parquet',columns=['source_id']).source_id); R=[]; seen=set()
for f in sorted(glob.glob(H+'lc/*.parquet')):
    d=pd.read_parquet(f,columns=['source_id','t','g','bp','rp','nobs']); d=d[d.source_id.isin(keep)&~d.source_id.isin(seen)]
    if not len(d): continue
    seen|=set(d.source_id); d=d.drop_duplicates(['source_id','t']).sort_values(['source_id','t'])
    for i,q in d.groupby('source_id'):
        t=q.t.values; g=q.g.values.astype(float); b=q.bp.values.astype(float); r=q.rp.values.astype(float); k=0; P=[]
        while k<len(t)-1:
            if t[k+1]-t[k]<.5: P.append(k); k+=2
            else: k+=1
        P=np.array(P,int); n=len(P)
        if n<6: continue
        x=g[P+1]-g[P]; m=np.median(np.abs(x)); xb=b[P+1]-b[P]; xr=r[P+1]-r[P]; ok=np.isfinite(xb)&np.isfinite(xr)
        R.append((i,n,1.4826*m/np.sqrt(2)*1000,np.sqrt(np.mean(np.clip(x,-5*1.4826*m,5*1.4826*m)**2)/2)*1000,np.median(g),np.median(np.abs(xb[ok]))*1048.4 if ok.sum()>5 else np.nan,np.median(np.abs(xr[ok]))*1048.4 if ok.sum()>5 else np.nan,np.median(t[P+1]-t[P])*1440,np.cov(xb[ok],xr[ok])[0,1]/2*1e6 if ok.sum()>5 else np.nan))
r=pd.DataFrame(R,columns='source_id np madg rmsg gm madbp madrp dtmin covbr'.split()); r.to_parquet('own.parquet'); print(len(r),r.describe().round(2).to_string())
