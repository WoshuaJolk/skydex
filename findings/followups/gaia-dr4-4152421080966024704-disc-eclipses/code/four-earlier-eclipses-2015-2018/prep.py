"""ASAS-SN flux relative to normal, per image; night means. Normal = median of the same camera within 60 days, outside the eclipses."""
import pandas as pd,numpy as np
P,T0=385.56,58702.2
def dt(t):return (t-T0+P/2)%P-P/2
d=pd.read_csv('asassn_all.csv',comment='#');d['mjd']=d.bjd-2400000.5;print('flux missing',(d.flux.isna()|(d.flux_err>50)).sum(),'of',len(d));d=d[(d.flux_err>0)&(d.flux_err<50)&(d.quality<4096)].copy()
o=[]
for c,x in d.groupby('camera'):
    x=x.sort_values('mjd');t,f,q=x.mjd.values,x.flux.values,x.quality.values;quiet=(abs(dt(t))>18)&(q==0);b=np.full(len(x),np.nan);s=b.copy()
    for i in range(len(x)):
        for W in(60,120,250):
            j=quiet&(abs(t-t[i])<W)
            if j.sum()>=15:b[i]=np.median(f[j]);s[i]=1.4826*np.median(abs(f[j]-b[i]))/b[i];break
    x=x.assign(rel=f/b,sys=s);o.append(x)
d=pd.concat(o).dropna(subset=['rel']);d['e']=np.hypot(d.flux_err/d.flux*d.rel,.03);d['dt']=dt(d.mjd)
q=d[abs(d.dt)>18];q=q.assign(cls=np.where(q.quality==0,'0',np.where(q.quality<8,'1-7',np.where(q.quality<2048,'8-2047','2048+'))));q['pull']=(q.rel-1)/q.e
print(q.groupby('cls').agg(n=('rel','size'),med=('rel','median'),sd=('rel',lambda v:1.4826*np.median(abs(v-v.median()))),pull=('pull',lambda v:1.4826*np.median(abs(v-v.median()))),lo=('rel',lambda v:(v<.7).mean())).round(3))
d['k']=np.floor(d.mjd);ok=d[(d.quality<8)|((d.quality>=2048)&(d.quality<2056))|(d.quality.between(256,519))]
n=ok.groupby(['k','camera','band']).agg(mjd=('mjd','mean'),rel=('rel','median'),n=('rel','size'),e=('e',lambda v:v.median()/np.sqrt(len(v))),q=('quality','min')).reset_index();n['e']=np.hypot(n.e,.02);n['dt']=dt(n.mjd);n['cyc']=((n.mjd-T0)/P).round().astype(int);n.round(4).to_csv('nights.csv',index=False)
out=n[abs(n.dt)>18];print('nights',len(n),'quiet',len(out),'pull rms',np.sqrt(np.mean(np.clip((out.rel-1)/out.e,-4,4)**2)))
for c in range(-5,6):
    x=n[(n.cyc==c)&(abs(n.dt)<13)];print('== cycle',c,round(T0+c*P,1));print('  '.join('%+.1f%s:%.2f(%.2f)'%(a,b,r,e) for a,b,r,e in zip(x.dt,x.band,x.rel,x.e)))
