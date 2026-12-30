import extract
from pathlib import Path
from acquisition import fname
import pandas as pd,numpy as np,hashlib
work=Path('.')
tags=['jw07814002005-a2','jw07814002009-b3']
from astropy.io import fits
from astropy.wcs import WCS
from scipy.interpolate import RectBivariateSpline
from scipy.signal import fftconvolve
from scipy.ndimage import map_coordinates
import hashlib
def inpre():
    b=work
    d=pd.read_csv(b/'future.csv')
    d=d[d.tag==tags[1]].sort_values(['rho','mjd'])
    assert d.inside.all() and not d.already.any() and not d.searched.any()
    return d
def offsets(spacing=.125):
    n=int(26/spacing)
    Y,X=np.mgrid[-n:n+1,-n:n+1]*spacing
    R=np.hypot(X,Y)
    sel=(R>=4)&(R<=26)
    return np.vstack([[0,0],np.column_stack([X[sel],Y[sel]])])
def noise(a):
    sig=np.nanmedian(a[::4,::4])
    return sig,1.4826*np.nanmedian(np.abs(a[::4,::4]-sig))
def filtered(r):
    with fits.open(fname(r.obs_id)) as h:
        w=WCS(h[1].header);im=h[1].data
        p,k,*_=extract.trail(w,r,h[1].header)
        m,sd=noise(im)
        U=np.isfinite(im)
        grid=np.where(U,np.clip((im-m)/sd,-12,12),0.).astype('f4')
        P=fftconvolve(grid,k,mode='same')
        P-=np.median(P[::4,::4])
        P/=noise(P)[1]
        V=fftconvolve(U.astype('f4'),p,mode='same')
    return w,P,V
def proj(w,c):
    # Auxiliary WCS interpolation, verified on a finer non-aligned grid
    xy=np.arange(-30,31,1.5)
    Y,X=np.meshgrid(xy,xy,indexing='ij')
    u,v=w.all_world2pix(c[0]+X/c[2],c[1]+Y/3600.,0,quiet=True)
    sx=RectBivariateSpline(xy,xy,u);sy=RectBivariateSpline(xy,xy,v)
    yy,xx=(np.mgrid[-26:26:.62,-26:26:.62]+.092)
    a,b=w.all_world2pix(c[0]+xx/c[2],c[1]+yy/3600.,0,quiet=True)
    delta=np.hypot(a-sx.ev(yy,xx),b-sy.ev(yy,xx)).max()
    assert delta<.004
    return sx,sy,delta
def check():
    f=inpre();d=pd.read_csv(work/'aligned.csv')
    ref=d[~d.long].iloc[0]
    A=d[(~d.long)&(d.source==tags[1])].sort_values('mjd')
    assert set(f.obs_id)==set(A.obs_id)
    n=12;rho=f.rho.unique();k=len(rho)
    D=offsets();L=len(D)
    coord=f[['ra','de']].values.reshape(k,n,2)
    cen=coord.mean(axis=(0,1));c=3600*np.cos(np.radians(cen[1]));r0=(coord-cen)*[c,3600.]
    reverse=2*r0.mean(axis=1)[:,None,:]-r0
    fixed=np.repeat(r0.mean(axis=1)[:,None,:],n,axis=1)
    # No WCS translation is primary, the field-tied solution is diagnostic.
    sums=np.zeros((4,k,L),'f4');usable=np.zeros_like(sums,'u1')
    tot=np.zeros_like(sums,'u1');size=np.zeros_like(sums,'u1')
    peak=[];delta=[]
    for j,r in enumerate(A.itertuples()):
        w,M,V=filtered(r)
        sx,sy,err=proj(w,[*cen,c]);delta.append(err)
        dv=np.array([r.d_e-ref.d_e,r.d_n-ref.d_n])
        # Each trial has a fixed offset from the line of sight. A first-order
        # WCS displacement is sufficient here, check residual second derivative.
        z=np.stack([r0[:,j],r0[:,j]+dv,reverse[:,j],fixed[:,j]])
        x=D[:,0];y=D[:,1]
        px=sx.ev(y,x);py=sy.ev(y,x)
        J=np.array([[sp.ev(y,x,dx=a,dy=b) for a,b in [(0,1),(1,0)]] for sp in (sx,sy)])
        pred=np.zeros((4,k))
        for m,u in enumerate(z):
            for h,(du,dv) in enumerate(u):
                U=px+J[0,0]*du+J[0,1]*dv
                W=py+J[1,0]*du+J[1,1]*dv
                dif=np.hypot(U[::723]-sx.ev(y[::723]+dv,x[::723]+du),W[::723]-sy.ev(y[::723]+dv,x[::723]+du)).max()
                assert dif<.003,dif
                F=map_coordinates(M,[W,U],order=1,mode='constant',cval=0)
                cov=map_coordinates(V,[W,U],order=1,mode='constant',cval=0)
                valid=cov>=.85
                sums[m,h]+=np.where(valid,np.clip(F,-5,5),0.)
                usable[m,h]+=valid;tot[m,h]+=(F>0)&valid;size[m,h]+=(F>=2)&valid
                pred[m,h]=F[0] if valid[0] else np.nan
        peak.append(pred)
        print(j,round(err,7),np.round(pred[:,k//2],2),flush=True)
    Q=sums/np.sqrt(n)
    print('usable',usable[:,:,0],flush=True)
    # Keep fully covered trajectories only. Each tube contributes the best eligible trial.
    Q[usable<n]=-np.inf
    good=(usable.max(axis=1)==n).all(axis=0)
    assert good[0]
    H=np.stack(peak,axis=2)
    tab=[];summ=[];out={"east":D[good,0],"north":D[good,1]}
    for m,label in enumerate(['forward','registered','reverse','static']):
        win=Q[m][:,good].argmax(axis=0);ii=np.flatnonzero(good)
        z=Q[m,win,ii]
        out[label]=z;out[label+'_rho']=win;out[label+'_pos']=tot[m,win,ii];out[label+'_two']=size[m,win,ii]
        row=dict(mode=label,rho=rho[win[0]],score=z[0],positive=tot[m,win[0],0],high=size[m,win[0],0],controls=len(z)-1,median=np.median(z[1:]),best=z[1:].max(),pct99=np.quantile(z[1:],.99),ge=(z[1:]>=z[0]).sum(),wcs=max(delta))
        summ.append(row)
        for h,u in enumerate(rho):
            hh=dict(mode=label,rho=u,score=Q[m,h,0],positive=tot[m,h,0],high=size[m,h,0])
            for i in range(n):hh['frame%d'%(i+1)]=H[m,h,i]
            tab.append(hh)
    np.savez_compressed(work/'holdout_control.npz',**out)
    pd.DataFrame(summ).to_csv(work/'holdout_summary.csv',index=False)
    pd.DataFrame(tab).to_csv(work/'holdout_frames.csv',index=False)
    print(pd.DataFrame(summ).round(5).to_string(index=False))
if __name__=='__main__':check()
