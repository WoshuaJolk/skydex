"""TESS sector 56, first day: is the main eclipse there? And its shape in ASAS-SN"""
import numpy as np
from scipy.optimize import least_squares
from ecl import asn
P=725.4974/20;T=2850.5608
z=np.load('t4/56.npz');t=z['t']-56999.5;x=z['x'].astype(float);med=np.median(x,0);b=med<np.percentile(med,40);j,i=int(round(float(z['py']))),int(round(float(z['px'])));y=x[:,j-1:j+2,i-1:i+2].sum((1,2))-9*np.median(x[:,b],1);y/=np.median(y);bg=np.median(x[:,b],1)
k=t<2827.2;print('TESS',[(round(a,3),round(v,4),round(c,1)) for a,v,c in zip(t[k][::2],y[k][::2],bg[k][::2])])
d=asn('as4.csv');ph=((d.t-T)/P+.5)%1-.5;h=(ph-.312)*P*24;d['h']=h
for lo in np.arange(-10,10,1.):
    v=d.r[(h>=lo)&(h<lo+1)];print('%5.1f h  %.4f +- %.4f (%d)'%(lo+.5,v.median(),.0244/np.sqrt(max(len(v),1))*1.25,len(v)),end=' | ')
q=d[abs(h)<14]
def tr(p,h):return -p[1]*np.clip((p[2]-abs(h-p[0]))/max(p[2]-p[3],.05),0,1)
r=min((least_squares(lambda p:(tr(p,q.h)+p[4]-q.r)/.0244,[c,.1,3,1,0],loss='soft_l1',bounds=([-6,0,.5,0,-.02],[6,.5,7,3,.02])) for c in(-2,0,1,2)),key=lambda r:r.cost);print('\nmiddle %.2f h, depth %.3f, half length %.2f h, flat half %.2f'%tuple(r.x[:4]),'phase %.5f'%(.312+r.x[0]/24/P),'last TESS-sector-56 date',T-P*(1-.312)+r.x[0]/24)
s=d[abs(h)<1.5];print('separate eclipses seen (cycle: middle change, points):',[(int(n),round(g.r.median(),3),len(g)) for n,g in s.groupby(np.floor((s.t-T)/P))])
r=np.random.default_rng(1);B=[]
for _ in range(20000):
    c=r.uniform(.35,.95);u=d.r[abs(((d.t-T)/P-c+.5)%1-.5)<1.5/24/P]
    if len(u)>8:B.append(np.median(u))
print('random phases: lowest median of 20000: %.4f; eclipse median %.4f'%(min(B),s.r.median()))
