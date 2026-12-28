"""ASAS-SN: eclipses on the same clock since 2014, and none at the 35-day dates"""
import pandas as pd,numpy as np
P,T0=139.93723,1341.10318
d=pd.read_csv('as.csv',comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].dropna(subset=['flux']);d['t']=d.bjd-2457000;o=[]
for _,g in d.groupby(['camera','band']):
    g=g.sort_values('t');m=g.flux.rolling(41,center=True,min_periods=8).median();o.append(pd.DataFrame(dict(t=g.t,r=g.flux/m)))
q=pd.concat(o).dropna().sort_values('t');n=np.round((q.t-T0)/P);q['h']=(q.t-T0-n*P)*24;q['n']=n;print(len(q),'scatter %.4f'%(1.48*np.median(abs(q.r-1))),q.t.min(),q.t.max())
for k,g in q[abs(q.h)<3.3].groupby('n'):print('%d year %.2f'%(k,2014+(T0+k*P+341.5)/365.25),' '.join('%+.1fh:%.3f'%(a,b) for a,b in zip(g.h,g.r)))
for j in(1,2,3):
    h=((q.t-T0-j*P/4+P/2)%P-P/2)*24;x=q.r[abs(h)<2];print('quarter',j,'points',len(x),'mean light %.4f +- %.4f'%(x.mean(),x.std()/max(1,len(x))**.5),'nights',x.index.size and len(set(np.round((q.t[x.index]-T0)/P))))
