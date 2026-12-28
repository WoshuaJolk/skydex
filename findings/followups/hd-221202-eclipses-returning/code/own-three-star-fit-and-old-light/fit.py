"""Model and residuals of my own three-body fit of HD 221202: 84 eclipse times and 20 depths of the entry."""
import sys,time;from tri import *;import pandas as pd;from scipy.optimize import least_squares
E=pd.read_csv(H+'/eclipse_times.csv');K0=E.iloc[:,0].values;TT=E.mid_btjd_tdb.values+B0;ST=np.hypot(E.error_min.values,.2)
D=pd.read_csv(H+'/tess_depths.csv');YD=D.year.values;SEC=D.tess_sector.values;IT=[np.flatnonzero(E.tess_sector.values==s) for s in SEC]
def conj0(P,e,w,k):   # time from periastron to conjunction; k=0 star 2 in front
    nu=(90-w if k==0 else 270-w)*D2;En=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2));return P/2/np.pi*(En-e*np.sin(En))
N='m1 m2 m3 P c d tc i Po co do tco io Om R1 k share J swing'.split()
def par(q):
    m1,m2,m3,P,c,d,tc,i,Po,co,do,tco,io,Om=q[:14];e=np.hypot(c,d);w=np.degrees(np.arctan2(d,c));eo=np.hypot(co,do);wo=np.degrees(np.arctan2(do,co))
    return np.array([m1,m2,m3,P,e,i,0,w,tc-conj0(P,e,w,0),Po,eo,io,Om,wo,tco-conj0(Po,eo,wo,0)])
#              m1   m2  m3  P       c   d   tc  i   Po   co  do  tco io  Om  R1  k   share J   swing
X0=np.array([.85,.47,.35,5.6503,.001,.0,0.,88.7,67.4,.0,.0,0.,88.4,2.7,.80,.57,.20,.15,0.]);SC=np.array([.08,.05,.05,.001,.002,.02,.01,.5,.2,.1,.1,3,.5,.5,.04,.05,.03,.05,.3])
def depth(b,v,R1,k,share,J,f0):   # share of all light lost
    o=np.zeros((len(b),7));o[:,0]=b/RS;o[:,2]=np.where(f0,-1,1);l=J*k*k;return share*(1-flux(o,R1,R1*k,l,0.,(.40,.20)))
def full(q,t=TT,h=.05):return line(traj(par(q),t,h),t)
SW=None
def res(q,h=.05,sw=False):
    p=par(q)
    if min(q[:3])<.03 or p[4]>.5 or p[10]>.7 or not .3<q[14]<2 or not .1<q[15]<1.2:return np.full(84+20+7,1e3)
    tc,b,v=full(q,TT,h);r=(tc-TT)*1440
    if sw:r=r+q[18]*SW
    dd=depth(b,v,q[14],q[15],q[16],q[17],K0==0)*100;x=[];
    for j,s in enumerate(IT):
        for k,col,er in((0,'main_depth_percent',.05),(1,'second_depth_percent',.03)):
            m=s[K0[s]==k];x.append(((dd[m].mean() if len(m) else np.nan)-D[col].values[j])/er)
    return np.r_[r/ST,np.nan_to_num(np.array(x)),(q[0]-.85)/.08,(q[1]-.47)/.06,(q[14]-.80)/.05,(q[16]-.20)/.04,(q[2]-.35)/.3,q[18]/3,0]
