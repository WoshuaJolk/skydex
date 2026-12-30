"""Glitch-proof input for the searches: drop moments where many stars jump together, raise errors where a star is locally noisy, limit single points to +-4 errors."""
import glob,os,numpy as np,pandas as pd
B=2*.0204335; MASK="../data/glitch_mask.npy"
def makemask(lim=.06):
    hi={};lo={};al={}
    H=np.zeros((3,60000))
    for f in sorted(glob.glob("../data/prep/c*.npz")):
        d=np.load(f); i=np.floor(d["t"]/B).astype(int); r=d["y"]/d["e"]; H[0]+=np.bincount(i,minlength=60000)[:60000]; H[1]+=np.bincount(i,r>3.5,minlength=60000)[:60000]; H[2]+=np.bincount(i,r<-3.5,minlength=60000)[:60000]
    n=np.maximum(H[0],1); bad=((H[1]+H[2])/n>lim)&(H[0]>50); wide=bad|np.roll(bad,1)|np.roll(bad,-1); np.save(MASK,wide); print("moments hidden: %.1f%% of those with data (typical share of jumping stars %.3f)"%(100*wide[H[0]>50].mean(),np.median(((H[1]+H[2])/n)[H[0]>50]))); return wide
def clean(t,y,e,q,mask=None,local=True,cap=4.):
    k=np.ones(len(t),bool) if mask is None else ~mask[np.floor(t/B).astype(int)]; t,y,e,q=t[k],y[k],e[k].copy(),q[k]
    if local:   # running scatter over about 3 days, never below the quarter's own error
        s=pd.Series(np.minimum(np.abs(y),6*e)); m=1.4826*s.rolling(73,center=True,min_periods=15).median(); a=1.2533*s.rolling(73,center=True,min_periods=15).mean(); e=np.maximum(e,np.nan_to_num(np.maximum(m,a).values,nan=0))
    return t,np.clip(y,-cap*e,cap*e),e,q
