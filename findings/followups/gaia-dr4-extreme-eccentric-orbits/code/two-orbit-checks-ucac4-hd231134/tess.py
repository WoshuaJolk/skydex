"""Extract target flux from TESS pixels with simultaneous fits to the field."""
from pathlib import Path
import re
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
def response(det):
    cam,ccd,x,y=det
    fs={}
    for p in Path('.').glob(f'tess*-prf-{int(cam)}-{int(ccd)}-row*-col*.fits'):
        r,c=map(int,re.search('row([0-9]+)-col([0-9]+)',p.name).groups())
        fs[c,r]=p
    xl=max(c for c,r in fs if c<x)
    xh=min(c for c,r in fs if c>x)
    yl=max(r for c,r in fs if r<y)
    yh=min(r for c,r in fs if r>y)
    a=0
    for c in (xl,xh):
        for r in (yl,yh):
            a=a+fits.getdata(fs[c,r])*(1-abs(c-x)/(xh-xl))*(1-abs(r-y)/(yh-yl))
    return a


sectors=[12,13,39,66,93,103,104]

def reduce(s):
    z=np.load(f's{s}.npz')
    t=z['t']
    valid=z['n']>=np.median(z['n'])/2
    t=t[valid]
    im=z['im'][valid]
    assert np.isfinite(im).all()
    x,y=z['xy']
    yy,xx=np.indices(im.shape[1:])
    r=np.hypot(xx-x,yy-y)
    prf=response(z['det'])
    f=pd.read_csv("field.csv")
    origin=(265.539043,-56.025933)
    dt=(np.median(t)-936.875)/365.25
    en=np.stack(((f.ra-origin[0])*3600*np.cos(np.deg2rad(origin[1])),(f.dec-origin[1])*3600),axis=1)+dt*.001*f[['pmra','pmdec']].fillna(0).values
    order=np.argsort(np.linalg.norm(en,axis=1))
    rel=en[order]@np.linalg.inv(z['jac']).T
    assert f.source_id.values[order[0]]==5919612377352627328
    sel=(np.linalg.norm(rel,axis=1)<5.7)&(f.phot_g_mean_mag.values[order]<16.)
    pos=rel[sel]+[x,y]
    ap=r<5.5
    X,Y=xx[ap],yy[ap]
    sky=np.stack([np.ones_like(X),X-x,Y-y],axis=1)
    def design(dxy):
        p=pos+dxy
        return np.column_stack((map_coordinates(prf,[58+9*(Y[:,None]-p[:,1]),58+9*(X[:,None]-p[:,0])],order=1),sky))
    a=im[:,ap]
    m=np.median(a,axis=0)
    def resid(dxy):
        X=design(dxy)
        return m-X@np.linalg.lstsq(X,m,rcond=None)[0]
    shift=least_squares(resid,[0.,0.],loss='soft_l1',f_scale=15.,bounds=(-.5,.5)).x
    M=design(shift)
    W=np.linalg.pinv(M)
    fit=a@W.T
    base=np.median(fit[:,0])
    assert base>0
    # Nuisance regressors drawn from distant pixels without using the period.
    outer=im[:,r>5.75]
    h=outer-np.median(outer,axis=0)
    h/=np.maximum(1,np.median(np.abs(h),axis=0))
    h=h@np.linalg.eigh(h.T@h)[1][:,-5:]
    h/=np.std(h,axis=0)
    seg=np.cumsum(np.r_[False,np.diff(t)>.4])
    use=np.bincount(seg)[seg]>=48
    t=t[use]
    columns=[]
    for j in np.unique(seg[use]):
        k=(seg[use]==j)
        columns.extend([k.astype(float),k*(t-t[k].mean())])
    Q=np.linalg.qr(np.column_stack(columns+[h[use]]))[0]
    flux=fit[use,0]/base
    detrended=flux-Q@(Q.T@flux)
    # Avoid a model-dependent correction of the absolute light level.
    tcb=Time(t+2457000,format='jd',scale='tdb').tcb.jd-2457936.875
    print(s,len(t),np.round(shift,3),np.round(np.median(fit,axis=0)[:4],1),round(np.linalg.cond(M),1),round(np.std(resid(shift)),1),round(np.median(abs(detrended))*1.4826,5))
    np.savez(f'fit{s}.npz',time=tcb,projection=Q,M=M,W=W,xy=pos[0]+shift,base=base,flux=flux,resid=detrended,prf=prf,X=xx[ap],Y=yy[ap],shift=shift)
    return pd.DataFrame(h[use],columns=['c1','c2','c3','c4','c5'])
if __name__=="__main__":
    pd.concat([reduce(s) for s in sectors]).to_csv("nuisance.csv",float_format="%.7f",index=False)
