"""Which distances from the Sun fit the six positions? Usage: python3 orbit_range.py positions.csv
Two-body motion round the Sun. Distance and line-of-sight speed are held at each trial value and the rest is fitted."""
import sys,csv,numpy as np,astropy.units as u
from astropy.time import Time
from astropy.coordinates import EarthLocation,get_body_barycentric as bary
from scipy.optimize import least_squares
GS=2.959122082855911e-4;AR=206264.806;C=173.14463
Q=np.array([[float(r[k]) for k in('jd_utc','ra_deg','dec_deg','error_arcsec')] for r in csv.DictReader(open(sys.argv[1]))])
SITE=EarthLocation.from_geodetic(-70.80649*u.deg,-30.16606*u.deg,2215*u.m)
def obs(t,geo=False):
    T=Time(t,format='jd',scale='utc');e=(bary('earth',T)-bary('sun',T)).xyz.to(u.au).value
    return e if geo else e+SITE.get_gcrs_posvel(T)[0].xyz.to(u.au).value
def step(x,v,dt):
    n=20;h=dt/n;f=lambda x:-GS*x/np.linalg.norm(x)**3
    for _ in range(n): v=v+f(x)*h/2;x=x+v*h;v=v+f(x)*h/2
    return x
E=[obs(q[0]) for q in Q];T0=Q[:,0].mean();G0=obs(T0,1);GV=obs(T0+.5,1)-obs(T0-.5,1)
def pred(p,t,e):
    d=step(p[:3],p[3:],t-T0)-e
    for _ in range(3): d=step(p[:3],p[3:],t-np.linalg.norm(d)/C-T0)-e
    d/=np.linalg.norm(d);return np.degrees(np.arctan2(d[1],d[0]))%360,np.degrees(np.arcsin(d[2]))
def fit(D,vr):
    r0,d0=Q[:,1].mean(),Q[:,2].mean()
    def st(y):
        r,d=np.radians(r0+y[0]/3600),np.radians(d0+y[1]/3600);w=np.array([np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]);a=np.array([-np.sin(r),np.cos(r),0]);b=np.cross(w,a)
        return np.r_[G0+D*w,GV-w*(GV@w)+vr*w+D*(y[2]*a+y[3]*b)/AR]
    def res(y):
        o=[]
        for q,e in zip(Q,E): a=pred(st(y),q[0],e);o+=[(a[0]-q[1])*np.cos(np.radians(q[2]))*3600/q[3],(a[1]-q[2])*3600/q[3]]
        return np.array(o)
    s=least_squares(res,[0,0,-155.,-17.]);p=st(s.x);r=np.linalg.norm(p[:3]);return r,1/(2/r-p[3:]@p[3:]/GS),2*s.cost
R=[(D,vr)+fit(D,vr) for D in np.arange(6,20,1.) for vr in(-.003,0,.003)]
R=[x for x in R if x[3]>0];m=min(x[4] for x in R)
for x in R:
    if x[1]==0: print('distance from Earth %4.1f au, from Sun %4.1f au, chi-squared %.1f'%(x[0],x[2],x[4]))
ok=[x[2] for x in R if x[4]<m+4];print('best chi-squared %.1f; distance from the Sun within 2 sigma: %.0f to %.0f au'%(m,min(ok),max(ok)))
