"""A small spectral sanity check. Read coadd rows cached by spectra.py."""
from pathlib import Path
import numpy as np
import pandas as pd

def sn(data,cam,line,z,half=100,shift=0):
    wave,flux,iv,mask=[data[cam+'_'+k] for k in ['WAVELENGTH','FLUX','IVAR','MASK']]
    v=(wave/(line*(1+z)*(1+shift/299792.458))-1)*299792.458
    valid=(iv>0)&(mask==0)&np.isfinite(flux)
    center=np.abs(v)<=half
    side=(np.abs(v)>250)&(np.abs(v)<550)&valid
    if (center&valid).sum()<4 or (center&~valid).any() or min((side&(v<0)).sum(),(side&(v>0)).sum())<6:return np.nan
    X=np.stack([np.ones_like(v),v],axis=1)
    w=X[side].T*iv[side]
    cov=np.linalg.inv(w@X[side])
    beta=cov@(w@flux[side])
    u=X[center].sum(axis=0)
    num=flux[center].sum()-u@beta
    return num/np.sqrt(np.sum(1/iv[center])+u@cov@u)

def measure(b):
    rows=[]
    for x in b.itertuples():
        data=dict(np.load(Path('spec')/f'{x.targetid}.npz'))
        z=1420.405752/x.freq-1
        h=[sn(data,'R',6564.61,z,half) for half in [80,100,150]]
        hb=sn(data,'B',4862.68,z)
        n=sn(data,'R',6585.27,z)
        o=sn(data,'B',5008.24,z)
        placebo=[sn(data,'R',6564.61,z,shift=t) for t in [-2600,-2000,-1500,1600,2100,2600]]
        rows.append([x.ID_FASHI,*h,hb,n,o,*placebo])
    return pd.DataFrame(rows,columns='ID_FASHI ha80 ha100 ha150 hb nii oiii shift_m2600 shift_m2000 shift_m1500 shift_p1600 shift_p2100 shift_p2600'.split())
if __name__=='__main__':
    b=pd.read_csv('catalog.csv').query('flag==1')
    out=measure(b)
    out.round(4).to_csv('lines.csv',index=False)
