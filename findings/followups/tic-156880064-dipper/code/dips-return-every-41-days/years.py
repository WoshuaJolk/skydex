"""Light inside and outside the predicted dips, year by year; colour; orbit; dates; random test with 360 draws"""
import pandas as pd,numpy as np,json
from multiprocessing import Pool
from astropy.time import Time
from ctl import bls,Fq
sc=dict(g=1.,r=.62,i=.42);z=pd.read_csv('ztf_dr24_photometry.csv');z['g']=z.fading_mag/z['filter'].map(sc);y=z.groupby(z.mjd.round()).agg(t=('mjd','mean'),g=('g','median'));t,g=y.t.values,y.g.values
R=[(2,-.8),(3,-1.5),(4,-3.1),(5,-3.),(6,-2.3),(11,3.6),(12,.3),(13,-.8),(14,3.8),(15,1.1),(20,-1.2),(21,-.2),(22,0.),(23,-2.)]   # middles from times.py
k,v=np.array(R).T;C,cov=np.polyfit(k,v,1,cov=True);P=41.15+C[0];T0=60000+.32*41.15+C[1];print('middle of dip = MJD %.1f + %.2f (+- %.2f) x N'%(T0,P,cov[0,0]**.5));ph=lambda t:((t-T0)/P+.5)%1-.5
F=Fq[::4]
def sh(seed):
    q=np.random.default_rng(seed);yr=((t-58119)/365.25).astype(int);G=g.copy()
    for a in np.unique(yr):i=np.where(yr==a)[0];G[i]=np.roll(g[i],q.integers(len(i)))
    return bls(t,G,F).max()
if __name__=='__main__':
    x=ph(t)*P
    for a in range(2018,2026):
        s=abs(t-(58119+365.25*(a-2018)+182))<183;i,o=s&(abs(x)<6),s&(abs(x)>13);print(a,'inside +-6 d: nights %d mean g fade %.3f, over 0.1: %d | outside 13 d: nights %d mean %.3f, over 0.1: %d'%(i.sum(),g[i].mean(),(g[i]>.1).sum(),o.sum(),g[o].mean(),(g[o]>.1).sum()))
    for nm,c in(('2018-2022',t<59945),('2023-2025',t>59945)):i=c&(abs(x)<6);o=c&(abs(x)>13);e=np.hypot(g[i].std()/i.sum()**.5,g[o].std()/o.sum()**.5);print(nm,'inside minus outside %.3f +- %.3f; over 0.1: %d of %d in, %d of %d out'%(g[i].mean()-g[o].mean(),e,(g[i]>.1).sum(),i.sum(),(g[o]>.1).sum(),o.sum()))
    c=t>59945;print('2023+ mean fade by days from middle',[(a,round(g[c&(x>=a)&(x<a+3)].mean(),2)) for a in range(-21,21,3)])
    for a in(2023,2024,2025):
        s=abs(t-(58119+365.25*(a-2018)+182))<183;b=bls(t[s],g[s],Fq);print(a,'alone: best period %.1f'%(1/Fq[b.argmax()]))
    with Pool(6) as p:h=p.map(sh,range(360))
    print('random test: star %.2f, 360 draws: median %.2f highest %.2f'%(bls(t,g,F).max(),np.median(h),max(h)))
    N={f:z[z['filter']==f].groupby(z.mjd.round()).fading_mag.median() for f in'gr'};j=pd.DataFrame(N).dropna();j=j[j.r>.1];a,b,q=(j.r**2).sum(),(j.r*j.g).sum(),(j.g**2).sum();print('g/r of the fade %.2f, n %d'%((q-a+np.hypot(q-a,2*b))/2/b,len(j)))
    gv=pd.read_csv('gaia_dr4_epoch_photometry.csv');gv['m']=-2.5*np.log10(gv.g_flux/gv.g_flux.median());q=gv.groupby(gv.mjd.round()).agg(t=('mjd','mean'),m=('m','median'));print('Gaia inside +-6 d:',[(Time(a,format='mjd').iso[:7],round(ph(a)*P,1),round(m,2)) for a,m in zip(q.t,q.m) if abs(ph(a)*P)<8.5])
    M=.6;ax=(M*(P/365.25)**2)**(1/3);print('orbit %.3f AU for 0.6 Suns; temperature for a 3900 K, 0.58 Rsun star %.0f K; 16-20 d = %.0f-%.0f%% of the orbit = %.2f-%.2f AU'%(ax,3900*(.58*.00465/2/ax)**.5,1600/P,2000/P,16/P*2*np.pi*ax,20/P*2*np.pi*ax))
    n=np.arange(23,38);print('dates',[(int(i),Time(T0+i*P,format='mjd').iso[:10]) for i in n])
    json.dump(dict(A=[[round(a,1),round(b,3)] for a,b in zip(x[c],g[c])],B=[[round(a,1),round(b,3)] for a,b in zip(x[~c],g[~c])]),open('plot.json','w'))
