import numpy as np
LAM=np.arange(3640.,9850.,2.0)
def rebin(w,f,iv):
    i=np.floor((w-LAM[0]+1)/2).astype(int); k=(i>=0)&(i<len(LAM))&(iv>0)&np.isfinite(f); s=np.bincount(i[k],iv[k],len(LAM)); return np.where(s>0,np.bincount(i[k],iv[k]*f[k],len(LAM))/np.where(s>0,s,1),0),s
