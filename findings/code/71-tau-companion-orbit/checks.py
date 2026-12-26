"""Two checks that need only the tables in this folder. Usage: python checks.py (numpy, a few seconds)
1. Do Gaia's errors for such bright stars make a false wobble? Scatter about a straight path plus parallax for 71 Tau and three equally bright Hyades stars, and the bend (acceleration) of the path.
2. The orbit of 1965 (SB9 no. 244: period 5200 days, swing 15.1 km/s, e 0.24) against the velocities measured since 2013."""
import csv,os,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; g=np.loadtxt(H+'gaia_positions.csv',delimiter=',',skiprows=1); S={'71 Tau':g}
for r in list(csv.reader(open(H+'control_positions.csv')))[1:]: S.setdefault(r[0],[]).append([float(x) for x in r[2:]])
def fit(D,y,e):   # weighted least squares with extra scatter j found by iteration
    j=1.
    for _ in range(80): s=np.hypot(e,j); A=D/s[:,None]; p,*_=np.linalg.lstsq(A,y/s,rcond=None); r=y-D@p; h=((r/s)**2).sum()/(len(y)-D.shape[1]); j=max(1e-3,j*h**.5)
    return p,np.sqrt(np.diag(np.linalg.inv(A.T@A))),j
print('Gaia paths, thousandths of an arcsecond')
for n,d in S.items():
    t,a,pf,y,e=np.array(d).T; e=np.maximum(e,.02); s,c=np.sin(np.radians(a)),np.cos(np.radians(a)); D=np.column_stack([s,c,pf,s*t,c*t]); _,_,j0=fit(D,y,e); p,q,j1=fit(np.column_stack([D,s*t*t/2,c*t*t/2]),y,e)
    print('  %-8s %2d visits: scatter about a straight path %.2f; bend east %+.2f +- %.2f, north %+.2f +- %.2f per year squared'%(n,len(t),j0,p[5],q[5],p[6],q[6]))
R=list(csv.reader(open(H+'velocities.csv')))[1:]; V=np.array([[float(x) for x in r[1:]] for r in R]); G=np.array([r[0].startswith('Gaia') for r in R])*1.; t,v=V[:,0],V[:,1]; s=np.hypot(V[:,2],np.where(G>0,1.28,.8))   # extra scatter 1.28 (Gaia) and 0.8 km/s (TRES)
def curve(P,e,T,w):
    M=(2*np.pi*(t-T)/P+np.pi)%(2*np.pi)-np.pi; E=M.copy()
    for _ in range(50): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(n+w)+e*np.cos(w)
def chi(y): A=np.vstack([np.c_[np.ones(len(t)),G]/s[:,None],[0,.25]]); b=np.r_[y/s,1.25]; p=np.linalg.lstsq(A,b,rcond=None)[0]; return ((b-A@p)[:-1]**2).sum()   # centre velocity free; Gaia zero point 5 +- 4 km/s
P,w=5200/365.25,np.radians(286); T0=2000+(2422211-2451545)/365.25; print('Velocities: chi2 for %d values'%len(t)); print('  1965 orbit as published %.0f; with its phase free %.0f; constant velocity %.0f'%(chi(v-15.1*curve(P,.24,T0,w)),min(chi(v-15.1*curve(P,.24,T0+x,w)) for x in np.linspace(0,P,300)),chi(v))); print('  orbit of this entry (period 16.75 years, swing 8.8 km/s) %.0f'%chi(v-8.8*curve(16.75,.6,2013.08,np.radians(307))))
