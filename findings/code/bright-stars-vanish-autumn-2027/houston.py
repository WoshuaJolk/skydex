"""Odds along the path of the September 2027 event."""
import json, numpy as np, pandas as pd, geonamescache
from refine import cities; from scipy.stats import norm
e=[json.loads(l) for l in open('events.jsonl')]; e=[x for x in e if x['hip']==26311 and x['t']<2461700][0]
C=pd.DataFrame(geonamescache.GeonamesCache(min_city_population=500).get_cities().values())[['name','countrycode','latitude','longitude','population']]; T=cities(e,e['D'],C); s=e['sig']
near=lambda la,lo,r:C[np.hypot((C.latitude-la)*111.2,(C.longitude-lo)*111.2*np.cos(np.radians(la)))<r]
for name,la,lo in (('Houston',29.76,-95.37),('Las Vegas',36.17,-115.14),('Fresno',36.75,-119.77),('Havana',23.1,-82.36),('Austin',30.27,-97.74),('San Jose',37.34,-121.89)):
    q=cities(e,e['D'],near(la,lo,40)); a,b=q.off_km.min(),q.off_km.max(); print(f'{name:10s} within 40 km: {len(q)} places, {q["pop"].sum()/1e6:.1f} M people, {a:.0f} to {b:.0f} km from the line; chance the line crosses the area {norm.cdf(b/s)-norm.cdf(a/s):.2f};','best:',q.sort_values('odds').iloc[-1][['city','utc','off_km','odds']].tolist())
U=T[(T.cc=='US')&(T.odds>.25)]; print(U.sort_values('pop',ascending=False).head(14)[['city','pop','utc','off_km','odds','alt']].to_string(index=False)); print('people in towns with odds over 5%%: %.1f million; expected number in the shadow %.2f million'%(T[T.odds>.05]['pop'].sum()/1e6,(T.odds*T['pop']).sum()/1e6))
