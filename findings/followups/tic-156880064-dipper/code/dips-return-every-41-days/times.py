"""Orbit by orbit: middle, length and depth of each dip; period; check with data from before 2018"""
import pandas as pd,numpy as np
from ctl import load,bls
z=pd.read_csv('ztf_dr24_photometry.csv');sc=dict(g=1.,r=.62,i=.42);z['g']=z.fading_mag/z['filter'].map(sc);y=z.groupby(z.mjd.round()).agg(t=('mjd','mean'),g=('g','median'),n=('g','size'));t,g=y.t.values,y.g.values
P=41.15;T0=60000+.32*P
n=np.round((t-T0)/P)
R=[]
for k in np.unique(n):
    a=n==k;x,v=t[a]-T0-k*P,g[a]
    if a.sum()<5:continue
    w=np.clip(v,0,None)*(v>.1);line='orbit %3d mid %.0f nights %2d (in window |x|<9: %d) max %.2f'%(k,T0+k*P,a.sum(),(abs(x)<9).sum(),v.max());
    if (v>.15).sum()>=3:line+=' faint from %+.0f to %+.0f, weighted middle %+.1f'%(x[v>.12].min(),x[v>.12].max(),(w*x).sum()/w.sum());R.append((k,(w*x).sum()/w.sum()))
    print(line)
R=np.array(R);c=np.polyfit(R[:,0],R[:,1],1);print('middles: slope %.3f d per orbit -> P %.3f, scatter %.1f d, n %d'%(c[0],P+c[0],np.std(R[:,1]-np.polyval(c,R[:,0])),len(R)))
for nm,k in(('to 2022',t<59945),('from 2023',t>59945),('from 2023, r only',None)):
    if k is None:q=z[(z['filter']=='r')&(z.mjd>59945)];a,b=q.mjd.values,q.g.values
    else:a,b=t[k],g[k]
    F=np.arange(1/120,1/10,1/2700/8);s=bls(a,b,F);rng=np.random.default_rng(0);F2=np.arange(1/43,1/39.5,2e-6);B=[]
    for _ in range(40):i=rng.integers(0,len(a),len(a));B.append(1/F2[bls(a[i],b[i],F2[::4]).argmax()*4])
    print(nm,'best P %.2f, bootstrap near it %.2f +- %.2f'%(1/F[s.argmax()],np.median(B),np.std(B)))
p1=pd.read_csv('panstarrs1_detections.csv');p1['m']=p1.mag-p1.groupby('filter').mag.transform(lambda v:v.quantile(.25));p=p1.groupby(p1.mjd.round()).agg(t=('mjd','mean'),m=('m','median')).reset_index(drop=True);gv=pd.read_csv('gaia_dr4_epoch_photometry.csv');gv['m']=-2.5*np.log10(gv.g_flux/gv.g_flux.median());q=gv.groupby(gv.mjd.round()).agg(t=('mjd','mean'),m=('m','median'))
f=p[p.m>.18];print('PS1 faint nights',f.round(2).values.tolist(),'normal',len(p)-len(f))
for PP in(41.0,41.1,41.15,41.2,41.3):print(PP,'phase (0 = middle) of PS1 faint nights',[round(((a-T0)/PP+.5)%1-.5,2) for a in f.t],'Gaia faint 2017',[round(((a-T0)/PP+.5)%1-.5,2) for a in q.t[q.m>.15]])
o=[]
for PP in np.arange(20,100,.01):
    ph=np.sort((f.t.values/PP)%1);gap=np.diff(np.r_[ph,ph[0]+1]).max();o.append((1-gap))
o=np.array(o);PPs=np.arange(20,100,.01);print('PS1 only: arc that holds all faint nights; at 41.0-41.3:',o[(PPs>41)&(PPs<41.3)].min().round(2),'share of periods with a smaller arc %.2f'%(o<o[(PPs>41)&(PPs<41.3)].min()).mean())
