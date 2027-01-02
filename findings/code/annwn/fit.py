#!/usr/bin/env python3
"""Fit one orbit to astrometry.csv (Sun and eight planets as point masses, light-travel time) and
predict each night from the others. Needs numpy, scipy, astropy. Usage: python3 fit.py"""
import csv,json,os,numpy as np,astropy.units as u
from astropy.time import Time
from astropy.coordinates import EarthLocation,get_body_barycentric_posvel as pv
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
H=os.path.dirname(os.path.abspath(__file__));C=173.1446326846693;K=0.01720209895**2;T0=58774.000801;AU=u.AU
R=list(csv.DictReader(open(H+'/astrometry.csv')));col=lambda c:np.array([float(r[c]) for r in R])
m,ra,de=col('mid_mjd_utc'),col('ra_deg'),col('dec_deg');FL=.07  # arcsec, added for star catalogue and timing errors
sa,sd=np.hypot(col('ra_err_arcsec'),FL),np.hypot(col('dec_err_arcsec'),FL);night=np.floor(m).astype(int)
loc=EarthLocation.from_geodetic(-70.80649*u.deg,-30.16606*u.deg,2215*u.m);t=Time(m,format='mjd',scale='utc')
E=pv('earth',t)[0].xyz.to_value(AU).T+loc.get_gcrs(t).cartesian.xyz.to_value(AU).T;tt=t.tdb.mjd
M=dict(sun=1,mercury=1/6023600,venus=1/408523.7,earth=1/328900.56,mars=1/3098708,jupiter=1/1047.3486,saturn=1/3497.898,uranus=1/22902.98,neptune=1/19412.24)
g=np.arange(57300,60000,2.);G=Time(g,format='mjd',scale='tdb');P=[(K*w,CubicSpline(g,pv(b,G)[0].xyz.to_value(AU).T)) for b,w in M.items()]
def f(s,y):
    a=np.zeros(3)
    for k,c in P: d=c(s)-y[:3];a+=k*d/(d@d)**1.5
    return np.r_[y[3:],a]
def sky(y):
    s=[solve_ivp(f,(T0,e),y,rtol=1e-10,atol=1e-12,dense_output=True,max_step=40).sol for e in(57310,59990)]
    p=lambda x:np.array([s[int(q>=T0)](q)[:3] for q in x]);q=p(tt)-E
    for _ in range(2): q=p(tt-np.linalg.norm(q,axis=1)/C)-E
    return np.degrees(np.arctan2(q[:,1],q[:,0]))%360,np.degrees(np.arcsin(q[:,2]/np.linalg.norm(q,axis=1)))
S=np.r_[np.ones(3)*30,np.ones(3)*.003]
def miss(x): a,d=sky(x*S);return (a-ra)*np.cos(np.radians(de))*3600,(d-de)*3600
def fit(x,k): return least_squares(lambda x:(lambda q:np.r_[(q[0]/sa)[k],(q[1]/sd)[k]])(miss(x)),x,x_scale='jac',diff_step=1e-6,max_nfev=10)
def el(y,GM):
    o=np.radians(23.4392911);Q=np.array([[1,0,0],[0,np.cos(o),np.sin(o)],[0,-np.sin(o),np.cos(o)]]);x,v=Q@y[:3],Q@y[3:];n=np.linalg.norm
    r=n(x);h=np.cross(x,v);a=1/(2/r-v@v/GM);e=np.cross(v,h)/GM-x/r;c=n(e);N=np.array([-h[1],h[0],0]);nu=np.arctan2(np.cross(e,x)@h/n(h),e@x)
    w=np.arctan2(np.cross(N,e)@h/n(h),N@e);A=2*np.arctan2(np.sqrt(1-c)*np.sin(nu/2),np.sqrt(1+c)*np.cos(nu/2))
    return dict(a=a,e=c,i=np.degrees(np.arccos(h[2]/n(h))),node=np.degrees(np.arctan2(h[0],-h[1]))%360,peri=np.degrees(w)%360,M=np.degrees(A-c*np.sin(A))%360,n=np.degrees(np.sqrt(GM/a**3)),q=a*(1-c),Q=a*(1+c),period_yr=2*np.pi*np.sqrt(a**3/GM)/365.25)
al=np.ones(len(m),bool);b=fit(np.array(json.load(open(H+'/start.json'))['state'])/S,al);x,y=miss(b.x);d=np.hypot(x,y)
su=pv('sun',Time(T0,format='mjd',scale='tdb'));sun=np.r_[su[0].xyz.to_value(AU),su[1].xyz.to_value('AU/d')]
L=np.linalg.cholesky(np.linalg.inv(b.jac.T@b.jac));Z=[(b.x+L@z)*S for z in np.random.default_rng(1).standard_normal((2000,6))]
out=dict(epoch_mjd_tdb=T0,chi2=2*b.cost,dof=2*len(m)-6,rms_arcsec=float(np.sqrt((d**2).mean())),largest_miss_arcsec=float(d.max()),state_icrf_au_aud=list(b.x*S))
for nm,off,GM in(('barycentric',0,K*1.0013418),('heliocentric',sun,K)):
    e=el(b.x*S-off,GM);Y=[el(z-off,GM) for z in Z];out[nm]={k:[float(v),float(np.std([q[k] for q in Y]))] for k,v in e.items()}
lo={}
for n in sorted(set(night)):
    k=night!=n;q=fit(b.x,k);w=np.hypot(*miss(q.x))[~k];lo[Time(n,format='mjd').iso[:10]]=round(float(w.max()),2)
out['each_night_predicted_from_the_others_arcsec']=lo;json.dump(out,open(H+'/results.json','w'),indent=1);print(json.dumps(out,indent=1))
