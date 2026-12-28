"""Harvard blue plates of NSV 30: is it seen, and how many comparison stars of the same brightness are seen on the same plate?"""
import pandas as pd,numpy as np,glob
c=pd.read_csv('cat2.csv');me=int(c.iloc[0].ref_number);RED=['am_red','rb','rl','rh?']
d=pd.read_csv('plates_raw.csv',low_memory=False);d['yr']=2000+(d.date_jd-2451545)/365.25;d['key']=d.series+d.plate_number.astype(str)+'_'+d.mosaic_number.astype(str)
s=d[d.magcal_magdep.notna()];print('seen by series',s.groupby('series').magcal_magdep.agg(['size','median']).round(2).T.to_string());N=s.magcal_magdep.median();print('normal %.2f'%N)
S={}
for f in glob.glob('dl/*.csv'):
    r=int(f[3:-4])
    if r==me:continue
    y=pd.read_csv(f,low_memory=False)
    if 'magcal_magdep' not in y:continue
    y=y[y.magcal_magdep.notna()];m=y.magcal_magdep.median()
    if len(y)<60:continue
    S[r]=(m,len(y),set(y.series+y.plate_number.astype(str)+'_'+y.mosaic_number.astype(str)))
use={r:v for r,v in S.items() if N-.35<v[0]<N+.5};print('comparison stars',len(S),'similar',len(use),sorted(round(v[0],2) for v in use.values()))
d['frac']=[np.mean([k in v[2] for v in use.values()]) for k in d.key];d=d[~d.series.isin(['rb','rl','ay_red'])]
d['seen']=d.magcal_magdep.notna();d['low']=~d.seen|(d.magcal_magdep>N+.9)
d[['date_jd','yr','series','plate_number','limiting_mag_local','magcal_magdep','magcal_local_rms','frac','seen','low']].round(3).to_csv('plates_used.csv',index=False)
for lim in(.5,.7,.9):q=d[d.frac>=lim];print('share >=',lim,'plates',len(q),'low',q.low.sum())
q=d[d.frac>=.5]
for a,b in((1888,1896),(1908,1918),(1952,1960),(1930,1938),(1974,1981),(1981,1990)):
    print(a,b,' '.join(f"{r.yr:.2f}{r.series}{'%.1f'%r.magcal_magdep if r.seen else 'X>%.1f'%r.limiting_mag_local}({r.frac:.1f})" for r in q[q.yr.between(a,b)].sort_values('yr').itertuples())[:2600])
