"""Periodicity of many stars: joint floating-mean Lomb-Scargle of all ZTF bands (band medians removed, 5-sigma clip), ceiling from shuffles inside each band. usage: lsmany.py <csv with TARGETID,role> <out.csv> [fmin fmax]"""
import sys,json,os,numpy as np,pandas as pd
from astropy.timeseries import LombScargle
def load(t,clip=5):
    o=f'data/ztf/{int(t)}.json'
    if not os.path.exists(o): return None
    j=json.load(open(o)); T,M,E,B=[],[],[],[]
    for k,v in j.items():
        m=np.array([[x['mjd'],x['mag'],x['magerr']] for x in v['lc']])
        if len(m)<20: continue
        y=m[:,1]-np.median(m[:,1]); s=1.4826*np.median(np.abs(y)); g=np.abs(y)<max(clip*s,.02); T.append(m[g,0]); M.append(y[g]); E.append(np.hypot(m[g,2],.008)); B+=[v['meta']['filter']]*g.sum()
    return None if not T else (np.concatenate(T),np.concatenate(M),np.concatenate(E),np.array(B))
if __name__=='__main__':
    d=pd.read_csv(sys.argv[1]); f0,f1=(float(x) for x in sys.argv[3:5]) if len(sys.argv)>4 else (.05,8.); R=[]
    for s in d.itertuples():
        q=load(s.TARGETID)
        if q is None or len(q[0])<80: R.append(dict(TARGETID=s.TARGETID,n=0 if q is None else len(q[0]))); continue
        t,m,e,b=q; f=np.arange(f0,f1,.2/(t.max()-t.min())); bad=np.zeros(len(f),bool)
        for k in range(0,9): bad|=np.abs(f-k)<.012
        P=LombScargle(t,m,e).power(f,method='fast',assume_regular_frequency=True); P[bad]=0; r=np.random.default_rng(3); mx=[]
        for _ in range(6):
            i=np.arange(len(t))
            for x in np.unique(b): u=np.flatnonzero(b==x); i[u]=r.permutation(u)
            p=LombScargle(t,m[i],e[i]).power(f,method='fast',assume_regular_frequency=True); p[bad]=0; mx.append(p.max())
        k=P.argmax(); a={}
        for x in ('zg','zr','zi'):
            u=b==x
            if u.sum()>40: c=np.c_[np.ones(u.sum()),np.cos(2*np.pi*f[k]*t[u]),np.sin(2*np.pi*f[k]*t[u])]; w=1/e[u]; h=np.linalg.lstsq(c*w[:,None],m[u]*w,rcond=None)[0]; a['a_'+x]=np.hypot(h[1],h[2])
        R.append(dict(TARGETID=s.TARGETID,n=len(t),P=1/f[k],pw=P[k],ceil=np.median(mx),cmax=max(mx),ratio=P[k]/np.median(mx),rms=1.4826*np.median(np.abs(m)),err=np.median(e),**a))
    R=pd.DataFrame(R).merge(d,on='TARGETID'); R.to_csv(sys.argv[2],index=False); ok=R[R.n>=80]
    if 'role' in ok: print(ok.groupby('role').apply(lambda x: pd.Series(dict(n=len(x),ratio15=(x.ratio>1.5).sum(),ratio2=(x.ratio>2).sum(),ratio3=(x.ratio>3).sum(),ratio5=(x.ratio>5).sum(),med=x.ratio.median()))).round(2).to_string())
