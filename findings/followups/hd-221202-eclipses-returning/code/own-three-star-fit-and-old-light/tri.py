import ctypes,numpy as np,os
H=os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(H+'/libtri.so'):os.system(f'cc -O3 -march=native -shared -fPIC {H}/orbit.c -o {H}/libtri.so -lm')
L=ctypes.CDLL(H+'/libtri.so');dp=ctypes.POINTER(ctypes.c_double);pt=lambda a:a.ctypes.data_as(dp);cd=ctypes.c_double
L.traj.argtypes=[dp,cd,ctypes.c_int,dp,dp];L.flux.argtypes=[ctypes.c_int,dp,cd,cd,dp,cd,cd,cd,dp]
T0=2459700.;B0=2457000-T0
RS=215.032;D2=np.pi/180;yr=lambda t:2000+(t+T0-2451544.5)/365.25
def traj(p,t,h=.05):
    t=np.ascontiguousarray(t,float);p=np.ascontiguousarray(p,float);o=np.zeros((len(t),7));L.traj(pt(p),h,len(t),pt(t),pt(o));return o
def flux(o,R1,R2,l=0.,l3=0.,u=(.55,.18)):
    l=np.full(len(o),float(l));f=np.zeros(len(o));L.flux(len(o),pt(o),R1,R2,pt(l),l3,*u,pt(f));return f
def line(o,t):
    """straight-line pass near time t: time and signed distance of closest approach (solar radii), speed (solar radii/d)"""
    v=np.hypot(o[:,3],o[:,4]);return t-(o[:,0]*o[:,3]+o[:,1]*o[:,4])/v**2,(o[:,0]*o[:,4]-o[:,1]*o[:,3])/v*RS*np.where(o[:,2]<0,1,-1),v*RS
def ecl(p,lo,hi,h=.05):
    """all conjunctions: time, distance, star 2 in front?"""
    t=np.arange(lo,hi,.25);o=traj(p,t,h);f=o[:,0]*o[:,3]+o[:,1]*o[:,4];k=np.flatnonzero((f[:-1]<0)&(f[1:]>=0));k=np.where(abs(f[k])<f[k+1],k,k+1);tc,b,v=line(o[k],t[k])
    for _ in range(2):o=traj(p,tc,h);tc,b,v=line(o,tc)
    return tc,b,o[:,2]<0
NAMES='m1 m2 m3 P e i Om w T Po eo io Omo wo To R1'.split()
