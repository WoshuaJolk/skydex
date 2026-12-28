"""ASAS-SN: mean dip by season, and a wave at the dip period; errors from other phases"""
import pandas as pd
from dip import *
d=pd.read_csv('as.csv',comment='#');print(list(d.columns)[:14]);d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].dropna(subset=['flux']);d['t']=d.bjd-2457000
o=[]
for (c,b),g in d.groupby(['camera','band']):
    g=g.sort_values('t');m=g.flux.rolling(41,center=True,min_periods=8).median();r=g.flux/m-1;o.append(pd.DataFrame(dict(t=g.t,r=r,b=b)))
q=pd.concat(o).dropna();s=1.48*np.median(abs(q.r));q=q[abs(q.r)<4*s];print(len(q),'scatter %.4f'%s)
def dep(q,off):
    h=(((q.t-T0-off)/P+.5)%1-.5)*P*24;return -100*(q.r[abs(h)<.4].mean()-q.r[(abs(h)>.7)].mean()),(abs(h)<.4).sum()
q['y']=2014+(q.t+341.5)/365.25
for nm,k in [('all',q.y>0),('2012-2018',q.y<2018.6),('2018-2020',(q.y>2018.6)&(q.y<2020.6)),('2020-21',(q.y>2020.6)&(q.y<2021.6)),('2021-2023',(q.y>2021.6)&(q.y<2023.6)),('2023-2026',q.y>2023.6)]:
    x=q[k];v,n=dep(x,0);C=[dep(x,a)[0] for a in np.linspace(1,9.4,60)/24];print(nm,'%d points in dips, depth %+.3f +- %.3f %%'%(n,v,np.std(C)))
z=2*np.exp(-2j*np.pi*q.t/P)@q.r/len(q);print('wave at dip period %.3f%% (noise %.3f%%)'%(100*abs(z),100*q.r.std()*np.sqrt(np.pi/len(q))))
