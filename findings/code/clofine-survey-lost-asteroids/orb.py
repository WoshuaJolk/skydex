
"""Clofine Survey, orbit tools. Barycentric N-body motion (Sun, planets, Moon, Pluto from JPL DE440; Sun's relativity; Earth's flattening),
astrometric places with light time, brightness by the H-G law, and a least-squares orbit update."""
import numpy as np, json, os, re
from numba import njit, prange
from scipy.integrate._ivp import dop853_coefficients as dc
AU=149597870.7; DAY=86400.0; CL=299792.458*DAY/AU; OBL=np.deg2rad(84381.448/3600)
A=np.ascontiguousarray(dc.A[:12,:12]); B=np.ascontiguousarray(dc.B); CC=np.ascontiguousarray(dc.C[:12]); E3=np.ascontiguousarray(dc.E3); E5=np.ascontiguousarray(dc.E5)
# GM in AU^3/day^2, DE440: Sun, Mercury, Venus, Earth, Moon, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto
GM=np.array([0.2959122082841196e-03,0.4912500194889318e-10,0.7243452332644119e-09,0.8887692446707102e-09,0.1093189462402435e-10,0.9549548829725812e-10,0.2825345825225792e-06,0.8459705993376290e-07,0.1292026564968240e-07,0.1524357347885194e-07,0.2175096464893358e-11])
J2E=1.0826e-3; RE=6378.137/AU
class Eph: pass
def load(path, t0=2455500.0, t1=2462000.0):
    from jplephem.spk import SPK
    k=SPK.open(path); segs=[(0,10),(0,1),(0,2),(0,3),(3,399),(3,301),(0,4),(0,5),(0,6),(0,7),(0,8),(0,9)]
    co=[]; meta=np.zeros((len(segs),5)); st=0
    for i,s in enumerate(segs):
        ini,dt,c=k[s].load_array(); ini=ini+0.0
        a=max(0,int((t0-ini)//dt)); b=min(c.shape[1],int((t1-ini)//dt)+1)
        c=np.array(c[:,a:b,:],dtype=float)/AU; n=c.shape[2]
        x=np.transpose(c,(1,0,2)).reshape(-1); co.append(x); meta[i]=(st,n,ini+a*dt,dt,b-a); st+=len(x)
    return np.concatenate(co),meta
@njit(cache=True)
def seg(co,meta,i,t,p,v,want_v):
    st=int(meta[i,0]); n=int(meta[i,1]); u=(t-meta[i,2])/meta[i,3]; r=int(np.floor(u))
    if r<0: r=0
    if r>=int(meta[i,4]): r=int(meta[i,4])-1
    x=2*(u-r)-1; b=st+r*3*n
    for k in range(3):
        o=b+k*n
        # Clenshaw for value, recurrence for derivative
        t0=1.0; t1=x; s=co[o]+co[o+1]*x; d0=0.0; d1=1.0; ds=co[o+1]
        for j in range(2,n):
            t2=2*x*t1-t0; s+=co[o+j]*t2
            if want_v: d2=2*t1+2*x*d1-d0; ds+=co[o+j]*d2; d0=d1; d1=d2
            t0=t1; t1=t2
        p[k]=s
        if want_v: v[k]=ds*2/meta[i,3]
@njit(cache=True)
def bodies(co,meta,t,P,VS):
    """positions of the 11 bodies, and the Sun's velocity"""
    p=np.empty(3); v=np.empty(3); e=np.empty(3)
    seg(co,meta,0,t,p,VS,True); P[0]=p
    seg(co,meta,1,t,p,v,False); P[1]=p
    seg(co,meta,2,t,p,v,False); P[2]=p
    seg(co,meta,3,t,e,v,False)
    seg(co,meta,4,t,p,v,False); P[3]=e+p
    seg(co,meta,5,t,p,v,False); P[4]=e+p
    for j in range(6): 
        seg(co,meta,6+j,t,p,v,False); P[5+j]=p
@njit(cache=True)
def rhs(t,y,out,co,meta,GMv,P,VS):
    bodies(co,meta,t,P,VS)
    ax=ay=az=0.0
    for j in range(11):
        dx=P[j,0]-y[0]; dy=P[j,1]-y[1]; dz=P[j,2]-y[2]; r2=dx*dx+dy*dy+dz*dz; r3=r2*np.sqrt(r2); g=GMv[j]/r3
        ax+=g*dx; ay+=g*dy; az+=g*dz
        if j==0:   # Schwarzschild term of the Sun
            r=np.sqrt(r2); rx=-dx; ry=-dy; rz=-dz; vx=y[3]-VS[0]; vy=y[4]-VS[1]; vz=y[5]-VS[2]
            v2=vx*vx+vy*vy+vz*vz; rv=rx*vx+ry*vy+rz*vz; f=GMv[0]/(CL*CL*r3); a=4*GMv[0]/r-v2; b=4*rv
            ax+=f*(a*rx+b*vx); ay+=f*(a*ry+b*vy); az+=f*(a*rz+b*vz)
        if j==3 and r2<0.0009:   # Earth's flattening, pole along the z axis of J2000
            r=np.sqrt(r2); x=-dx; yy=-dy; z=-dz; q=1.5*J2E*GMv[3]*RE*RE/(r2*r3); s=5*z*z/r2
            ax+=q*x*(s-1); ay+=q*yy*(s-1); az+=q*z*(s-3)
    out[0]=y[3]; out[1]=y[4]; out[2]=y[5]; out[3]=ax; out[4]=ay; out[5]=az
@njit(cache=True)
def prop(y0,t0,times,co,meta,GMv,A,B,CC,E3,E5,rtol,atol,hmax):
    """states at times (sorted away from t0, one direction)"""
    n=len(times); Y=np.empty((n,6)); K=np.empty((13,6)); P=np.empty((11,3)); VS=np.empty(3)
    y=y0.copy(); t=t0; yn=np.empty(6); tmp=np.empty(6)
    if n==0: return Y
    s=1.0 if times[-1]>=t0 else -1.0
    rhs(t,y,K[0],co,meta,GMv,P,VS); h=min(0.5,hmax)
    for i in range(n):
        te=times[i]
        while s*(te-t)>1e-10:
            hh=min(h,s*(te-t)); trunc=hh<h
            while True:
                H=s*hh
                for m in range(1,12):
                    for c in range(6):
                        a=0.0
                        for q in range(m): a+=A[m,q]*K[q,c]
                        tmp[c]=y[c]+H*a
                    rhs(t+CC[m]*H,tmp,K[m],co,meta,GMv,P,VS)
                for c in range(6):
                    a=0.0
                    for q in range(12): a+=B[q]*K[q,c]
                    yn[c]=y[c]+H*a
                rhs(t+H,yn,K[12],co,meta,GMv,P,VS)
                e5=0.0; e3=0.0
                for c in range(6):
                    a=0.0; b=0.0
                    for q in range(13): a+=E5[q]*K[q,c]; b+=E3[q]*K[q,c]
                    sc=atol+rtol*max(abs(y[c]),abs(yn[c])); e5+=(a/sc)**2; e3+=(b/sc)**2
                if e5==0 and e3==0: er=0.0
                else: er=hh*e5/np.sqrt((e5+0.01*e3)*6)
                if er<1 or hh<1e-6: break
                hh=hh*max(0.2,0.9*er**(-0.125)); trunc=False
            t=t+s*hh; y[:]=yn; K[0]=K[12]
            f=5.0 if er==0 else min(5.0,max(0.2,0.9*er**(-0.125)))
            if trunc: h=max(h,hh*f) if f>1 else hh*f
            else: h=hh*f
            if h>hmax: h=hmax
        Y[i]=y
    return Y
@njit(parallel=True,cache=True)
def prop_many(Y0,T0,times,co,meta,GMv,A,B,CC,E3,E5,rtol,atol,hmax):
    n=Y0.shape[0]; m=len(times); O=np.empty((n,m,6))
    for i in prange(n):
        t0=T0[i]; k=np.searchsorted(times,t0)
        if k<m: O[i,k:]=prop(Y0[i],t0,times[k:],co,meta,GMv,A,B,CC,E3,E5,rtol,atol,hmax)
        if k>0: O[i,:k]=prop(Y0[i],t0,times[:k][::-1].copy(),co,meta,GMv,A,B,CC,E3,E5,rtol,atol,hmax)[::-1]
    return O
class Orb:
    def __init__(s,path,**k): s.co,s.meta=load(path,**k)
    def prop(s,Y0,T0,times,rtol=1e-12,atol=1e-14,hmax=10.0):
        Y0=np.atleast_2d(np.asarray(Y0,float)); T0=np.broadcast_to(np.asarray(T0,float),(len(Y0),)).copy(); times=np.asarray(times,float)
        o=np.argsort(times,kind='stable'); R=np.empty((len(Y0),len(times),6)); R[:,o]=prop_many(Y0,T0,times[o],s.co,s.meta,GM,A,B,CC,E3,E5,rtol,atol,hmax); return R
    def body(s,i,t):
        t=np.atleast_1d(np.asarray(t,float)); return _many(s.co,s.meta,i,t)
@njit(parallel=True,cache=True)
def _many(co,meta,i,t):
    n=len(t); P=np.empty((n,3)); V=np.empty((n,3))
    for k in prange(n):
        p=np.empty(3); v=np.empty(3)
        if i<4: seg(co,meta,i,t[k],p,v,True)
        elif i==100:   # Earth itself
            q=np.empty(3); w=np.empty(3); seg(co,meta,3,t[k],p,v,True); seg(co,meta,4,t[k],q,w,True); p=p+q; v=v+w
        else: seg(co,meta,i,t[k],p,v,True)
        P[k]=p; V[k]=v
    return P,V
def kepler(M,e):
    E=np.where(e<1,M+e*np.sin(M),np.arcsinh(M/np.maximum(e,1.0001)))
    for _ in range(60):
        f=np.where(e<1,E-e*np.sin(E)-M,e*np.sinh(E)-E-M); d=np.where(e<1,1-e*np.cos(E),e*np.cosh(E)-1); E=E-f/d
    return E
def elem2state(el,t,orb):
    """el: e,q,tp,node,peri,i (deg, JD TDB, AU), rows; heliocentric J2000 ecliptic -> barycentric equatorial state at t"""
    el=np.atleast_2d(el); e,q,tp,om,w,inc=el.T; om,w,inc=np.deg2rad(om),np.deg2rad(w),np.deg2rad(inc); k2=GM[0]
    a=q/(1-e); n=np.sqrt(k2/np.abs(a)**3); M=n*(t-tp); Mw=np.where(e<1,(M+np.pi)%(2*np.pi)-np.pi,M); E=kepler(Mw,e)
    ce=np.where(e<1,np.cos(E),np.cosh(E)); se=np.where(e<1,np.sin(E),np.sinh(E)); r=np.abs(a)*np.abs(1-e*ce)
    X=np.where(e<1,a*(ce-e),np.abs(a)*(e-ce)); Y=np.abs(a)*np.sqrt(np.abs(1-e*e))*se; f=np.sqrt(k2*np.abs(a))/r; VX=-f*se; VY=f*np.sqrt(np.abs(1-e*e))*ce
    cO,sO,cw,sw,ci,si=np.cos(om),np.sin(om),np.cos(w),np.sin(w),np.cos(inc),np.sin(inc)
    Px,Py,Pz=cO*cw-sO*sw*ci,sO*cw+cO*sw*ci,sw*si; Qx,Qy,Qz=-cO*sw-sO*cw*ci,-sO*sw+cO*cw*ci,cw*si
    p=np.stack([X*Px+Y*Qx,X*Py+Y*Qy,X*Pz+Y*Qz],1); v=np.stack([VX*Px+VY*Qx,VX*Py+VY*Qy,VX*Pz+VY*Qz],1)
    c,s=np.cos(OBL),np.sin(OBL); R=np.array([[1,0,0],[0,c,-s],[0,s,c]]); p=p@R.T; v=v@R.T
    sp,sv=orb.body(0,[t]); return np.hstack([p+sp,v+sv])
def sbdb(path):
    j=json.load(open(path)); o=j['orbit']; H=None
    for p in j.get('phys_par',[]):
        if p['name']=='H': H=float(p['value'])
    g=lambda L:{x['name']:float(x['value']) for x in L if x.get('value') is not None}
    k=['e','q','tp','node','peri','i']; nm={'om':'node','w':'peri'}
    c=o.get('covariance'); r=dict(H=H,first=o.get('first_obs'),last=o.get('last_obs'),arc=o.get('data_arc'),cc=o.get('condition_code'),nobs=o.get('n_obs_used'),rms=o.get('rms'),soln=o.get('soln_date'),orbit_id=o.get('orbit_id'))
    E=g(o['elements']); E={nm.get(a,a):b for a,b in E.items()}
    if c and c.get('data'):
        lab=c['labels']; X=g(c['elements']) if c.get('elements') else E; X={nm.get(a,a):b for a,b in X.items()}; D=np.array(c['data'],float); ix=[lab.index(a) for a in k]
        r.update(epoch=float(c['epoch']),el=np.array([X[a] for a in k]),cov=D[np.ix_(ix,ix)],extra=[l for l in lab if l not in k],labels=lab)
    else: r.update(epoch=float(o['epoch']),el=np.array([E[a] for a in k]),cov=None,extra=[])
    return r
def obscodes(path):
    d={}
    for l in open(path,encoding='utf8',errors='replace'):
        if len(l)>30 and re.match(r'^[0-9A-Z][0-9A-Z]{2} ',l):
            try: d[l[:3]]=(float(l[4:13]),float(l[13:21]),float(l[21:30]),l[30:].strip())
            except ValueError: d[l[:3]]=(None,None,None,l[30:].strip())
    return d
_iers=False
def site(code,t_utc,codes,orb,velocity=False):
    """barycentric position of an observatory (AU) and the times in TDB; t_utc as JD UTC"""
    global _iers
    from astropy.time import Time
    from astropy.coordinates import EarthLocation
    import astropy.units as u
    from astropy.utils import iers
    if not _iers: iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'; iers.conf.auto_max_age=None; _iers=True
    T=Time(np.asarray(t_utc,float),format='jd',scale='utc'); tdb=T.tdb.jd; E,EV=orb.body(100,tdb)
    lon,rc,rs,_=codes[code]
    if lon is None: raise ValueError('no place for '+code)
    if rc==0 and rs==0: return E,tdb
    loc=EarthLocation.from_geocentric(6378137.0*rc*np.cos(np.deg2rad(lon))*u.m,6378137.0*rc*np.sin(np.deg2rad(lon))*u.m,6378137.0*rs*u.m)
    p,_v=loc.get_gcrs_posvel(T); return E+p.xyz.to_value(u.km).T.reshape(-1,3)/AU,tdb
def place(Y,acc_sun,O,orb,tdb):
    """astrometric RA, Dec (deg) and distance of states Y (n,6) at times tdb seen from O (n,3); second order in light time"""
    r=Y[...,:3]; v=Y[...,3:]; S,_=orb.body(0,tdb); d=r-S; a=-GM[0]*d/np.sum(d*d,-1,keepdims=True)**1.5
    tau=np.linalg.norm(r-O,axis=-1)/CL
    for _ in range(3):
        q=r-v*tau[...,None]+0.5*a*tau[...,None]**2-O; tau=np.linalg.norm(q,axis=-1)/CL
    D=np.linalg.norm(q,axis=-1); ra=np.rad2deg(np.arctan2(q[...,1],q[...,0]))%360; de=np.rad2deg(np.arcsin(q[...,2]/D)); return ra,de,D
def vmag(H,Y,O,orb,tdb,G=0.15):
    S,_=orb.body(0,tdb); d=Y[...,:3]-S; r=np.linalg.norm(d,axis=-1); q=Y[...,:3]-O; D=np.linalg.norm(q,axis=-1)
    ca=np.sum(d*q,-1)/(r*D); al=np.arccos(np.clip(ca,-1,1)); t=np.tan(al/2); p1=np.exp(-3.33*t**0.63); p2=np.exp(-1.87*t**1.22)
    return H+5*np.log10(r*D)-2.5*np.log10(np.maximum((1-G)*p1+G*p2,1e-12)),np.rad2deg(al),r,D
