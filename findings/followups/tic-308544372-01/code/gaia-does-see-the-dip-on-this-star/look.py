import pandas as pd,numpy as np
r=pd.read_csv('res.csv',dtype={'id':str});Km=lambda m,M,P:212.9*m/(M+m)**(2/3)*P**(-1/3)
r['err']=np.maximum(1.25*r.sd,r.rnd);r['Kstar']=Km(.08,r.M,r.P);r['K10']=Km(.1,r.M,r.P)
def ana(k,e,P,M):
    m=np.arange(0,.4005,.001);l=np.exp(-.5*((k-Km(m,M,P))/e)**2);c=np.cumsum(l)/l.sum();L=lambda x:np.exp(-.5*((k-x)/e)**2);return m[np.searchsorted(c,.95)]/.00095459,np.mean([L(Km(a,M,P)) for a in(.08,.09,.1,.11,.12)])/L(0)
a=[ana(*q) for q in zip(r.K,r.err,r.P,r.M)];r['lim95']=[round(x[0]) for x in a];r['ratio']=[round(x[1],3) for x in a];r['usable']=r.gain>100
pd.set_option('display.width',300);print(r.sort_values('ratio')[['name','mag','P','M','K','sd','rnd','err','Kstar','lim95','ratio','gam','S','gain','n','pat','blur','h0','s0','h1','s1']].round(2).to_string());r.to_csv('dres.csv',index=False)
u=r[r.usable];z=u.K/u.err;print(len(u),'usable; mean K/err %.2f rms %.2f'%(z.mean(),(z**2).mean()**.5))
