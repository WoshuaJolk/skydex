"""Bernstein-Khushalani style orbit family from Roman positions. ICRS, au, days, TDB."""
import numpy as np, csv
from numba import njit
from scipy.interpolate import CubicHermiteSpline
from astropy.time import Time
from astropy.coordinates import EarthLocation, GCRS
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False; iers.conf.auto_max_age=None
GMS=0.00029591220828559; C=173.1446326847
M={'sun':1+1/6023600+1/408523.71+1/328900.56+1/3098708.,'jup':1/1047.3486,'sat':1/3497.898,'ura':1/22902.98,'nep':1/19412.24}
T0=61398.3
def load(n):
    a=np.load(n+'.npy'); return CubicHermiteSpline(a[:,0]-2400000.5,a[:,1:4],a[:,4:7])
EPH={k:load(k) for k in M}; EARTH=load('earth'); ROM=load('roman')
CT=EarthLocation.from_geodetic(-70.80628*u.deg,-30.16966*u.deg,2215*u.m)
def utc2tdb(m): return Time(np.asarray(m,float),format='mjd',scale='utc').tdb.mjd
def obs_ctio(mutc):
    t=Time(np.asarray(mutc,float),format='mjd',scale='utc',location=CT)
    g=CT.get_gcrs_posvel(t)[0].xyz.to_value(u.au).T
    return EARTH(t.tdb.mjd)+g
STEP=5.0; NS=300   # table backwards from T0 to ~4 yr
_tt=np.arange(-2*NS-2,41)*(STEP/2)+T0
TAB=np.stack([EPH[k](_tt) for k in M]); GM=np.array([GMS*M[k] for k in M]); OFF=2*NS+2
@njit(cache=True)
def acc(x,j,TAB,GM):
    a=np.zeros(3)
    for k in range(len(GM)):
        d=x-TAB[k,j]; r=np.sqrt((d*d).sum()); a-=GM[k]*d/(r*r*r)
    return a
@njit(cache=True)
def table(x0,v0,TAB,GM,OFF,STEP,n,sgn):
    X=np.zeros((n+1,3));V=np.zeros((n+1,3));x=x0.copy();v=v0.copy();X[0]=x;V[0]=v;h=STEP*sgn;j=OFF
    for i in range(n):
        k1=acc(x,j,TAB,GM);k2=acc(x+h/2*v,j+sgn,TAB,GM);k3=acc(x+h/2*v+h*h/4*k1,j+sgn,TAB,GM);k4=acc(x+h*v+h*h/2*k2,j+2*sgn,TAB,GM)
        x=x+h*v+h*h/6*(k1+k2+k3); v=v+h/6*(k1+2*k2+2*k3+k4); j+=2*sgn; X[i+1]=x;V[i+1]=v
    return X,V
class Obj:
    def __init__(s,rows,floor=.006):
        s.id=rows[0]['id']; s.t=utc2tdb([float(r['mjd_utc_mid']) for r in rows]); s.ra=np.array([float(r['ra_deg']) for r in rows]); s.de=np.array([float(r['dec_deg']) for r in rows])
        s.err=np.hypot([float(r['err_mas'])/1000 for r in rows],floor); s.ob=ROM(s.t)
        a,d=np.radians(s.ra.mean()),np.radians(s.de.mean())
        s.h=np.array([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]);s.e=np.array([-np.sin(a),np.cos(a),0]);s.n=np.cross(s.h,s.e)
        s.o0=ROM(T0)
        s.obsxy=s.proj(s.unit(s.ra,s.de))
    def unit(s,ra,de):
        a,d=np.radians(ra),np.radians(de); return np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)],-1)
    def proj(s,w): z=w@s.h; return np.stack([w@s.e/z,w@s.n/z],-1)*206264.806
    def state(s,p):   # p: a,b (arcsec) of position seen from Roman at T0, ad,bd (arcsec/day, barycentric transverse), gamma, gdot/gamma scaled (radial vel au/day)
        r=1/p[4]; A=206264.806
        x=s.o0+r*(s.h+p[0]/A*s.e+p[1]/A*s.n); v=r*(p[2]/A*s.e+p[3]/A*s.n)+p[5]*s.h; return x,v
    def sky(s,p,t,ob):
        x,v=s.state(p); nb=int(max(0,np.ceil((T0-t.min()+1)/STEP)))+1
        X,V=table(x,v,TAB,GM,OFF,STEP,nb,-1); X2,V2=table(x,v,TAB,GM,OFF,STEP,3,1)
        g=np.r_[(T0-STEP*np.arange(nb,0,-1)),T0+STEP*np.arange(4)]
        f=CubicHermiteSpline(g,np.vstack([X[:0:-1],X2]),np.vstack([V[:0:-1],V2]))
        lt=np.full(len(t),1/p[4]/C)
        for _ in range(3): w=f(t-lt)-ob; lt=np.linalg.norm(w,axis=1)/C
        return w/np.linalg.norm(w,axis=1)[:,None],lt*C
    def fit4(s,g,gd,p=None):
        p=np.array([0,0,0,0,g,gd],float) if p is None else np.r_[p[:4],g,gd]
        W=1/np.r_[s.err,s.err]
        def m(p): return s.proj(s.sky(p,s.t,s.ob)[0]).T.ravel()
        y=s.obsxy.T.ravel()
        for it in range(3):
            f0=m(p); J=np.stack([(m(p+np.eye(6)[k]*[.1,.1,.1,.1,0,0][k])-f0)/.1 for k in range(4)],1)*W[:,None]
            q,*_=np.linalg.lstsq(J,(y-f0)*W,rcond=None); p=p+np.r_[q,0,0]
        r=(y-m(p))*W; return p,(r@r),np.linalg.inv(J.T@J)
    def elems(s,p):
        x,v=s.state(p); x=x-EPH['sun'](T0); v=v-EPH['sun'](T0,1); r=np.linalg.norm(x); mu=GMS; E=v@v/2-mu/r; a=-mu/2/E; h=np.cross(x,v)
        e=np.sqrt(max(0,1+2*E*(h@h)/mu**2)); eps=np.radians(23.4392911); inc=np.degrees(np.arccos((h@np.array([0,-np.sin(eps),np.cos(eps)]))/np.linalg.norm(h))); return a,e,inc,r
IDS=['R1400-S009','R1400-S068','R1400-S117','R1400-S140','R1400-S067']
def objs(ids=IDS):
    R=list(csv.DictReader(open('../f/detections.csv'))); return {i:Obj([r for r in R if r['id']==i]) for i in ids}
def family(o,ng=41,nv=31,emax=.98):
    """grid over distance and radial velocity: bound orbits, delta chi2<16"""
    d0={r['id']:r for r in csv.DictReader(open('../f/objects.csv'))}[o.id]; out=[]
    for d in np.linspace(float(d0['dist_lo_au'])-1.5,float(d0['dist_hi_au'])+1.5,ng):
        for vr in np.linspace(-.0038,.0038,nv):
            try: p,c,cov=o.fit4(1/d,vr)
            except Exception: continue
            a,e,i,r=o.elems(p)
            if a>0 and e<emax: out.append((p,c,cov,a,e,i))
    m=min(x[1] for x in out); return [x for x in out if x[1]<m+16]
if __name__=='__main__':
    import sys
    from concurrent.futures import ThreadPoolExecutor
    O=objs(IDS+['R1400-K006'])
    for i,o in O.items():
        F=family(o); d=np.array([1/x[0][4] for x in F]); c=np.array([x[1] for x in F]); w=np.exp(-.5*(c-c.min()))
        print(i,'n',len(F),'chi2min',round(c.min(),1),'dof',2*len(o.t)-6,'dist',round((w*d).sum()/w.sum(),2),'+-',round(np.sqrt((w*d*d).sum()/w.sum()-((w*d).sum()/w.sum())**2),2),'inc',round(F[c.argmin()][5],1))
        for ds in (60370,61033,61200,61290,61350,61385):
            t=np.array([ds+.2]); ob=obs_ctio(t); P=np.array([o.proj(o.sky(x[0],utc2tdb(t),ob)[0])[0] for x in F]); mu=(w[:,None]*P).sum(0)/w.sum(); Q=(P-mu); cv=(w[:,None,None]*Q[:,:,None]*Q[:,None,:]).sum(0)/w.sum(); ev=np.sqrt(np.linalg.eigvalsh(cv)); print('   ',ds,'offset"',mu.round(0),'1sig axes"',ev.round(1),'max range"',np.ptp(P,axis=0).round(0))
