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
g='230309A'
targets={g:(800,1660)}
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
        self.start=np.array([.1,.0]) if g=='230309A' else np.array([.31,.65])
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
def field():
    q=load('gaia.csv',dtype={'source_id':str})
    dt=Time(meta['trigger_utc'],scale='utc').jyear-q.ref_epoch
    q['rae']=q.ra+q.pmra.fillna(0.)*dt/(3.6e6*np.cos(np.deg2rad(q.dec)))
    q['dee']=q.dec+q.pmdec.fillna(0.)*dt/3.6e6
    q['x'],q['y']=detector.all_world2pix(q.rae.to_numpy(),q.dee.to_numpy(),0)
    b=q.bp_rp.fillna(1.).clip(-.2,3.5)
    q['tmag']=q.phot_g_mean_mag-.00522555*b**3+.0891337*b**2-.633923*b+.0324473
    q['prediction']=10**((20.44-q.tmag)/2.5)
    return q
def calibrate():
    # The anchor list was selected with Gaussian fits. It is fixed throughout
    # the PRF fit. First fit a plane, then estimate the local Gaia blends.
    q=field();gaia=q.set_index('source_id')
    stars=load('star-pixels.csv',dtype={'source_id':str})
    results=None
    for blend in [False,True]:
        if blend:
            dx=results.dx.median();dy=results.dy.median()
            gain=10**((results.zp.median()-20.44)/2.5)
        data=[]
        for r in stars.itertuples(index=False):
            a=gaia.loc[r.source_id]
            img=np.array(r[3:],dtype=np.float32).astype(float).reshape(5,5)
            noise=np.sqrt(.54+np.maximum(img,0.)/158.4)
            response=PRF(g,a.x,a.y)
            y,x=np.mgrid[-2:3,-2:3];bg=None
            if blend:
                others=q[(q.source_id!=r.source_id)&(abs(q.x-r.x)<=5.5)&(abs(q.y-r.y)<=5.5)]
                bg=np.zeros_like(img)
                for star in others.itertuples(index=False):
                    if np.isfinite(star.prediction):
                        bg+=star.prediction*gain*response(x+r.x-star.x-dx,y+r.y-star.y-dy)
            solution=fitprf(img,response,noise,bg,a.x-r.x,a.y-r.y)
            flux=solution['flux']
            data.append(dict(source_id=r.source_id,dx=r.x+solution['fx']-a.x,dy=r.y+solution['fy']-a.y,
                       flux=flux,zp=a.tmag+2.5*np.log10(flux)))
        results=pd.DataFrame(data)
    expected=load('stars.csv',dtype={'source_id':str})
    check((results.source_id==expected.source_id).all(),'Anchor order')
    same(results[['dx','dy','zp']],expected[['dx','dy','zp']],.00008,'Reference fit')
    return results
def polar_pixel(ra,de,nside=2048):
    # HEALPix RING scheme, south polar cap. Check the regime explicitly.
    z=np.sin(np.deg2rad(de))
    check(z< -2./3.,'Expected southern polar cap')
    t=(ra%360.)/90.;u=t-np.floor(t)
    rho=nside*np.sqrt(3.*(1.-abs(z)))
    ring=1+int(u*rho)+int((1.-u)*rho)
    return 12*nside*nside-2*ring*(ring+1)+int(t*ring)
def clock(ra,de):
    h=meta['header']
    check(h['CRMITEN'] and h['CRBLKSZ']==10 and h['DQUALITY']==0,'Header flags')
    pole=np.deg2rad([ra,de])
    u=np.array([np.cos(pole[0])*np.cos(pole[1]),np.sin(pole[0])*np.cos(pole[1]),np.sin(pole[1])])
    delays={k:-u@np.array(v)/299792.458 for k,v in meta['vectors_km'].items()}
    lag=meta['konus_s']-delays['Wind']+delays['TESS']
    ref=Time(meta['trigger_utc'],scale='utc')
    span=[(Time(h[k]-h['BARYCORR'],2457000.,format='jd',scale='tdb')-ref).sec-lag for k in ['TSTART','TSTOP']]
    live=10*(h['CRBLKSZ']-2)*h['INT_TIME']
    same(np.diff(span)[0],199.98,.001,'Trigger integration length')
    same(live,158.4,.001,'Effective integration time')
    return lag,span,live
def astrometry():
    k,frames=frame_data()
    z=frames[(k>=-10)&(k<=4)].reshape(15,-1).astype(float)
    yy,xx=np.indices((meta['w'],meta['w']))
    tx,ty=targets[g]
    x=xx.ravel()+meta['x0']-tx;y=yy.ravel()+meta['y0']-ty
    q=Joint(g,x,y,r=3)
    diff,var=images(z)
    result=q.measure(diff,var)
    anchors=calibrate()
    offset=anchors[['dx','dy']].mean().to_numpy()
    axe=np.array([tx+result['ux'],ty+result['uy']])
    sky=detector.all_pix2world([axe-offset],0)[0]
    expected=load('centroids.csv').iloc[0]
    same(axe,[expected.ax,expected.ay],.00003,'Joint centroid')
    same(sky,[expected.ra,expected.dec],.000002,'ICRS position')
    same([result['first'],result['tail']],[expected['first'],expected['tail']],.001,'Joint amplitudes')
    ra,de=sky
    lag,span,live=clock(ra,de)
    mask=load('ipn.csv')
    px=polar_pixel(ra,de)
    p=mask.loc[mask.pixel==px,'probability'].iloc[0]
    cp=mask.probability
    same(cp.sum(),1.,.0001,'Localization map mass')
    enclosed=cp[cp>=p].sum()
    pixarea=4.*np.pi*(180.*60./np.pi)**2/(12.*2048.**2)
    n90=np.searchsorted(np.cumsum(np.sort(cp.to_numpy())[::-1]),.9)+1
    injections=load('injections.csv')
    r90,r95=np.percentile(injections.r,[90,95])
    print(f'Joint position {ra:.7f} {de:.7f} deg, {len(anchors)} stars, T zeropoint {anchors.zp.median():.3f}')
    print(f'IPN pixel {px}, inclusive rank {enclosed:.4f}, 90% area {n90*pixarea:.2f} square arcmin')
    print(f'Frame relative to Wind at TESS {span[0]:.3f} to {span[1]:.3f} s, live {live:.1f} s')
    print(f'Injection radial percentiles 90/95 {r90:.3f}, {r95:.3f} arcsec from {len(injections)} shifted sequences')
    src=field();position=SkyCoord(ra,de,unit='deg')
    gsep=position.separation(SkyCoord(src.rae,src.dee,unit='deg')).arcsec
    f=load('legacy.csv')
    dist=position.separation(SkyCoord(f.ra,f.dec,unit='deg')).arcsec
    print(f'Nearest Gaia DR3 {gsep.min():.2f} arcsec, Legacy DR10 {dist.min():.2f} arcsec')
    return result,sky,offset,lag,anchors
