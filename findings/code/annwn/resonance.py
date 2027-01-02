"""Neptune 5:4 resonance test: best orbit and 12 variations, 300,000 years, Sun and four giant planets.
Needs rebound, numpy, astropy. Usage: python3 resonance.py"""
import rebound,json,os,numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric_posvel as g
C=np.array(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'resonance_start.json')))['states']);t=Time(58774.000801,format='mjd',scale='tdb')
o=np.radians(23.4392911);Q=np.array([[1,0,0],[0,np.cos(o),np.sin(o)],[0,-np.sin(o),np.cos(o)]])
s=rebound.Simulation();s.units=('yr','AU','Msun')
for b,m in(('sun',1+6e-6),('jupiter',1/1047.3486),('saturn',1/3497.898),('uranus',1/22902.98),('neptune',1/19412.24)):
    p,v=g(b,t);x=Q@p.xyz.to_value('AU');w=Q@v.xyz.to_value('AU/d')*365.25;s.add(m=m,x=x[0],y=x[1],z=x[2],vx=w[0],vy=w[1],vz=w[2])
s.N_active=5
for c in C:
    x=Q@c[:3];w=Q@c[3:]*365.25;s.add(x=x[0],y=x[1],z=x[2],vx=w[0],vy=w[1],vz=w[2])
s.move_to_com();s.integrator="whfast";s.dt=.6
T=np.arange(0,3e5,300.);F=np.zeros((len(T),len(C)));A=F.copy();q=F.copy();mn=np.full(len(C),99.)
for i,tt in enumerate(T):
    s.integrate(tt,exact_finish_time=0);s.synchronize();com=s.com()if callable(getattr(s,'com',None)) else s.calculate_com(last=5);N=s.particles[4].orbit(primary=com)
    for k in range(len(C)):
        P=s.particles[5+k];b=P.orbit(primary=com);F[i,k]=np.degrees(5*b.l-4*N.l-b.pomega)%360;A[i,k]=b.a;q[i,k]=b.a*(1-b.e)
for k in range(len(C)):
    h=np.histogram(F[:,k],bins=36,range=(0,360))[0];print(k,'a %.2f-%.2f'%(A[:,k].min(),A[:,k].max()),'q %.1f-%.1f'%(q[:,k].min(),q[:,k].max()),'empty 10-deg bins of resonant angle',int((h==0).sum()),'range %d-%d'%(F[:,k].min(),F[:,k].max()))
