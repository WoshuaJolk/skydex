"""AN Cam: three bodies against TESS eclipse times, Gaia DR4 acceleration and jerk, and the change of the pair's own speed."""
import ctypes,numpy as np,os,sys,time,pandas as pd
H=os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(H+'/libtri.so'):os.system(f'cc -O3 -march=native -shared -fPIC {H}/orbit.c -o {H}/libtri.so -lm')
L=ctypes.CDLL(H+'/libtri.so');dp=ctypes.POINTER(ctypes.c_double);pt=lambda a:a.ctypes.data_as(dp);L.traj.argtypes=[dp,ctypes.c_double,ctypes.c_int,dp,dp]
T0=2458992.;D2=np.pi/180;yr=lambda t:2000+(t+T0-2451544.5)/365.25;AUD=1731.4568
M1,M2,IN,PLX=1.380,1.402,89.213,3.129
E=pd.read_csv(H+'/eclipse_times.csv');K0=E.iloc[:,0].values;TT=E.mid_btjd_tdb.values+2457000-T0;ST=np.hypot(E.error_min.values,.2);USE=E.used_in_fit.values==1
TG=np.linspace(2456863.9,2458868.5,41)-T0;UG=(TG+T0-2457936.875)/365.25   # Gaia DR4 window, epoch 2017.5
GA=np.array([-.01888710,-.60384869,-.09733014,-.17594532]);GE=np.array([.010,.010,.024,.021])   # acc N,E; jerk N,E, errors doubled
IMB=2443800.-T0   # about 1978.8, middle of the old velocities
def traj(p,t,h=.05):
    t=np.ascontiguousarray(t,float);p=np.ascontiguousarray(p,float);o=np.zeros((len(t),9));L.traj(pt(p),h,len(t),pt(t),pt(o));return o
def conj0(P,e,w):
    nu=(90-w)*D2;En=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2));return P/2/np.pi*(En-e*np.sin(En))
N='P c d tc m3 Po co do tco io Omo dOm'.split();SC=np.array([.002,.002,.004,.01,.05,200.,.05,.05,100.,5.,3.,5.])
def par(q):
    P,c,d,tc,m3,Po,co,do,tco,io,Omo,dO=q;e=np.hypot(c,d);w=np.degrees(np.arctan2(d,c));eo=np.hypot(co,do);wo=np.degrees(np.arctan2(do,co))
    return np.array([M1,M2,m3,P,e,IN,Omo-dO,w,tc-conj0(P,e,w),Po,eo,io,Omo,wo,tco-conj0(Po,eo,wo)])
def line(o,t):v=np.hypot(o[:,3],o[:,4]);return t-(o[:,0]*o[:,3]+o[:,1]*o[:,4])/v**2
def gaia(o):
    k=np.polyfit(UG,o[:,7:9]*PLX,3);return np.array([2*k[1,0],2*k[1,1],6*k[0,0],6*k[0,1]])
ALL=np.r_[TT,TG];G=slice(len(TT),len(TT)+len(TG))
def mod(q,h=.05):
    o=traj(par(q),ALL,h);return (line(o[:len(TT)],TT)-TT)*1440,gaia(o[G]),o
BADR=np.full(len(TT)+4+2,1e3)
def res(q,h=.05,wg=1.,cut=True,s=1.):
    e=np.hypot(q[1],q[2]);eo=np.hypot(q[6],q[7])
    if not .3<e<.6 or eo>.85 or not .02<q[4]<4 or not 1200<q[5]<40000 or q[5]*(1-eo)**1.5<350:return BADR
    r,g,_=mod(q,h);r=r/ST/s
    if cut:r=r*USE
    return np.r_[r,(g-GA)/GE*wg,(e-.4676)/.02*.0,0.]
