"""Bivariate pixel response test for TIC 453557701. Units are days, e-/s and pixels."""
from pathlib import Path
import csv, os
import numpy as np
from scipy.ndimage import gaussian_filter1d, map_coordinates, median_filter
from scipy.optimize import least_squares, minimize, minimize_scalar
from scipy.signal import find_peaks
from astropy.io import fits
from astropy.wcs import WCS
from astropy.timeseries import LombScargle
from astropy.coordinates import get_body_barycentric, SkyCoord
from astropy.time import Time
from fetch import CANDIDATE, LOCAL, STARS, TARGETS, POSITIVE, prffiles, stamp

HERE=Path(__file__).resolve().parent
T0=3068.0
TIC_DR3=5229919523874068736
RED_DR3=5229919523874059264
GY,GX=np.indices((11,11),float).reshape(2,-1)
def median_abs(x,axis=None):
    return np.median(np.abs(x-np.median(x,axis=axis,keepdims=True)),axis=axis)*1.4826022
def projection_times(t,tc,ra,dec):
    # TESScut uses the CCD reference direction. Replace its correction with the
    # geometric observer delay at Earth's center for this source. The omitted
    # satellite-Earth light time is of order one second.
    grid=np.linspace(t.min(),t.max(),250)
    e=get_body_barycentric('earth',Time(grid+2457000,format='jd',scale='tdb')).xyz.value
    observer=SkyCoord(ra,dec,unit='deg').cartesian.xyz.value
    return t-tc+np.interp(t,grid,observer@e)*(499.00478384/86400)
def freq_design(t,f):
    z=2*np.pi*np.outer(t-T0,np.atleast_1d(f))
    return np.column_stack([np.cos(z),np.sin(z)])
def linear(t,y,f):
    x=freq_design(t,f)
    y=y-np.mean(y)
    x-=x.mean(axis=0)
    b=np.linalg.lstsq(x,y,rcond=None)[0]
    return b,y-x@b
def amplitude(b):
    return b[:len(b)//2]+1j*b[len(b)//2:]
def spectrum(t,y,lo=45,hi=212,step=.008):
    """Oversampled LS profile. The reported noise scale is for a quadrature."""
    grid=np.arange(lo,hi,step)
    ls=LombScargle(t,y)
    kw={'trig_sum_kwds':{'oversampling':8}}
    amp=np.sqrt(np.maximum(0.,4/len(t)*ls.power(grid,method='fast',normalization='psd',method_kwds=kw)))
    noise=median_filter(amp,size=601)/np.sqrt(2*np.log(2))
    snr=amp/noise
    top=np.argmax(snr)
    return grid,amp,noise,top
def read_gaia():
    src={}
    with (HERE/'gaia_dr3_cone.csv').open() as h:
        for row in csv.DictReader(h):
            ra,dec=float(row['ra']),float(row['dec'])
            # S64/65 observations centered on ~2023.3. Gaia DR3 epoch J2016.0.
            if row['pmra'] and row['pmdec']:
                ra+=float(row['pmra'])*7.3/3.6e6/np.cos(np.deg2rad(dec))
                dec+=float(row['pmdec'])*7.3/3.6e6
            src[int(row['source_id'])]=(ra,dec)
    return src

class Series:
    def __init__(self,data,tid,sec):
        self.tid,self.sec=tid,sec
        path=stamp(data,tid,sec)
        ra,dec=STARS[tid][:2]
        if tid==CANDIDATE: ra,dec=read_gaia()[TIC_DR3]
        with fits.open(path) as hd:
            self.cam,self.ccd=hd[0].header['CAMERA'],hd[0].header['CCD']
            assert hd[0].header['SECTOR']==sec and abs(hd[1].header['TIMEDEL']*86400-200)<.1
            self.wcs=WCS(hd[2].header)
            self.xy=np.array(self.wcs.all_world2pix(ra,dec,0))
            self.s0=np.array([ra,dec])
            d=hd[1].data
            t=d['TIME'].astype(float)
            corr=d['TIMECORR'].astype(float)
            flux=d['FLUX'].astype(float).reshape(len(t),-1)
            keep=(d['QUALITY']==0)&np.all(np.isfinite(flux),axis=1)&np.isfinite(t)&np.isfinite(corr)
        t,corr,flux=t[keep],corr[keep],flux[keep]
        self.frame=np.median(flux,axis=0)
        med=np.median(flux,axis=1)
        keep=(abs(med-np.median(med))<6*median_abs(med))
        t,corr,flux=t[keep],corr[keep],flux[keep]
        trial=flux-gaussian_filter1d(flux,5,axis=0)
        z=trial/median_abs(trial,axis=0)
        keep=(np.max(abs(z),axis=1)<12)&(np.median(abs(z),axis=1)<1.7)
        t,corr,flux=t[keep],corr[keep],flux[keep]
        self.orig=t
        self.t=projection_times(t,corr,ra,dec)
        self.R=flux-gaussian_filter1d(flux,5,axis=0)
        self.raw=flux
        self.prf=sum(fits.getdata(data/('p'+suffix))*w for _,suffix,w in prffiles(path))
        self.p=self.profiles(self.xy)[0]
        self.W=self.precision(self.R)
        self.w=self.weights(self.p)
        self.y=self.R@self.w
    @staticmethod
    def precision(resid):
        C=np.cov(resid.T)
        return np.linalg.inv(C+.002*np.diag(np.diag(C)))
    def profiles(self,coords):
        coords=np.atleast_2d(coords)
        return map_coordinates(self.prf,[58+9*(GY-coords[:,1,None]),58+9*(GX-coords[:,0,None])],order=1)
    def weights(self,p,W=None,nuisance=None):
        if W is None: W=self.W
        if nuisance is not None:
            N=np.array(nuisance).T
            p0=p-N@np.linalg.solve(N.T@W@N,N.T@W@p)
        else: p0=p
        return (W@p0)/(p@W@p0)
    def xy_from_offset(self,offset):
        scale=np.array([np.cos(np.deg2rad(self.s0[1])),1.])*3600
        return self.wcs.all_world2pix(np.atleast_2d(offset)/scale+self.s0,0)
    def gaia_xy(self):
        return {sid:np.array(self.wcs.all_world2pix(*sky,0)) for sid,sky in read_gaia().items()}
    def score_map(self,f,xy):
        """Reduction of spatially whitened sum of squares at a fixed location."""
        A=freq_design(self.t,f)
        A-=A.mean(axis=0)
        q=np.linalg.qr(A)[0]
        P=self.profiles(xy)
        WP=P@self.W
        norm=np.sqrt((P*WP).sum(axis=1))
        return ((q.T@self.R@(WP/norm[:,None]).T)**2).sum(axis=0)
    def best_offset(self,f):
        neg=lambda du:-self.score_map(f,self.xy_from_offset(du))[0]
        mesh=np.arange(-12.,12.1,.5)
        grid=np.array(np.meshgrid(mesh,mesh)).reshape(2,-1).T
        seed=grid[self.score_map(f,self.xy_from_offset(grid)).argmax()]
        opt=minimize(neg,seed,method='Nelder-Mead',options={'initial_simplex':seed+np.array([[0.,0.],[.25,0.],[0.,.25]])})
        return opt.x,-opt.fun
    def alternative(self):
        """Sensitivity to motion of the brighter red star, background and image shifts."""
        xy=self.gaia_xy()[RED_DR3]
        p,pl,pr,pd,pu=self.profiles(xy+np.array([[0.,0.],[-.03,0],[.03,0],[0,-.03],[0,.03]]))
        gy,gx=np.gradient(self.frame.reshape(11,11))
        c=np.ones_like(p)
        base=[p,c]
        jitter=[p,c,pr-pl,pu-pd]
        both=jitter+[gx.ravel(),gy.ravel()]
        yield 'PRF',self.y
        yield 'red_star_nulled',self.R@self.weights(self.p,nuisance=base)
        yield 'red_motion_nulled',self.R@self.weights(self.p,nuisance=jitter)
        yield 'image_motion_nulled',self.R@self.weights(self.p,nuisance=both)
        # A simpler extraction that uses only the side farthest from the red star.
        side=(np.hypot(GX-self.xy[0],GY-self.xy[1])<1.85)&(np.hypot(GX-xy[0],GY-xy[1])>1.42)
        yield 'outer_pixels',self.R[:,side].sum(axis=1)/self.p[side].sum()
        eig,U=np.linalg.eigh(np.corrcoef(self.R.T))
        for j in (1,2,3):
            yield f'frame_PC{j}',(self.R/self.R.std(axis=0))@U[:,-j]
        # Target response suppressed exactly. A line in this series would raise concern.
        yield 'target_nulled_red',self.R@self.weights(p,nuisance=[self.p,c])
        for axis,label in ((pr-pl,'x'),(pu-pd,'y')):
            yield f'target_nulled_red_d{label}',self.R@self.weights(axis,nuisance=[self.p,p,c])
def stack(series,values=None,original=False):
    times=np.concatenate([s.orig if original else s.t for s in series])
    if values is None: values=[s.y for s in series]
    scales=[a.std() for a in values]
    err=np.concatenate([np.full(len(a),v) for a,v in zip(values,scales)])
    return times,np.concatenate(values),err
def fit(t,y,err,f0,margin=.012):
    """Variable projection at jointly optimized real frequencies, with fixed sector noise."""
    f0=np.atleast_1d(f0)
    wt=1/err
    yt=y*wt
    def residual(f,finish=False):
        X=freq_design(t,f)*wt[:,None]
        b=np.linalg.lstsq(X,yt,rcond=None)[0]
        r=yt-X@b
        if finish: return amplitude(b), r, yt@yt-r@r
        return r
    sol=least_squares(residual,f0,bounds=(f0-margin,f0+margin),ftol=1.e-11,xtol=1.e-12)
    amp,r,score=residual(sol.x,True)
    return sol.x,amp,r*err,score
def blind(series):
    """Search below the 200-s Nyquist frequency, pre-whiten once and refit both peaks."""
    t,y,err=stack(series)
    z=y.copy()
    peaks=[]
    for j in range(2):
        grid=np.arange(45,212,.002)
        power=LombScargle(t,z,err).power(grid,normalization='psd',method='fast',method_kwds={'trig_sum_kwds':{'oversampling':6}})
        peaks.append(grid[np.argmax(power)])
        fs,amps,z,score=fit(t,y,err,peaks)
        peaks=list(fs)
    order=np.argsort(fs)
    return fs[order],amps[order],score
def diagnostic(t,y,f):
    b,r=linear(t,y,f)
    a=amplitude(b)
    # Empirical noise in neighboring bins, not the white-noise formal fit error.
    grid=np.arange(np.mean(f)-6,np.mean(f)+6,.01)
    z=np.sqrt(np.maximum(0.,4/len(t)*LombScargle(t,r).power(grid,normalization='psd')))
    scale=np.median(z)/np.sqrt(2*np.log(2))
    return a,scale
