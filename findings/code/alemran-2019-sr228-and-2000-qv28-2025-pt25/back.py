"""WHFast encounter checks with initial massive-body states in planets.json."""
import ctypes as ct,numpy as np,rebound,os,time,json,subprocess,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
EPS=np.radians(84381.448/3600)
path=Path(rebound.__file__).parent
if not (path/'rebound.h').exists(): raise RuntimeError('Install REBOUND 4.6.0 with its headers')
with tempfile.TemporaryDirectory() as folder:
    shared=Path(folder)/'track.so'
    subprocess.run(['cc','-O3','-fPIC','-shared','-I',str(path),str(here/'track.c'),'-o',str(shared)],check=True)
    LIB=ct.CDLL(str(shared))
YR=365.25
def planets(small=True):
    p=json.loads((here/'planets.json').read_text())
    return p if small else p[:9]
ec=np.array([[1,0,0],[0,np.cos(EPS),np.sin(EPS)],[0,-np.sin(EPS),np.cos(EPS)]])
def run(X,dadt,pairs,years,dt=4.,nb=200,outdt=10.,small=True):
    """X: states (n,6) barycentric equatorial AU, AU/day at T0. dadt AU/Myr. Returns dict; distances in km, speeds in m/s, times in years before 2026.44"""
    X=np.asarray(X); n=len(X); s=rebound.Simulation(); s.G=39.476926421373; A=planets(small)
    for m,q in A: s.add(m=m,x=q[0],y=q[1],z=q[2],vx=q[3],vy=q[4],vz=q[5])
    for x in X: p=ec@x[:3]; v=ec@x[3:]*YR; s.add(m=0,x=p[0],y=p[1],z=p[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=len(A); s.move_to_com(); s.integrator='whfast'; s.dt=-dt/YR; s.ri_whfast.safe_mode=1; s.force_is_velocity_dependent=0
    da=np.ascontiguousarray(np.asarray(dadt,float)*1e-6); pa=np.array([p[0] for p in pairs],np.int32); pb=np.array([p[1] for p in pairs],np.int32); N=len(pairs); d=np.full(N,1e9); t=np.zeros(N); v=np.zeros(N); no=int(years/outdt)+1; bd=np.full((N,nb),1e9,np.float32); bv=np.zeros((N,nb),np.float32); el=np.zeros((no,n,6)); to=np.zeros(no); P=lambda a,T:a.ctypes.data_as(ct.POINTER(T))
    LIB.setup(ct.c_int(len(A)),ct.c_int(n),P(da,ct.c_double),ct.c_int(N),P(pa,ct.c_int),P(pb,ct.c_int),P(d,ct.c_double),P(t,ct.c_double),P(v,ct.c_double),ct.c_int(nb),ct.c_double(years/nb),P(bd,ct.c_float),P(bv,ct.c_float),ct.c_double(outdt),ct.c_int(no),P(el,ct.c_double),P(to,ct.c_double))
    s.additional_forces=LIB.force; s.heartbeat=LIB.beat; s.integrate(-years,exact_finish_time=0); AU=149597870.7; KS=AU/(YR*86400)*1000
    return dict(d=np.sqrt(d)*AU,t=-t,v=np.sqrt(v)*KS,bd=np.sqrt(bd)*AU,bv=np.sqrt(bv)*KS,el=el,T=-to,bw=years/nb)
