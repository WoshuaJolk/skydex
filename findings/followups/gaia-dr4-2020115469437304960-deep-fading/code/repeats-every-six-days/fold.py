"""Folded light of the three data sets on one clock, long-term level, distance and place in the cluster"""
import pandas as pd,numpy as np,json
n=pd.read_csv('quiet_nights.csv');e=pd.read_csv('gaia_visits.csv');e=e[(e.g_flux_error/e.g_flux<.012)];m=-2.5*np.log10(e.g_flux);e['m']=m-m.median();e=e[abs(e.m)<.15]
from scipy.optimize import least_squares
D={'g':(n.t[n.b=='g'].values,n.v[n.b=='g'].values),'r':(n.t[n.b=='r'].values,n.v[n.b=='r'].values),'Gaia':(e.mjd.values,e.m.values)};T0=58900.
def fit(P,t,v):
    A=np.c_[np.cos(2*np.pi*(t-T0)/P),np.sin(2*np.pi*(t-T0)/P),np.ones(len(t))];c=np.linalg.lstsq(A,v,rcond=None)[0];return c,v-A@c
def bestP(D):
    Ps=np.arange(6.34,6.392,.0001);s=[sum((fit(P,t,v)[1]**2).sum()/np.var(v) for t,v in D.values()) for P in Ps];return Ps[np.argmin(s)]
P=bestP(D);rng=np.random.default_rng(3);B=[]
for _ in range(40):
    X={}
    for k,(t,v) in D.items():i=rng.integers(0,len(t),len(t));X[k]=(t[i],v[i])
    B.append(bestP(X))
print('joint period %.4f +- %.4f d'%(P,np.std(B)));out={}
for k,(t,v) in D.items():
    c,_=fit(P,t,v);h=[]
    for _ in range(400):i=rng.integers(0,len(t),len(t));d,_=fit(P,t[i],v[i]);h.append((np.hypot(*d[:2]),np.angle(np.exp(1j*(np.arctan2(d[1],d[0])-np.arctan2(c[1],c[0]))))/2/np.pi))
    h=np.array(h);print(k,'n',len(t),'half range %.4f +- %.4f; faintest at phase %.3f +- %.3f'%(np.hypot(*c[:2]),h[:,0].std(),np.arctan2(c[1],c[0])/2/np.pi%1,h[:,1].std()))
    f=((t-T0)/P)%1;out[k]=[[round((i+.5)/10+a,2),round(float(np.mean(v[(f*10).astype(int)==i]))*1000,1)] for a in(0,1) for i in range(10)];print('   folded, mmag',[y for _,y in out[k][:10]],'error ~%.1f'%(1000*v.std()/(len(v)/10)**.5))
json.dump(out,open('plot.json','w'))
c=pd.read_csv('clu.csv');c=c[(c.ruwe<1.3)&(c.parallax_error<.05)&(abs(c.parallax-.445)<.06)];k=np.hypot(c.pmra+1.685,c.pmdec+5.353)<.6;d=np.hypot(c.pmra+1.685,c.pmdec+5.353)[k];print('cluster stars',k.sum(),'median distance in motion %.2f, share beyond 0.31: %.2f'%(d.median(),(d>.31).mean()),'expected field stars in the 0.6 circle from the ring 1.2-2.4:',round(((np.hypot(c.pmra+1.685,c.pmdec+5.353).between(1.2,2.4)).sum())*.36/(5.76-1.44),1))
sep=np.hypot((295.8931-295.7934)*np.cos(np.radians(23.4)),23.447-23.3135)*60;print('separation %.1f arcmin = %.1f pc at 2.1 kpc; speed %.1f km/s'%(sep,sep/3438*2100,.31*4.74*2.1))
b=c[k&(c.phot_g_mean_mag<12.5)];print('bright cluster stars BP-RP',b.bp_rp.min(),b.bp_rp.median())
