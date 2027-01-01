"""Eclipse (mutual event) search on a TESS moving-target light curve.
lc -> 20-min bins -> slow trend removed -> spin Fourier model (from catalogue period when given)
-> paired box dips at a test period (dip at phase f and f+0.5, same width) -> statistic S.
Null: same statistic at many off periods with the same search width (look-elsewhere included)."""
import numpy as np
BIN=20/1440.
TMAD_MAX=0.3; TMPL_MAX=4.0; PAIR_MODE='both'
def clean_flux(z):
    fa=z['flux_all']; mf=np.nanmedian(fa)
    ok=np.isfinite(fa)&(z['tmad']<TMAD_MAX*abs(mf))&(np.abs(z['tmpl'])<TMPL_MAX*abs(mf))
    return np.where(ok,fa,np.nan), ok.sum()/max(1,np.isfinite(fa).sum())
def load(fn,min_per_bin=None):
    z=np.load(fn); t=z['t']; f,_=clean_flux(z); g=np.isfinite(f)&(f>0)&np.isfinite(t)
    if min_per_bin is None:
        dt=np.median(np.diff(z['t'][np.isfinite(z['t'])])); min_per_bin=max(1,int(round(0.5*BIN/dt)))
    t=t[g]; f=f[g]
    if len(t)<50: return None
    med=np.median(f); m=-2.5*np.log10(np.clip(f/med,1e-3,None))
    b=np.floor((t-t[0])/BIN).astype(int); ub,inv,cnt=np.unique(b,return_inverse=True,return_counts=True)
    tb=np.bincount(inv,t)/cnt
    mb=np.array([np.median(m[inv==k]) for k in range(len(ub))])
    k=cnt>=min_per_bin
    return tb[k],mb[k],cnt[k]
def trim_edges(t,m,gap=0.5,cut=0.3):
    seg=np.concatenate([[0],np.cumsum(np.diff(t)>gap)])
    keep=np.zeros(len(t),bool)
    for k in np.unique(seg):
        i=seg==k; a,b=t[i].min(),t[i].max()
        keep|=i&(t>a+cut)&(t<b-cut)
    return keep
def calm(t,m,W=0.5,k=2.5):
    # drop stretches whose local point-to-point scatter is far above the light curve's typical scatter
    d=np.abs(np.diff(m)); d=np.concatenate([d[:1],d])
    loc=np.array([np.median(d[np.abs(t-x)<W/2]) for x in t]); g=np.median(d)
    return loc<k*g
def detrend(t,m,W=2.0):
    tr=np.array([np.median(m[np.abs(t-x)<W/2]) for x in t]); return m-tr
def robust_sd(x): return 1.4826*np.median(np.abs(x-np.median(x)))
def fourier(t,m,P,nh=4):
    ph=2*np.pi*t/P; A=[np.ones_like(t)]
    for h in range(1,nh+1): A+= [np.cos(h*ph),np.sin(h*ph)]
    A=np.array(A).T
    w=np.ones_like(m)
    for _ in range(3):  # iterative clipping so dips don't drive the fit
        c,*_=np.linalg.lstsq(A*w[:,None],m*w,rcond=None); r=m-A@c; s=robust_sd(r)
        w=(np.abs(r)<4*s).astype(float)
    return r
def spin_fit(t,m,P0=None):
    """returns (P_spin_hours, residuals). With P0 (hours): search +/-3% of P0 and 2*P0; else 1.5-60 h free."""
    if P0: grid=np.concatenate([np.linspace(0.97,1.03,61)*P0,np.linspace(0.97,1.03,61)*2*P0])
    else: grid=np.exp(np.linspace(np.log(1.5),np.log(60),1500))
    best=(np.inf,None,None)
    for P in grid:
        if P/24>(t.max()-t.min())/2: continue
        r=fourier(t,m,P/24); s=robust_sd(r)
        if s<best[0]: best=(s,P,r)
    if best[1] is None:   # spin slower than half the baseline: the 2-day trend removal already takes it out
        return (P0 or 0.0), m-np.median(m)
    return best[1],best[2]
def red_factor(r,nb=6):
    # ratio of observed scatter of nb-bin means to white expectation
    n=len(r)//nb
    if n<5: return 1.0
    mm=r[:n*nb].reshape(n,nb).mean(1); return max(1.0,robust_sd(mm)/(robust_sd(r)/np.sqrt(nb)))
def pair_stat(t,r,P_days,sd,rf,widths=(0.05,0.08,0.12),nphase=200,min_events=2):
    """max over phase,width of SNR(dip at f)+SNR(dip at f+0.5); a dip SNR = mean residual (positive=fainter)
    / (sd*rf/sqrt(n)). Requires >= min_events separate orbits inside each window."""
    ph=(t/P_days)%1; orb=np.floor(t/P_days).astype(int); best=-np.inf; arg=None
    for w in widths:
        wd=max(w,(1.5/24)/P_days)
        for f in np.linspace(0,1,nphase,endpoint=False):
            s2=0; ok=True
            for g in (f,(f+0.5)%1):
                d=np.abs(((ph-g+0.5)%1)-0.5)<wd/2
                if d.sum()<4 or len(np.unique(orb[d]))<min_events: ok=False; break
                s2+=r[d].mean()/(sd*rf/np.sqrt(d.sum()))
            if ok and s2>best: best=s2; arg=(f,wd)
    return best,arg
def scan(t,r,Pmin_h,Pmax_h,skip=None,**kw):
    """best pair statistic over a period range (hours); step set so phase drift over baseline < ~0.02"""
    T=t.max()-t.min(); sd=robust_sd(r); rf=red_factor(r)
    P=Pmin_h/24; best=(-np.inf,None,None)
    while P<=Pmax_h/24:
        if skip is not None and skip(P*24): P*=1+0.02*P/T; continue
        s,a=pair_stat(t,r,P,sd,rf,**kw)
        if s>best[0]: best=(s,P*24,a)
        P*=1+0.02*P/T
    return best

def _wsum(a,k):
    # circular window sums of length k starting at each bin, along last axis
    n=a.shape[-1]; ext=np.concatenate([a,a[...,:k]],axis=-1); c=np.cumsum(ext,axis=-1)
    c=np.concatenate([np.zeros(a.shape[:-1]+(1,)),c],axis=-1)
    return c[...,k:k+n]-c[...,:n]
def pair_stat(t,r,P_days,sd,rf,widths=(0.05,0.08,0.12),nphase=200,min_events=2):
    ph=(t/P_days)%1; pb=np.minimum((ph*nphase).astype(int),nphase-1)
    orb=np.floor(t/P_days).astype(int); orb-=orb.min(); no=orb.max()+1
    S=np.bincount(pb,r,nphase); N=np.bincount(pb,minlength=nphase).astype(float)
    O=np.zeros((no,nphase)); O[orb,pb]=1
    best=-np.inf; arg=None; h=nphase//2
    for w in widths:
        wd=max(w,(1.5/24)/P_days); k=max(1,int(round(wd*nphase)))
        if k>=h: continue
        Sw=_wsum(S,k); Nw=_wsum(N,k); Ow=(_wsum(O,k)>0).sum(0)
        with np.errstate(divide='ignore',invalid='ignore'):
            snr=Sw/(sd*rf*np.sqrt(Nw))
        valid=(Nw>=4)&(Ow>=min_events); snr=np.where(valid,snr,-np.inf)
        sec=np.roll(snr,-h)
        pair=snr+(np.maximum(sec,0) if PAIR_MODE=='half' else sec)
        i=int(np.argmax(pair))
        if pair[i]>best: best=float(pair[i]); arg=(((i+k/2)/nphase)%1,k/nphase)   # v2: window CENTRE (v1 returned the left edge; bug found by outside review 31 Dec)
    return best,arg

def pair_at(t,r,P_days,f,wd,sd,rf,drop_orbit=None):
    ph=(t/P_days)%1; orb=np.floor(t/P_days).astype(int); s2=0
    for g in (f,(f+0.5)%1):
        d=np.abs(((ph-g+0.5)%1)-0.5)<wd/2
        if drop_orbit is not None: d&=orb!=drop_orbit
        if d.sum()<4: return -np.inf
        s2+=r[d].mean()/(sd*rf/np.sqrt(d.sum()))
    return s2
def jackknife(t,r,P_h,arg,sd,rf):
    """smallest pair statistic after dropping any one orbit: a single glitch cannot carry it"""
    P=P_h/24; f,wd=arg; ph=(t/P)%1; orb=np.floor(t/P).astype(int)
    inwin=np.zeros(len(t),bool)
    for g in (f,(f+0.5)%1): inwin|=np.abs(((ph-g+0.5)%1)-0.5)<wd/2
    orbs=np.unique(orb[inwin])
    if len(orbs)<3: return -np.inf
    return min(pair_at(t,r,P,f,wd,sd,rf,drop_orbit=o) for o in orbs)
