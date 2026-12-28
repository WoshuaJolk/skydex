import ctypes,numpy as np,pandas as pd,os
H=os.path.dirname(os.path.abspath(__file__));L=ctypes.CDLL(H+'/libtri.so');dp=ctypes.POINTER(ctypes.c_double);pt=lambda a:a.ctypes.data_as(dp);cd=ctypes.c_double
L.traj.argtypes=[dp,cd,ctypes.c_int,dp,dp];L.flux.argtypes=[ctypes.c_int,dp,cd,cd,dp,cd,cd,cd,dp]
T0=2457936.875;B0=2457000-T0          # J2017.5; BTJD -> days from T0
def traj(p,t,h=.1):
    t=np.ascontiguousarray(t,float);p=np.ascontiguousarray(p,float);o=np.zeros((len(t),7));L.traj(pt(p),h,len(t),pt(t),pt(o));return o
def flux(o,R1,R2,l,l3=.013,u=(.55,.18)):
    l=np.ascontiguousarray(np.broadcast_to(l,(len(o),)),float).copy();f=np.zeros(len(o));L.flux(len(o),pt(o),R1,R2,pt(l),l3,*u,pt(f));return f
def conj(p,t,k=3,h=.1):
    """mid-eclipse next to the times t, sky distance there with sign (solar radii); the sign is that of the pass (above/below)"""
    t=np.array(t,float)
    for _ in range(k):
        o=traj(p,t,h);t=t-np.clip((o[:,0]*o[:,3]+o[:,1]*o[:,4])/(o[:,3]**2+o[:,4]**2),-3,3)
    o=traj(p,t,h);return t,(o[:,0]*o[:,4]-o[:,1]*o[:,3])/np.hypot(o[:,3],o[:,4])*215.032*np.where(o[:,2]<0,1,-1),o[:,2]<0
NAMES='m1 m2 m3 P e i Om w T Po eo io Omo wo To'.split()
g=pd.read_csv(H+'/nss_multiple_orbits.csv');s,a=g.iloc[0],g.iloc[1];m=pd.read_csv(H+'/nss_masses.csv')
MU=np.array([m.m1[1],m.m2[1],m.m2[0],a.period2,.1632,a.inclination2,a.pos_ascending_node2,291.8,a.t_periastron2,a.period,a.eccentricity,a.inclination,a.pos_ascending_node,a.arg_periastron,a.t_periastron])
SD=np.array([.051,.049,.060,.05,.0123,a.inclination2_error,a.pos_ascending_node2_error,5.8,1.6,1.,a.eccentricity_error,a.inclination_error,a.pos_ascending_node_error,a.arg_periastron_error,a.t_periastron_error])
def asn():
    d=pd.read_csv(H+'/asassn.csv');d['r']=d.mag-d.groupby(['camera','field','band']).mag.transform('median');d['t']=d.bjd-T0;d['yr']=2000+(d.bjd-2451544.5)/365.25;return d
