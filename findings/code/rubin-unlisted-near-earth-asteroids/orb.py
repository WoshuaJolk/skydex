import numpy as np,pandas as pd,pickle
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
from astropy.time import Time
from astropy.coordinates import EarthLocation,get_body_barycentric_posvel,get_body_barycentric
import astropy.units as u
from kep import obs,GM,EPS
C=173.1446326847; GE=GM/332946.0487; GMm=GM/328900.56
_c={}
def grid(t0,t1):
    k=(round(t0,2),round(t1,2))
    if k not in _c:
        g=np.arange(t0-2,t1+2,.05); T=Time(g,format='mjd',scale='tt'); s=get_body_barycentric('sun',T).xyz.to_value(u.au).T
        P=[(m,get_body_barycentric(b,T).xyz.to_value(u.au).T-s) for b,m in (('earth',GE),('moon',GE/81.3),('jupiter',GM/1047.35),('venus',GM/408523.7))]
        from scipy.interpolate import CubicSpline
        _c[k]=[(m,CubicSpline(g,p)) for m,p in P]
    return _c[k]
def acc(t,y,G):
    r=y[:3]; a=-GM*r/np.linalg.norm(r)**3
    for m,s in G:
        p=s(t); d=p-r; a=a+m*(d/np.linalg.norm(d)**3-p/np.linalg.norm(p)**3)
    return np.r_[y[3:],a]
def prop(y,t0,tt,G):
    out=np.empty((len(tt),3)); 
    for sg in (1,-1):
        m=(tt>=t0) if sg>0 else (tt<t0)
        if not m.any(): continue
        o=np.argsort(tt[m]*sg); te=tt[m][o]
        s=solve_ivp(acc,(t0,te[-1]+sg*1e-6),y,t_eval=te,args=(G,),rtol=1e-10,atol=1e-13,method='DOP853'); q=np.empty((m.sum(),3)); q[o]=s.y[:3].T; out[m]=q
    return out
class Fit:
    def __init__(s,t_tai,ra,dec,sig=None):
        s.t=np.asarray(t_tai)+32.184/86400; s.O=obs(np.asarray(t_tai)); s.ra=np.asarray(ra); s.dec=np.asarray(dec); s.sig=.1 if sig is None else sig
        s.t0=float(np.mean(s.t)); s.G=grid(s.t.min(),s.t.max()); a,d=np.radians(s.ra),np.radians(s.dec)
        a0,d0=np.arctan2(np.sin(a).mean(),np.cos(a).mean()),d.mean(); s.L=np.array([np.cos(a0)*np.cos(d0),np.sin(a0)*np.cos(d0),np.sin(d0)]); s.A=np.array([-np.sin(a0),np.cos(a0),0]); s.D=np.cross(s.L,s.A)
        s.U=np.c_[np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)]
        s.O0=obs(np.array([s.t0-32.184/86400]))[0]; s.V0=(obs(np.array([s.t0-32.184/86400+.0005]))[0]-obs(np.array([s.t0-32.184/86400-.0005]))[0])/.001
        xi=s.U@s.A/(s.U@s.L); et=s.U@s.D/(s.U@s.L); k=1 if np.ptp(s.t)<.5 else 1
        s.p0=np.r_[np.polyfit(s.t-s.t0,xi,k)[::-1],np.polyfit(s.t-s.t0,et,k)[::-1]]
    def state(s,p): # p: xi,eta (tangent), xidot,etadot, ln rho(z), zdot/z ; rho along L
        xi,et,xd,ed,lz,g=p; z=np.exp(lz)
        r=z*(s.L+xi*s.A+et*s.D); v=z*(xd*s.A+ed*s.D)+g*r
        return np.r_[s.O0+r,s.V0+v]
    def res(s,p,full=False):
        y=s.state(p); lt=np.exp(p[4])*np.ones(len(s.t))/C
        for _ in range(2):
            q=prop(y,s.t0,s.t-lt,s.G)-s.O; lt=np.linalg.norm(q,axis=1)/C
        w=q@s.L; x=(q@s.A)/w-(s.U@s.A)/(s.U@s.L); e=(q@s.D)/w-(s.U@s.D)/(s.U@s.L)
        return np.r_[x,e]*206264.8/np.r_[s.sig*np.ones(len(x)),s.sig*np.ones(len(x))]
    def fit(s,z,g=0.,prior=None):
        p=np.array([s.p0[0],s.p0[2],s.p0[1],s.p0[3],np.log(z),g])
        def fn(q):
            r=s.res(q); return np.r_[r,(q[5]*np.exp(q[4]))/.012] if prior else r   # weak prior: |radial velocity| ~ 21 km/s
        return least_squares(fn,p,x_scale=[1e-6,1e-6,1e-5,1e-5,.05,.02],method='trf',max_nfev=40)
def elements(y):
    r,v=y[:3].copy(),y[3:].copy(); R=np.array([[1,0,0],[0,np.cos(EPS),np.sin(EPS)],[0,-np.sin(EPS),np.cos(EPS)]]); r,v=R@r,R@v
    R_=np.linalg.norm(r); E=v@v/2-GM/R_; a=-GM/2/E; h=np.cross(r,v); ev=np.cross(v,h)/GM-r/R_; e=np.linalg.norm(ev); i=np.degrees(np.arccos(h[2]/np.linalg.norm(h)))
    n=np.array([-h[1],h[0],0]); om=np.degrees(np.arctan2(n[1],n[0]))%360; nn=n/np.linalg.norm(n); w=np.degrees(np.arctan2(np.cross(nn,ev)@h/np.linalg.norm(h),nn@ev))%360
    return dict(a=a,e=e,i=i,q=a*(1-e),Q=a*(1+e),om=om,w=w)
def dets(night,ids):
    d,_=pickle.load(open(f'al/L{night}.pkl','rb')); return d[d.measurement_id.isin(ids)].sort_values('mjd')
