"""Join IRIS quarter files: flatten each quarter with a running median, drop isolated single-cadence spikes (up or down alike), scale errors per quarter."""
import glob,numpy as np,pandas as pd
from astropy.io import fits
def raw(k):
    out=[]
    for f in sorted(glob.glob(f"../data/iris/*{k:09d}-q*_lc.fits")):
        d=fits.open(f)[1].data; t=np.asarray(d["TIME"],float); y=np.asarray(d["FLUX"],float); g=np.isfinite(t)&np.isfinite(y)&(y!=0)
        if g.sum()>500: out.append((int(f.split("-q")[1][:2]),t[g],y[g]))
    return out
def flat(t,y,win=1.5):
    y=y/np.median(y); s=np.r_[0,np.where(np.diff(t)>.4)[0]+1,len(t)]; z=np.full(len(t),np.nan); n=int(round(win*48.94))|1
    for a,b in zip(s[:-1],s[1:]):
        if b-a<30: continue
        m=pd.Series(y[a:b]).rolling(n,center=True,min_periods=12).median().values; m=pd.Series(m).rolling(9,center=True,min_periods=1).mean().values; z[a:b]=y[a:b]/m-1; z[a:a+6]=np.nan; z[b-3:b]=np.nan
    k=np.isfinite(z); t,z=t[k],z[k]; sg=1.4826*np.median(abs(z)); nb=np.r_[z[1],(z[:-2]+z[2:])/2,z[-2]]; j=(abs(z)>5*sg)&(abs(nb)<2.5*sg); return t[~j],z[~j],sg
def join(R,win=1.5):
    T,Z,E,Q=[],[],[],[]
    for q,t,y in R:
        a,z,sg=flat(t,y,win); T.append(a);Z.append(z);E.append(np.full(len(a),max(sg,2e-5)));Q.append(np.full(len(a),q))
    return map(np.concatenate,(T,Z,E,Q))
