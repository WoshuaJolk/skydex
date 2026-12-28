"""Gaia DR4 light curve + ZTF light curve of one star -> how much of the listed cycle ZTF shows. Used by run_all.py, cycle_lengths.py and check.py.

Times are days since 2010.0. The wave is a sine at the listed cycle_period, fitted to Gaia's own G visits (the catalogue lists only the period).
share = least-squares size of that wave in ZTF, in units of its size in Gaia, in phase: 1 = the same wave, 0 = nothing in step, -1 = upside down."""
import numpy as np
MIN_NIGHTS=15; MIN_WAVE=.4; BIN=10.
def gaia_wave(t,g,P):
    """constant + sine at period P, four rounds of 3.5-sigma clipping -> dict"""
    t,g=np.asarray(t,float),np.asarray(g,float); t0=t.mean(); w=2*np.pi/P; X=np.c_[np.ones(len(t)),np.cos(w*(t-t0)),np.sin(w*(t-t0))]; k=np.ones(len(t),bool)
    for _ in range(4):
        q=np.linalg.lstsq(X[k],g[k],rcond=None)[0]; r=g-X@q; s=1.4826*np.median(np.abs(r[k]-np.median(r[k]))); k=np.abs(r)<3.5*max(s,1e-4)
    C=np.linalg.inv(X[k].T@X[k])*r[k].var(ddof=3)
    return dict(P=P,t0=t0,a=q[1],b=q[2],A=float(np.hypot(q[1],q[2])),cov=C[1:,1:],end=float(t.max()))
def value(f,t): w=2*np.pi/f['P']; return f['a']*np.cos(w*(t-f['t0']))+f['b']*np.sin(w*(t-f['t0']))
def nights(objects):
    """ZTF objects as a list of (band 'g'/'r', times, magnitudes) -> nightly medians without points more than 6 robust sigma (at least 0.05 mag) off"""
    o=[]
    for b,t,y in objects:
        t,y=np.asarray(t,float),np.asarray(y,float); k=np.isfinite(y)&(y>13.); t,y=t[k],y[k]
        if len(t)<20: continue
        n=np.floor(t+.2); u=np.unique(n); T=np.array([t[n==i].mean() for i in u]); Y=np.array([np.median(y[n==i]) for i in u]); m=np.median(Y); s=1.4826*np.median(np.abs(Y-m)); k=np.abs(Y-m)<max(6*s,.05); o.append((b,T[k],Y[k]))
    return o
def shares(f,Z,truth=None):
    """windows a (both telescopes watch), b (first two years after the star's last Gaia visit in DR4), c (later).
    returns {(window,band): (sxx,sxy,nights)}; share = sxy/sxx; wave in units of its half-size. truth: wave added to the ZTF points first (injection test)"""
    e=f['end']; E=[-1e9,e,e+730.5,1e9]; out={}
    for i,w in enumerate('abc'):
        for band in 'gr':
            sxx=sxy=W=0.; n=0
            for b,t,y in Z:
                k=(t>E[i])&(t<=E[i+1])
                if b!=band or k.sum()<8: continue
                T,Y=t[k],y[k]+(0 if truth is None else value(truth,t[k])); q=np.floor(T/BIN); v=1/np.array([(q==x).sum() for x in q]); x=value(f,T)/f['A']; x=x-(v@x)/v.sum(); Y=(Y-(v@Y)/v.sum())/f['A']   # every 10-day block counts once, every ZTF object has its own zero
                sxx+=v@(x*x); sxy+=v@(x*Y); W+=v.sum(); n+=len(T)
            if n>=MIN_NIGHTS and np.sqrt(sxx/W)>=MIN_WAVE: out[w,band]=(sxx/W,sxy/W,n)
    return out
def both(o,w):
    """green and red averaged; one band alone where only one is there -> (sxx,sxy) or None"""
    v=[o[w,b][:2] for b in 'gr' if (w,b) in o]; return tuple(np.mean(v,0)) if v else None
