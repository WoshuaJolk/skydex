"""ZTF: mean dip, by colour and by year; errors from other phases"""
import pandas as pd
from dip import *
d=pd.read_csv('ztf.csv');d=d[d.catflags==0];d['t']=d.hjd-2457000;print(d.groupby(['filtercode','oid']).mag.agg(['size','median','std']));o=[]
for _,g in d.groupby('oid'):
    if len(g)<40:continue
    g=g.sort_values('t');m=g.mag.rolling(21,center=True,min_periods=6).median();o.append(pd.DataFrame(dict(t=g.t,r=10**(-.4*(g.mag-m))-1,b=g.filtercode)))
q=pd.concat(o).dropna()
q=pd.concat([g[abs(g.r)<5*1.48*np.median(abs(g.r))] for _,g in q.groupby('b')])
def dep(q,off):
    h=(((q.t-T0-off)/P+.5)%1-.5)*P*24;return -100*(q.r[abs(h)<.4].mean()-q.r[abs(h)>.7].mean()),(abs(h)<.4).sum()
q['y']=2014+(q.t+341.5)/365.25
for nm,k in [('all',q.y>0),('g',q.b=='zg'),('r',q.b=='zr'),('i',q.b=='zi'),('before mid 2020',q.y<2020.6),('Aug 2020-Jul 2021',(q.y>2020.6)&(q.y<2021.6)),('after',q.y>2021.6)]:
    x=q[k]
    if len(x)<30:continue
    v,n=dep(x,0);C=[dep(x,a)[0] for a in np.linspace(1,9.4,60)/24];print('%-18s %4d points, %3d in dips, depth %+.3f +- %.3f %%, scatter %.2f %%'%(nm,len(x),n,v,np.nanstd(C),100*x.r.std()))
