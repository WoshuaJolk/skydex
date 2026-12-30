"""Once-per-orbit and twice-per-orbit waves of EPIC 246429212 in four K2 light curves; Doppler brightening as a speedometer."""
import numpy as np
from astropy.io import fits
from scipy.interpolate import BSpline
T0=9000.; F0=2.045216; PH=0.16   # entry's clock: fastest approach at f*(t-T0)=PH, t=BJD-2450000
def curves():
    p=fits.open('k2/pdc.fits')[1].data; e=fits.open('k2/ev.fits')[1].data; s=fits.open('k2/sff.fits')['BESTAPER'].data
    q=(p['SAP_QUALITY']&(1|2|4|8|16|32|64|128|256|32768|1048576))==0
    o={'simple aperture (SAP)':(p['TIME'][q],p['SAP_FLUX'][q]),'Kepler pipeline (PDC)':(p['TIME'][q],p['PDCSAP_FLUX'][q]),
       'EVEREST':(e['TIME'],np.where(e['QUALITY']&(1|2|4|8|16|32|64|128|256|32768|1048576),np.nan,e['FLUX'])),'K2SFF':(s['T'],s['FCOR'])}
    r={}
    for k,(t,y) in o.items():
        g=np.isfinite(t)&np.isfinite(y)&(y!=0); r[k]=(t[g].astype(float)+4833-0.,(y[g]/np.median(y[g])).astype(float)-1)
    return r
def fit(t,y,step=1.5,f=F0,extra=None):
    """step: knot spacing (d) of the slow trend"""
    g=abs(y)<.1; t,y=t[g],y[g]
    kn=np.linspace(t[0]-1e-3,t[-1]+1e-3,max(4,int(np.ptp(t)/step)+1)); S=BSpline.design_matrix(t,np.r_[[kn[0]]*3,kn,[kn[-1]]*3],3).toarray(); S=S[:,abs(S).sum(0)>0]
    a=2*np.pi*(f*(t-T0)-PH); s1=np.sinc(f*29.42/1440); s2=np.sinc(2*f*29.42/1440)
    M=np.c_[s1*np.cos(a),s1*np.sin(a),s2*np.cos(2*a),s2*np.sin(2*a),S]; k=np.ones(len(t),bool)
    for _ in range(8):
        c=np.linalg.lstsq(M[k],y[k],rcond=None)[0]; r=y-M@c; s=1.4826*np.median(abs(r[k])); k=abs(r)<4*s
    # errors from blocks of 3 days (bootstrap)
    b=((t-t[0])/3).astype(int); rng=np.random.default_rng(1); ub=np.unique(b); N=[]; A={u:(M[k&(b==u)].T@M[k&(b==u)],M[k&(b==u)].T@y[k&(b==u)]) for u in ub}
    # remove trend per block set: use residual series instead (trend held)
    W=M[:,:4]; yy=y-S@c[4:]
    B=[(W[k&(b==u)].T@W[k&(b==u)],W[k&(b==u)].T@yy[k&(b==u)]) for u in ub]
    for _ in range(400):
        j=rng.integers(0,len(ub),len(ub)); N.append(np.linalg.solve(sum(B[i][0] for i in j),sum(B[i][1] for i in j)))
    return c[:4]*1e3,np.std(N,axis=0)*1e3,s*1e3,k.sum()
if __name__=='__main__':
    print('waves in thousandths; phase zero = fastest approach of the entry; cos1 = Doppler part, sin1 = should be 0 or reflection')
    for k,(t,y) in curves().items():
        t=t+0  # BJD-2450000
        for st in (1.5,3.):
            c,e,s,n=fit(t,y,st); print(f'{k:24s} trend {st:.1f} d  n {n} scatter {s:.1f}  cos1 {c[0]:5.2f}±{e[0]:.2f}  sin1 {c[1]:5.2f}±{e[1]:.2f}  cos2 {c[2]:5.2f}±{e[2]:.2f} sin2 {c[3]:5.2f}±{e[3]:.2f}')
