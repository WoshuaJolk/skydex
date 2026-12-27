"""Barycentric two-body helpers: elements -> state, propagation, observer geometry. ICRF axes, AU, days."""
import numpy as np
from numba import njit, prange
from astropy.time import Time
from astropy.coordinates import get_body_barycentric_posvel, EarthLocation
import astropy.units as u
GMS=0.01720209895**2; GMB=GMS*1.0013414; C=173.1446326846693
EPS=np.radians(84381.448/3600); CE,SE=np.cos(EPS),np.sin(EPS)
SITES={'k4m':(-111.5997,31.9634,2120.),'ksb':(-111.6004,31.9629,2071.),'c4d':(-70.80628,-30.169,2215.)}
def ecl2eq(v): v=np.asarray(v); return np.stack([v[...,0],CE*v[...,1]-SE*v[...,2],SE*v[...,1]+CE*v[...,2]],-1)
def sun_bary(mjd):
    p,v=get_body_barycentric_posvel('sun',Time(mjd,format='mjd',scale='tdb')); return p.xyz.to_value(u.au).T,v.xyz.to_value(u.au/u.day).T
def observer_bary(mjd_utc,site):
    t=Time(np.atleast_1d(mjd_utc),format='mjd',scale='utc'); p=get_body_barycentric_posvel('earth',t)[0].xyz.to_value(u.au).T
    lon,lat,h=SITES[site]; g=EarthLocation.from_geodetic(lon*u.deg,lat*u.deg,h*u.m).get_gcrs_posvel(t)[0].xyz.to_value(u.au).T
    return p+g
@njit(cache=True,fastmath=False)
def _stumpff(z):
    if z>1e-6: s=np.sqrt(z); return (1-np.cos(s))/z,(s-np.sin(s))/(s*s*s)
    if z<-1e-6: s=np.sqrt(-z); return (np.cosh(s)-1)/(-z),(np.sinh(s)-s)/(s*s*s)
    return .5-z/24,1/6-z/120
@njit(cache=True)
def kprop(x0,y0,z0,u0,v0,w0,dt,mu):
    """universal-variable two-body propagation (scalar), position only"""
    r=np.sqrt(x0*x0+y0*y0+z0*z0); rv=x0*u0+y0*v0+z0*w0; al=2/r-(u0*u0+v0*v0+w0*w0)/mu; sm=np.sqrt(mu); x=sm*dt/r
    for _ in range(60):
        z=al*x*x; c2,c3=_stumpff(z)
        f=rv/sm*x*x*c2+(1-al*r)*x*x*x*c3+r*x-sm*dt; fp=rv/sm*x*(1-z*c3)+(1-al*r)*x*x*c2+r; d=f/fp; x-=d
        if abs(d)<1e-11: break
    z=al*x*x; c2,c3=_stumpff(z); ff=1-x*x/r*c2; g=dt-x*x*x/sm*c3
    return ff*x0+g*u0,ff*y0+g*v0,ff*z0+g*w0
@njit(cache=True,parallel=True)
def ephem(R0,V0,t0,t,obs,mu):
    """N orbits x M epochs -> ra,dec (rad), topocentric dist, bary dist; light-time corrected"""
    n=R0.shape[0]; m=t.shape[0]; ra=np.empty((n,m)); de=np.empty((n,m)); D=np.empty((n,m)); RB=np.empty((n,m))
    for i in prange(n):
        for j in range(m):
            lt=0.; px=py=pz=dx=dy=dz=dd=0.
            for _ in range(2):
                px,py,pz=kprop(R0[i,0],R0[i,1],R0[i,2],V0[i,0],V0[i,1],V0[i,2],t[j]-t0[i]-lt,mu)
                dx=px-obs[j,0]; dy=py-obs[j,1]; dz=pz-obs[j,2]; dd=np.sqrt(dx*dx+dy*dy+dz*dz); lt=dd/173.1446326846693
            ra[i,j]=np.arctan2(dy,dx)%(2*np.pi); de[i,j]=np.arcsin(dz/dd); D[i,j]=dd; RB[i,j]=np.sqrt(px*px+py*py+pz*pz)
    return ra,de,D,RB
def elements_to_state(a,e,i,om,w,M,mu=GMS):
    i,om,w,M=map(np.radians,(i,om,w,M)); E=M+e*np.sin(M)
    for _ in range(100): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    P=np.stack([np.cos(om)*np.cos(w)-np.sin(om)*np.sin(w)*np.cos(i),np.sin(om)*np.cos(w)+np.cos(om)*np.sin(w)*np.cos(i),np.sin(w)*np.sin(i)],-1)
    Q=np.stack([-np.cos(om)*np.sin(w)-np.sin(om)*np.cos(w)*np.cos(i),-np.sin(om)*np.sin(w)+np.cos(om)*np.cos(w)*np.cos(i),np.cos(w)*np.sin(i)],-1)
    n=np.sqrt(mu/a**3); b=np.sqrt(1-e*e); r=1-e*np.cos(E)
    X=(a*(np.cos(E)-e))[:,None]*P+(a*b*np.sin(E))[:,None]*Q; V=(-a*n*np.sin(E)/r)[:,None]*P+(a*n*b*np.cos(E)/r)[:,None]*Q
    return ecl2eq(X),ecl2eq(V)
def unpack_epoch(s):
    c={**{str(k):k for k in range(10)},**{chr(55+k):k for k in range(10,36)}}
    return Time(f"{ {'I':18,'J':19,'K':20}[s[0]]}{s[1:3]}-{c[s[3]]:02d}-{c[s[4]]:02d}",scale='tdb').mjd
def load_distant(path):
    import pandas as pd
    R=[]
    for l in open(path):
        try: R.append((l[166:194].strip() or l[:7].strip(),float(l[8:13]),unpack_epoch(l[20:25]),*[float(l[a:b]) for a,b in((92,103),(70,79),(59,68),(48,57),(37,46),(26,35))],l[127:136].strip()))
        except Exception: pass
    d=pd.DataFrame(R,columns=['name','H','ep','a','e','i','node','peri','M','arc']); d=d[(d.e<0.995)&(d.a>0)].reset_index(drop=True)
    X,V=elements_to_state(*[d[c].values for c in('a','e','i','node','peri','M')]); S=np.zeros_like(X); SV=np.zeros_like(X)
    for ep in d.ep.unique(): m=(d.ep==ep).values; p,v=sun_bary(ep); S[m]=p; SV[m]=v
    return d,X+S,V+SV
