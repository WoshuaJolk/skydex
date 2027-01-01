"""Outburst rate with plate depth handled explicitly (see header of each step)."""
import pandas as pd,numpy as np,sys
from scipy.stats import chi2
from rate import S
# peak B (approximate, from the literature) ; events: number on >=2 nights, number on exactly 1 night
PK=dict(V616Mon=11.4,V404Cyg=12.6,V1033Sco=15.2,GUMus=13.7,V518Per=13.5,MMVel=13.9,KVUMa=13.0,J1727=14.2,J1820=12.0,QZVul=17.5,J0637=16.3)
EVT=dict(V616Mon=1,V404Cyg=1,V1033Sco=1,GUMus=1,V518Per=0,MMVel=1,KVUMa=1,J1727=0,J1820=2,QZVul=1,J0637=1)
SHIFT=float(sys.argv[1]) if len(sys.argv)>1 else 0.0       # our 50% limit minus DASCH's limit
rng=np.random.default_rng(5)
def eff(k,pk,rate=.02,nmin=1,margin=.3,sd=.5,dur=150,nmc=6000):
    e=pd.read_csv(f'tables/exps_{k}.csv'); e=e[(e.wcssource=='imwcs')]; L=np.fmax(e.limMagApass,e.limMagAtlas)
    m=np.isfinite(L)&(L>8); t=(pd.to_datetime(e.expdate[m],format='ISO8601',errors='coerce',utc=True)-pd.Timestamp('1890-01-01',tz='UTC')).dt.total_seconds().values/86400; l=L[m].values+SHIFT-margin
    o=np.argsort(t); t,l=t[o],l[o]; ok=np.isfinite(t); t,l=t[ok],l[ok]
    t0=rng.uniform(0,36525,nmc); p=rng.normal(pk,sd,nmc); hit=0
    a=np.searchsorted(t,t0); b=np.searchsorted(t,t0+dur)
    for i in range(nmc):
        s=slice(a[i],b[i]); g=l[s]>p[i]+rate*(t[s]-t0[i]); hit+=len(np.unique(np.floor(t[s][g]+.5)))>=nmin
    return 100*hit/nmc
def pois(n,T):
    lo=chi2.ppf(.025,2*n)/2 if n else 0; hi=chi2.ppf(.975,2*n+2)/2; return f'{n} in {T:.0f} yr = 1 per {T/n if n else np.inf:.0f} yr (95% {T/hi:.0f}-{T/lo if lo else np.inf:.0f})'
if __name__=='__main__':
    rows=[]
    for k in S:
        r=dict(key=k,peakB=PK[k],events=EVT[k])
        r['yr_1night']=eff(k,PK[k]); r['yr_2nights']=eff(k,PK[k],nmin=2); r['yr_faint']=eff(k,PK[k]+.5); r['yr_bright']=eff(k,PK[k]-.5); r['yr_fast']=eff(k,PK[k],rate=.04,dur=75); r['yr_slow']=eff(k,PK[k],rate=.01,dur=250)
        rows.append(r)
    d=pd.DataFrame(rows); d.to_csv('tables/rate_exposure.csv',index=False,float_format='%.2f'); print(d.round(1).to_string(index=False))
    print('QZ Vul if its outbursts peak at B=16.5:',round(eff('QZVul',16.5),1),'yr, 2 nights',round(eff('QZVul',16.5,nmin=2),1))
    nine=~d.key.isin(['QZVul','J0637']); multi=d.events.copy(); multi[d.key.isin(['MMVel','KVUMa'])]=0   # one-night events in the finding
    for nm,mask in (('nine systems',nine),('eleven systems',nine|True),('QZ Vul + J0637 only',~nine)):
        for c in ('yr_1night','yr_faint','yr_bright','yr_fast','yr_slow'): print(nm,c,pois(int(d.events[mask].sum()),d[c][mask].sum()))
        print(nm,'2 nights',pois(int(multi[mask].sum()),d.yr_2nights[mask].sum()))
