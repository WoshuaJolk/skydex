"""Astrometry and mission-response photometry from attached numerical pixels."""
from pathlib import Path
from functools import lru_cache
import json,hashlib
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from astropy.coordinates import SkyCoord
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
from scipy.special import ndtr
base=Path(__file__).resolve().parent
meta=json.loads((base/'observation.json').read_text())
g='250118B'
tx,ty=154,494
tag=meta['tag']
trigger=meta['trigger_utc']
targets={g:(tx,ty)}
detector=WCS(fits.Header.fromtextfile(base/'detector-wcs.txt'))
def load(name,**kwargs):return pd.read_csv(base/name,**kwargs)
def check(condition,message):
    if not condition:raise ValueError(message)
def same(a,b,tol,message):
    if not np.allclose(a,b,atol=tol,rtol=0.,equal_nan=True):
        raise ValueError(message+' max error '+str(np.max(abs(np.asarray(a)-np.asarray(b)))))
def frame_data():
    z=load('frames.csv')
    d=z.iloc[:,3:].to_numpy(dtype=np.float32).reshape(len(z),meta['w'],meta['w'])
    return z.k.to_numpy(),d
def sector():
    return pd.concat([load(f'sector-{i}.csv') for i in range(1,4)],ignore_index=True)
def mad(x,axis=None):
    return 1.482602218*np.nanmedian(abs(x-np.nanmedian(x,axis=axis,keepdims=True)),axis=axis)
def gaussian(x,y,sx=.55,sy=.53):
    def enc(u,s):return ndtr((u+.5)/s)-ndtr((u-.5)/s)
    return enc(x,sx)*enc(y,sy)
@lru_cache(maxsize=1)
def tiles(g):
    out=[]
    for path in sorted(base.glob('prf-*.csv')):
        keys=path.stem.split('-')
        im=np.loadtxt(path,delimiter=',')
        same(im.reshape(13,9,13,9).sum((0,2)),1.,1.e-6,'PRF normalization')
        out.append((float(keys[2]),float(keys[1]),im))
    check(len(out)==4,'Expected four calibration grids')
    return out
class PRF:
    def __init__(self,g,x,y):
        h=tiles(g)
        ux=np.unique([v[0] for v in h]);uy=np.unique([v[1] for v in h])
        w=np.array([(1.-abs(x+1.-u)/np.ptp(ux))*(1.-abs(y+1.-v)/np.ptp(uy)) for u,v,z in h])
        assert abs(w.sum()-1.)<1.e-5 and (w>=0).all()
        self.im=sum(z*a for (u,v,z),a in zip(h,w))
    def __call__(self,u,v):
        return map_coordinates(self.im,[58.+9.*v,58.+9.*u],order=1,mode='constant',cval=0.)

def fitprf(z,resp,noise=None,blend=None,x0=0.,y0=0.,radius=1.1):
    m=len(z)//2;v,u=np.mgrid[-m:m+1,-m:m+1].reshape(2,-1)
    f=z.ravel().astype(float)
    n=np.ones_like(f) if noise is None else noise.ravel().astype(float)
    plane=np.column_stack([np.ones_like(u),u,v])
    if blend is not None:
        # A fitted coefficient per Gaia-predicted blend map, with a Gaussian
        # penalty at scale one. This is only for comparison stars.
        plane=np.column_stack([plane,blend.ravel()])
    def model(p,ret=False):
        response=resp(u-p[0],v-p[1])
        b=np.column_stack([response,plane])
        a=b/n[:,None];y=f/n
        if blend is not None:
            a=np.vstack([a,[0.,0.,0.,0.,4.]])
            y=np.r_[y,4.]
        c=np.linalg.lstsq(a,y,rcond=1.e-8)[0]
        e=y-a@c
        return (response,b,c,e) if ret else e
    ans=least_squares(model,[x0,y0],bounds=([-radius,-radius],[radius,radius]),max_nfev=80,ftol=1.e-9,xtol=1.e-9)
    p,b,c,e=model(ans.x,True)
    cov=np.linalg.pinv(ans.jac.T@ans.jac)
    ampvar=np.linalg.pinv((b/n[:,None]).T@(b/n[:,None]))[0,0]
    res=f-b@c
    return dict(fx=ans.x[0],fy=ans.x[1],ex=np.sqrt(cov[0,0]),ey=np.sqrt(cov[1,1]),covxy=cov[0,1],
                flux=c[0],amp_sigma=np.sqrt(ampvar),chi=e@e,df=len(e)-b.shape[1]-2,
                blendcoef=c[-1] if blend is not None else np.nan,sky=c[1],success=ans.success,
                rms=np.sqrt(np.mean(res**2)),frac_rms=np.linalg.norm(res)/np.linalg.norm(p*c[0]))

def images(stamps,scheme=0):
    odd=stamps[...,1:10:2,:].mean(-2);even=stamps[...,:10:2,:].mean(-2)
    pre=np.stack([odd,even] if scheme==0 else [even,odd],axis=-2)
    post=np.stack([stamps[...,10,:],stamps[...,11:,:].mean(-2)],axis=-2)
    var=(np.maximum(post,0.)/158.4+.54)*np.array([1.,.25])[:,None]+(np.maximum(pre,0.)/158.4+.54)/5.
    return post-pre,var
class Joint:
    def __init__(self,g,x,y,r=3,method='prf',quadratic=False):
        self.x=x;self.y=y;self.mask=(abs(x)<=r)&(abs(y)<=r)
        tx,ty=targets[g][-2:]
        self.start=np.array([.31,.65])
        self.response=PRF(g,tx,ty)
        cols=[np.ones_like(x),x,y]
        if quadratic:cols.extend([x*x,x*y,y*y])
        self.B=np.column_stack(cols)[self.mask]
        self.r=r
    def profile(self,xy):
        return self.response(self.x-xy[0],self.y-xy[1])
    def measure(self,z,v,channels=(0,1),near=None,mode='fit'):
        f=z[list(channels)][:,self.mask];e=np.sqrt(v[list(channels)][:,self.mask])
        y=(f/e).astype(float)
        def cost(pos,record=False):
            p=self.response(self.x[self.mask]-pos[0],self.y[self.mask]-pos[1])
            design=np.column_stack([p,self.B])
            resid=[];amp=[];ampvar=[]
            for i in range(len(f)):
                A=design/e[i,:,None]
                c=np.linalg.lstsq(A,y[i],rcond=1.e-8)[0]
                resid.append(y[i]-A@c)
                if record:
                    amp.append(c[0]);ampvar.append(np.linalg.pinv(A.T@A)[0,0])
            res=np.concatenate(resid)
            return (res,float(res@res),amp,np.sqrt(ampvar)) if record else res
        if mode=='fixed':return cost(near,True)
        ans=least_squares(cost,self.start if near is None else near,bounds=([-1.25,-1.25],[1.25,1.25]),
                       max_nfev=60,ftol=1.e-8,xtol=1.e-8)
        res,chi,amps,errs=cost(ans.x,True)
        cov=np.linalg.pinv(ans.jac.T@ans.jac)
        return dict(ux=ans.x[0],uy=ans.x[1],ex=np.sqrt(cov[0,0]),ey=np.sqrt(cov[1,1]),exy=cov[0,1],
             converged=ans.success,chi=chi,ndof=len(res)-len(f)*(1+self.B.shape[1])-2,
             first=amps[0] if 0 in channels else np.nan,tail=amps[-1] if 1 in channels else np.nan,
             se0=errs[0] if 0 in channels else np.nan,se1=errs[-1] if 1 in channels else np.nan)

wcs=detector
out=base
def stamps():
    k,f=frame_data()
    series=load('frames.csv')
    yy,xx=np.indices(f.shape[1:])
    x=xx.ravel()+meta['x0']-tx;y=yy.ravel()+meta['y0']-ty
    return f.reshape(len(f),-1).astype(float),series.quality.to_numpy(),series.dt.to_numpy(),x,y,int(np.where(k==0)[0][0])
