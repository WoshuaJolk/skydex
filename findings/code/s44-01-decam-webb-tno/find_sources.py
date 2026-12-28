"""Fit a shifted PSF, a pedestal, and a width perturbation to both signs of the detected differences."""
from matching import *
def addshape(rec,minsig=4.25):
 d,s,tpl,w,kernel,meta=rec
 a=peaks(*rec,cutoff=minsig)
 if len(a)==0:return a
 x,y=a.x.to_numpy(),a.y.to_numpy()
 r=6
 off=np.arange(-r,r+1)
 oy,ox=np.meshgrid(off,off,indexing='ij')
 idx=(ox**2+oy**2)<=(r+.5)**2
 xg=ox[idx];yg=oy[idx]
 p=kernel.astype('f8')/kernel[11,11]
 # Relative change in width computed as first order response at fixed peak.
 gy,gx=np.gradient(p)
 k=np.stack([p,-gx,-gy,-(np.arange(-11,12)[None,:]*gx+np.arange(-11,12)[:,None]*gy),np.ones_like(p)])
 B=k[:,11+yg,11+xg]
 z=d[y[:,None]+yg,x[:,None]+xg].astype('f4')
 fit=z@np.linalg.pinv(B)
 amp,u,v,wide,sky=fit.T
 eps=1e-6+np.abs(amp)
 residual=z-fit@B
 rms=np.sqrt(np.mean(residual**2,axis=1))/eps
 mag=meta['magzero']-2.5*np.log10(eps/kernel[11,11])
 normz=np.sqrt(meta['sigma']**2+.10*meta['ratio']*np.abs(a.background.values)+(.013*meta['ratio']*a.background.values)**2)
 # Compare core to wings through first-order width. Strong cosmic rays yield negative widths.
 xy=cross(x+u/amp,y+v/amp)
 ra,de=w.all_pix2world(xy,0).T
 a['fx'],a['fy']=xy.T;a['ra']=ra;a['dec']=de
 a['fsn']=amp/normz
 a['fitmag']=mag
 a['width']=wide/amp;a['offset']=np.hypot(u,v)/eps;a['rms']=rms
 a['sky']=sky/normz
 a['peakratio']=a.amp/amp
 a['sharper']=np.abs(a.background.values*meta['ratio'])/eps
 # Preserve loose shapes for alternative checks.
 a['good']=(a.width>-.19)&(a.width<.26)&(a.offset<1.08)&(a.rms<.10+.92/abs(a.fsn))&(a.peakratio.between(.68,1.31))&(abs(a.sky)<4.2)&(a.sharper<5)
 return a
def recovery(fake,w,a):
 fake=nearby(w,fake)
 if not len(fake):return fake
 xy=w.all_world2pix(fake[['ra','dec']].to_numpy(),0)
 z=fake.copy();z[['x','y']]=xy
 z=z[z.x.between(16,2029)&z.y.between(16,4077)].copy()
 b=a[a.sc>0].reset_index(drop=True) if len(a) else a
 if len(z)==0:return z
 if not len(b):z['sep']=9999;z['good']=False;z['fsn']=0;return z
 dist,i=cKDTree(b[['fx','fy']].fillna(0).to_numpy()).query(z[['x','y']].to_numpy())
 z['sep']=dist
 for col in ('sc','fsn','good','width','rms','offset','sharper','sky','fitmag','peakratio'):
    z[col]=b[col].values[i]
 return z
