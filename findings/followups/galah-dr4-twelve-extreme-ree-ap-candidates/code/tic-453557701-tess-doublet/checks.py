"""Timing, pixel, and false-peak controls for the two close frequencies."""
import numpy as np
from scipy.fft import rfft, rfftfreq
from pulse import *
def sign_test(t,y,err,n=2000,block=.25,seed=753982,stop=None):
    # Fast approximate scan statistic on the nearest affine cadence grid.
    # Use exactly the same frequencies for observed and sign-randomized scans.
    rng=np.random.default_rng(seed)
    ii=np.rint((t-t.min())*432).astype(int)
    assert len(set(ii))==len(t)
    dt,origin=np.polyfit(ii,t,1)
    delta=np.max(np.abs(t-origin-ii*dt))*86400
    nfft=2**17
    frequency=rfftfreq(nfft,dt)
    ok=(frequency>=45)&(frequency<=212)
    keep=slice(np.flatnonzero(ok)[0],np.flatnonzero(ok)[-1]+1)
    groups=np.floor((t-t.min())/block).astype(int)
    out=np.empty(n+1)
    wt=err**-2
    weighted=wt*y
    norm=np.sqrt(wt.sum()/2)
    for i in range(0,n+1,12):
        if stop is not None: stop()
        num=min(12,n+1-i)
        signs=rng.choice([-1.,1.],size=(num,groups.max()+1))
        if i==0: signs[0]=1.
        buf=np.zeros((num,ii[-1]+1))
        buf[:,ii]=weighted[None,:]*signs[:,groups]
        peaks=np.abs(rfft(buf,n=nfft,axis=1,workers=1)[:,keep])/norm
        out[i:i+num]=peaks.max(axis=1)
        if i==0: fpeak=frequency[keep][peaks[0].argmax()]
    return [block,n,delta,fpeak,out[0],np.max(out[1:]),(out[1:]>=out[0]).sum()]
def sandwich(t,y,err,f,block=.25):
    # Linearized block-sandwich uncertainty around this pair of modes only.
    fs,a,res,_=fit(t,y,err,f)
    X=freq_design(t,fs)
    jac=2*np.pi*(t-T0)[:,None]*(X[:,:2]*a.imag-X[:,2:]*a.real)
    J=np.column_stack([X,jac])/err[:,None]
    groups=np.floor((t-t.min())/block).astype(int)
    blocks=np.zeros((groups.max()+1,J.shape[1]))
    np.add.at(blocks,groups,J*(res/err)[:,None])
    infl=blocks@np.linalg.inv(J.T@J)
    da=(infl[:,:2]*a.real+infl[:,2:4]*a.imag)/np.abs(a)
    se=np.sqrt((np.column_stack([da,infl[:,4:],infl[:,5]-infl[:,4]])**2).sum(axis=0))
    return [block,*se]
def loc_bootstrap(s,f,n=512,block=.25,seed=84549):
    """Wild residual bootstrap. Fixed frequencies, clipping, precision and response."""
    rng=np.random.default_rng(seed+s.sec)
    off,score=s.best_offset(f)
    p=s.profiles(s.xy_from_offset(off))[0]
    A=freq_design(s.t,f); A-=A.mean(axis=0)
    Q=np.linalg.qr(A)[0]
    beta=Q.T@s.R@s.weights(p)
    fitted=beta[:,None]*p
    residual=s.R-Q@fitted
    g=np.floor((s.t-s.t[0])/block).astype(int)
    blocks=np.zeros((g.max()+1,4,len(p)))
    np.add.at(blocks,g,Q[:,:,None]*residual[:,None,:])
    noise=rng.choice([-1.,1.],size=(n,len(blocks)))@blocks.reshape(len(blocks),-1)
    realizations=noise.reshape(n,4,-1)+fitted[None,:,:]
    mesh=np.arange(-20,20.1,.5)
    offsets=np.array(np.meshgrid(mesh,mesh)).reshape(2,-1).T
    P=s.profiles(s.xy_from_offset(offsets))
    U=P@s.W
    U/=np.sqrt((P*U).sum(axis=1))[:,None]
    samples=[]
    for i in range(0,n,24):
        z=realizations[i:i+24].reshape(-1,len(p))@U.T
        q=(z.reshape(-1,4,len(P))**2).sum(axis=1)
        samples.extend(offsets[q.argmax(axis=1)])
    dist=np.linalg.norm(np.asarray(samples)-off,axis=1)
    return off,score,np.percentile(dist,[68,95,99]),np.array(samples)
def injection_test(s,n=120,seed=36383):
    """Test transfer through temporal filter and re-estimated pixel covariance.

    Random frequencies and phases. Masks stay fixed. Injected signals are
    sampled PRF amplitudes after exposure averaging, before temporal filtering.
    The noiseless contribution is differenced against the uninjected series.
    """
    rng=np.random.default_rng(seed+s.sec)
    C=np.cov(s.R.T)
    results=[]
    neighbor=s.profiles(s.gaia_xy()[RED_DR3])[0]
    for input_name,p in [('target',s.p),('neighbor',neighbor)]:
        for _ in range(n):
            f=rng.uniform(45,212)
            X=freq_design(s.t,f)
            phase=rng.uniform(-np.pi,np.pi)
            b=1.5*np.array([np.cos(phase),np.sin(phase)])
            v=X@b
            inj=v-gaussian_filter1d(v,5)
            # Cov(R+inj*p) as a rank-two update.
            cross=(inj-inj.mean())@s.R/(len(inj)-1)
            C1=C+np.outer(cross,p)+np.outer(p,cross)+np.var(inj,ddof=1)*np.outer(p,p)
            W=np.linalg.inv(C1+.002*np.diag(np.diag(C1)))
            w=s.weights(s.p,W)
            wn=s.weights(s.p,W,nuisance=[neighbor,np.ones_like(neighbor)])
            def recov(weight,before):
                delta=s.R@(weight-before)+inj*(p@weight)
                amp=np.linalg.lstsq(X,delta,rcond=None)[0]
                return np.linalg.norm(amp)/1.5
            w0n=s.weights(s.p,nuisance=[neighbor,np.ones_like(neighbor)])
            results.append((input_name,recov(w,s.w),recov(wn,w0n)))
    out=[]
    for name in ('target','neighbor'):
        est=np.array([r[1:] for r in results if r[0]==name])
        out.append([name,n,*np.percentile(est,[5,50,95],axis=0).T.ravel()])
    return out

def independent_photometry(data,s):
    """Learn pointing regressors from four nonoverlapping, simultaneous stamps."""
    bases=[]
    for tid in LOCAL:
        path=stamp(data,tid,s.sec)
        with fits.open(path) as hd:
            assert hd[0].header['CCD']==s.ccd and hd[0].header['CAMERA']==s.cam
            d=hd[1].data
            ii=np.searchsorted(d['TIME'],s.orig)
            assert np.max(np.abs(d['TIME'][ii]-s.orig))<1e-7
            pixels=d['FLUX'][ii].astype(float).reshape(len(ii),-1)
        z=pixels-gaussian_filter1d(pixels,5,axis=0)
        z=np.clip(z/median_abs(z,axis=0),-12,12)
        vals,V=np.linalg.eigh(z.T@z)
        bases.append(z@V[:,-8:])
    U=np.linalg.qr(np.column_stack(bases))[0]
    clean=s.R-U@(U.T@s.R)
    for name,cut in [('control_PCs',np.inf),('control_PCs_no_core',9000.)]:
        w=s.p/np.maximum(s.frame,1.)
        w[s.frame>cut]=0
        w/=w@s.p
        yield name,clean@w

def registration(s,f):
    """Sensitivity to a common shift of all TIC positions in the median image."""
    with (HERE/'tic_scene.csv').open() as h:
        rows=list(csv.DictReader(h))
    xy=np.asarray([s.wcs.all_world2pix(float(d['ra']),float(d['dec']),0) for d in rows])
    priors=10**(.4*(20.44-np.array([float(d['Tmag']) for d in rows])))
    sel=np.max(abs(xy-5),axis=1)<7.7
    xy,priors=xy[sel],priors[sel]
    fit_bright=priors>180.
    def residual(par):
        amps=priors.copy()
        amps[fit_bright]*=np.exp(par[5:])
        scene=amps@s.profiles(xy+par[:2])+par[2]+par[3]*(GX-5)+par[4]*(GY-5)
        res=(s.frame-scene)/(20+.025*np.maximum(0.,s.frame))
        return np.r_[res,par[5:]/.25,par[3:5]/5.]
    p0=np.r_[0.,0.,np.percentile(s.frame,15),0.,0.,np.zeros(fit_bright.sum())]
    shift=least_squares(residual,p0,loss='soft_l1').x[:2]
    xy=s.gaia_xy()
    score=dict(zip(xy,s.score_map(f,np.array(list(xy.values()))+shift)))
    rival=max([k for k in score if k!=TIC_DR3],key=score.get)
    return [s.sec,*shift,score[TIC_DR3],score[RED_DR3],rival,score[rival]]
