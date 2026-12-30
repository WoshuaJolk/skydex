"""Planets (JPL DE421), orbital elements and averaged orbits."""
import numpy as np, rebound, os, warnings
warnings.filterwarnings("ignore")
import skyfield_data
from jplephem.spk import SPK
JD=2461200.5
spkf=SPK.open(os.path.join(skyfield_data.get_skyfield_data_path(),'de421.bsp'))
AU=149597870.7;GMS=0.00029591220828559115
INV={1:6023682.,2:408523.72,3:328900.56,4:3098703.6,5:1047.348625,6:3497.9018,7:22902.98,8:19412.26}
ob=np.deg2rad(84381.448/3600);RE=np.array([[1,0,0],[0,np.cos(ob),np.sin(ob)],[0,-np.sin(ob),np.cos(ob)]])
def planet(n):
    p,v=spkf[0,n].compute_and_differentiate(JD);return RE@p/AU,RE@v/AU
def kepstate(e,a,inc,Om,w,M,mu=GMS):
    E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=np.sqrt(mu/a**3);r=a*(1-e*np.cos(E));b=np.sqrt(1-e*e)
    x=a*(np.cos(E)-e);y=a*b*np.sin(E);vx=-a*a*n*np.sin(E)/r;vy=a*a*n*b*np.cos(E)/r
    cO,sO,cw,sw,ci,si=np.cos(Om),np.sin(Om),np.cos(w),np.sin(w),np.cos(inc),np.sin(inc)
    P=np.stack([cO*cw-sO*sw*ci,sO*cw+cO*sw*ci,sw*si],-1);Q=np.stack([-cO*sw-sO*cw*ci,-sO*sw+cO*cw*ci,cw*si],-1)
    return x[:,None]*P+y[:,None]*Q,vx[:,None]*P+vy[:,None]*Q
def elems(X,V,mu):
    r=np.sqrt((X**2).sum(1));aa=1/(2/r-(V**2).sum(1)/mu);h=np.cross(X,V);ev=np.cross(V,h)/mu-X/r[:,None]
    hn=np.sqrt((h**2).sum(1));inc=np.arccos(h[:,2]/hn);Om=np.arctan2(h[:,0],-h[:,1])
    e=np.sqrt((ev**2).sum(1));cw=ev[:,0]*np.cos(Om)+ev[:,1]*np.sin(Om)
    return aa,e,inc,Om,np.arctan2(ev[:,2]/np.sin(inc),cw)
def makesim(O,inner=False):
    s=rebound.Simulation();s.G=GMS;x0,v0=planet(10);pl=(1,2,3,4,5,6,7,8) if inner else (5,6,7,8)
    m0=1.0 if inner else 1+sum(1/INV[k] for k in(1,2,3,4))
    s.add(m=m0,x=x0[0],y=x0[1],z=x0[2],vx=v0[0],vy=v0[1],vz=v0[2])
    for n in pl:
        x,v=planet(n);s.add(m=1/INV[n],x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=s.N;X,V=kepstate(O[:,1],O[:,2],*np.deg2rad(O[:,3:7]).T);X=X+x0;V=V+v0
    for k in range(len(O)):s.add(x=X[k,0],y=X[k,1],z=X[k,2],vx=V[k,0],vy=V[k,1],vz=V[k,2])
    s.move_to_com();s.integrator='whfast';return s,s.N_active,m0
def track(O,years,dt=40.,every=5,win=120.,sign=1,inner=False):
    """mean elements (a,k,h,q,p) in consecutive windows of win years"""
    s,na,m0=makesim(O,inner);s.dt=sign*dt;n=int(round(win*365.25/dt/every));nw=int(round(years/win))
    w=np.hanning(n+2)[1:-1];w/=w.sum();N=s.N;XX=np.zeros((N,3));VV=np.zeros((N,3));out=np.zeros((nw,N-na,5))
    for q in range(nw):
        for j in range(n):
            s.steps(every);s.synchronize();s.serialize_particle_data(xyz=XX,vxvyvz=VV)
            aa,e,i,Om,om=elems(XX[na:]-XX[0],VV[na:]-VV[0],GMS*m0);vp=Om+om
            out[q]+=w[j]*np.stack([aa,e*np.cos(vp),e*np.sin(vp),np.sin(i)*np.cos(Om),np.sin(i)*np.sin(Om)],1)
    return out
