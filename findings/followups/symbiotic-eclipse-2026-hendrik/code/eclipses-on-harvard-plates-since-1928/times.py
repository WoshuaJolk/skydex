"""Start and end times of the eclipses from ASAS-SN (+ entry's ZTF): same smooth step, share of the blue light left; period and forecast"""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
from astropy.time import Time
from asn import nights
iso=lambda t:Time(t,format='mjd').iso[:10];n=nights('v3.csv');e=pd.read_csv('e_ztf_g.csv');F=lambda m:10**(-.4*(np.asarray(m)-15))
off=.12  # ZTF g is brighter than ASAS-SN g by about this; it is fitted below
def step(t,t0,w):return 1/(1+np.exp((t-t0)/w))
def ing(a,b,z=True):
    k=n[(n.b=='g')&n.t.between(a,b)];t,m=k.t.values,k.m.values;q=e[e.mjd.between(a,b)] if z else e[:0];T=np.r_[t,q.mjd];M=np.r_[m,q.g];S=np.r_[np.zeros(len(t)),np.ones(len(q))]
    f=lambda v:(-2.5*np.log10(F(v[2])*step(T,v[0],v[1])+F(v[3]))+15+v[4]*S-M)/.08
    s=least_squares(f,[(a+b)/2,3,14.6,16.9,0],loss='soft_l1');B=[]
    rng=np.random.default_rng(0);r=f(s.x)*.08
    for _ in range(200):
        i=rng.integers(0,len(T),len(T));g=lambda v:((-2.5*np.log10(F(v[2])*step(T,v[0],v[1])+F(v[3]))+15+v[4]*S-M)/.08)[i];B.append(least_squares(g,s.x,loss='soft_l1').x[0])
    return s.x,np.std(B),len(T)
a,ea,na=ing(59235,59312);b,eb,nb=ing(61140,61200)
print('start 2021: half gone MJD %.1f +- %.1f (%s), step width %.1f d, n %d'%(a[0],ea,iso(a[0]),a[1],na));print('start 2026: MJD %.1f +- %.1f (%s), step width %.1f d, n %d'%(b[0],eb,iso(b[0]),b[1],nb))
k=n[(n.b=='V')&n.t.between(57440,57690)];T,M=k.t.values,k.m.values;q=pd.read_csv('v3.csv',comment='#')
f=lambda v:(-2.5*np.log10(F(v[2])*step(-T,-v[0],v[1])+F(v[3]))+15-M)/.1;BO=([57606,.5,14,15.5],[57643,9,15.5,18]);s=least_squares(f,[57628,3,14.9,16.4],loss='soft_l1',bounds=BO);rng=np.random.default_rng(1);B=[]
for _ in range(200):i=rng.integers(0,len(T),len(T));B.append(least_squares(lambda v:f(v)[i],[57628,3,14.9,16.4],loss='soft_l1',bounds=BO).x[0])
c,ec=s.x,np.std(B);print('end 2016: MJD %.1f +- %.1f (%s), step width %.1f d, n %d'%(c[0],ec,iso(c[0]),c[1],len(T)))
P=b[0]-a[0];eP=np.hypot(ea,eb);print('period %.1f +- %.1f d = %.3f yr'%(P,eP,P/365.25));D=c[0]+P-a[0];eD=np.sqrt(ec**2+eP**2+ea**2);print('length %.0f +- %.0f d'%(D,eD))
E=c[0]+2*P;eE=np.hypot(ec,2*eP);print('END OF THIS ECLIPSE: MJD %.1f +- %.1f = %s; 10%% back %s, 90%% back %s'%(E,eE,iso(E),iso(E-2.2*c[1]),iso(E+2.2*c[1])))
for x in range(-2,3):print('  eclipse',x,iso(a[0]+x*P),'to',iso(a[0]+x*P+D),'middle MJD %.0f'%(a[0]+x*P+D/2))
p=pd.read_csv('p/symbiotic-eclipse-2026-hendrik.csv');print('PS1 faint 2011 at MJD 55705.4 (r), 55711.4 (g): day %.0f and %.0f before the end'%(a[0]-2*P+D-55705.4,a[0]-2*P+D-55711.4))
l=pd.read_csv('v3.csv',comment='#');l['mjd']=l.bjd-2400000.5;l=l[(l.aperture==1)&(l.mjd>61262)];l['lim']=np.where(l.detected==1,l.mag,l.limit);u=l.groupby(['camera',l.mjd.round()]).agg(t=('mjd','mean'),lim=('limit','median'),d=('detected','mean')).reset_index(drop=True);u=u[u.lim>16.2].sort_values('t');print('latest ASAS-SN nights with limit fainter than 16.2:',[(iso(x),round(y,1),round(z,1)) for x,y,z in u.values[-6:]])
json.dump(dict(a=a[0],b=b[0],c=c[0],P=P,eP=eP,D=D,eD=eD,E=E,eE=eE),open('times.json','w'))
