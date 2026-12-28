"""Which star is it, test of the timing method, forecast"""
import numpy as np,pandas as pd,json,os
from clock import *
for nm,i in(('pair','2105626305482465280'),('neighbour 3.1 arcsec','2105626309783226880'),('red giant 4 arcsec','2105626305485622784')):
    d=pd.read_csv(f'ep/{i}.csv');f=d.g_flux.dropna().values;f=f/np.median(f);print('%-22s Gaia flux range (5-95%%) %.3f - %.3f, scatter %.4f, n %d'%(nm,*np.quantile(f,[.05,.95]),1.4826*np.median(abs(f-1)),len(f)))
L=pd.read_csv('lead.csv');c=shape(54,float(L.mid[L.sector==54].iloc[0]));d,tg=gaia('2105626305482465280');fl=d.g_flux.values.astype(float);fl/=np.nanmedian(fl);y=2000+(tg+5455)/365.25;R=np.random.default_rng(3);o=[]
for a in np.arange(2014.5,2020.1,1):
    m=np.isfinite(fl)&(y>=a)&(y<a+1)
    if m.sum()<8:continue
    z=fit(tg[m],fl[m],np.full(m.sum(),.01),c);M=H((tg[m]-z[0]/1440-T0)/P)@c;q=np.linalg.lstsq(np.c_[M**0,M],fl[m],rcond=None)[0];r=fl[m]-q[0]-q[1]*M;e=[]
    for _ in range(25):
        s=R.uniform(0,35);f=q[0]+q[1]*(H((tg[m]-s/1440-T0)/P)@c)+R.permutation(r);e.append(fit(tg[m],f,np.full(m.sum(),.01),c)[0]-s)
    o.append((y[m].mean(),z[0],z[1],np.std(e),np.mean(e)));print('Gaia %.1f: measured %.1f +- %.1f; 25 fake delays of 0-35 min come back with error %.1f (mean %.1f)'%o[-1])
import third as Z
b=[]
C=np.load('best.npy');F=np.arange(2025,2036.)-2017.5
def curve(f,t):   # f(t) model -> clock on the entry's line, solved for zero and period
    A=np.c_[np.ones(len(Z.tT)),Z.tT]/Z.eT[:,None];q=np.linalg.lstsq(A,(Z.oT-f(Z.tT))/Z.eT,rcond=None)[0];return q[0]+q[1]*t+f(t)
def ltt(q):
    P_=np.exp(q[0]);m3=np.exp(q[4]);a=(q[7]+m3)**(1/3)*P_**(2/3)*m3/(q[7]+m3)*np.sqrt(1-q[5]**2)*Z.AU
    def f(t):X,Y=Z.XY(t,P_,q[1],q[2]*P_);return a*(X*np.sin(q[3])+Y*np.cos(q[3]))
    return f
S=np.array([curve(ltt(q),F) for q in C[::max(1,len(C)//300)]]);q2=np.polyfit(Z.tT,Z.oT,2,w=1/Z.eT);kk=np.c_[Z.tT**0,Z.tT,np.clip(Z.tT+2,0,None),np.clip(Z.tT-4.9,0,None)];q3=orbit_=np.linalg.lstsq(kk/Z.eT[:,None],Z.oT/Z.eT,rcond=None)[0]
for k,t in enumerate(F):print('%d third star %.0f [%.0f, %.0f] | steadily changing period %.0f | sudden changes %.0f'%(t+2017.5,*np.quantile(S[:,k],[.5,.16,.84]),np.polyval(q2,t),q3@[1,t,max(0,t+2),max(0,t-4.9)]))
G=np.linspace(-8.1,14,45);json.dump(dict(t=(G+2017.5).round(2).tolist(),ltt=np.median([curve(ltt(q),G) for q in C[::max(1,len(C)//300)]],0).round(1).tolist(),two=(np.c_[G**0,G,np.clip(G+2,0,None),np.clip(G-4.9,0,None)]@q3).round(1).tolist()),open('curves.json','w'))
