"""Period search in the ZTF alerts of the Ophiuchus star: slow changes removed, r and g together; shuffled nights as control"""
import numpy as np,pandas as pd
from astropy.timeseries import LombScargle as LS
from astropy.time import Time
from astropy.coordinates import SkyCoord,EarthLocation
import astropy.units as u
q=pd.read_csv('alerts.csv').sort_values('mjd').drop_duplicates(['mjd','b']).reset_index(drop=True)
c=SkyCoord(263.00261,-9.66288,unit='deg');T=Time(q.mjd.values,format='mjd',scale='utc',location=EarthLocation.of_site('Palomar') if 0 else EarthLocation.from_geodetic(-116.863,33.356,1700));q['t']=(T.tdb+T.light_travel_time(c)).mjd+15/86400
def flat(q,w=25):
    o=np.full(len(q),np.nan)
    for b in(1,2):
        k=np.where(q.b==b)[0];t,m,e=q.t.values[k],q.m.values[k],q.e.values[k]
        for i,j in enumerate(k):
            s=(abs(t-t[i])<w)&(np.arange(len(t))!=i)
            if s.sum()>4:o[j]=m[i]-np.median(m[s])
    return o
q['d']=flat(q);q=q.dropna(subset=['d']);q=q[abs(q.d)<.6];e=np.hypot(q.e,.03);rng=np.random.default_rng(1)
print(len(q),'points; scatter r %.3f (error %.3f), g %.3f (error %.3f)'%(q.d[q.b==2].std(),q.e[q.b==2].median(),q.d[q.b==1].std(),q.e[q.b==1].median()))
for nm,k,hi in(('r+g',q.b>0,30),('r',q.b==2,30),('g',q.b==1,30)):
    t,d,er=q.t[k].values,q.d[k].values,e[k].values;f=np.arange(.02,hi,1/(t.max()-t.min())/5);p=LS(t,d,er).power(f);i=np.argsort(p)[::-1];pk=[]
    for j in i:
        if all(abs(f[j]-x)>.003 for x,_ in pk):pk.append((f[j],p[j]))
        if len(pk)>7:break
    sh=[]
    if nm=='r+g':
        for _ in range(12):
            s=rng.permutation(len(d));sh.append(LS(t,d[s],er[s]).power(f).max())
    print(nm,len(t),[(round(24/x,4),round(x,4),round(v,4)) for x,v in pk],'shuffled max',np.round(sorted(sh),4)[-3:],'fap %.1e'%LS(t,d,er).false_alarm_probability(p.max(),maximum_frequency=hi))
