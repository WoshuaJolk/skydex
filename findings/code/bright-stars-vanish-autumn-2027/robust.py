"""Where the two 2027 paths cross, and how far each moves if the star's older Hipparcos-2 position is used instead."""
import json, numpy as np, pandas as pd, geonamescache, stars, ground
from refine import refine
E={x['hip']:x for x in map(json.loads,open('events.jsonl')) if x['t']<2461700}
def line(e): jd,la,lo,al,sa=ground.path(e['t'],e['w'],e['vw'],np.array(e['s']),np.array(e['u']),n=20000); g=(al>5)&(sa<-6); return la[g],lo[g],jd[g]
a,b=line(E[26311]),line(E[36188]); x=np.linspace(-115,-85,30001); ya=np.interp(x,a[1],a[0]); yb=np.interp(x,b[1],b[0]); i=np.abs(ya-yb).argmin(); print('paths cross at %.2f N %.2f W'%(ya[i],-x[i]))
C=pd.DataFrame(geonamescache.GeonamesCache(min_city_population=500).get_cities().values()); C['km']=np.hypot((C.latitude-ya[i])*111.2,(C.longitude-x[i])*111.2*np.cos(np.radians(ya[i]))); print(C.sort_values('km').head(7)[['name','population','latitude','longitude','km']].round(2).to_string(index=False))
h=stars.tsv('hip2.tsv')
for hip,cmd in ((26311,'DES=20024513;'),(36188,'DES=20000893;')):
    r=h[h.HIP==hip].iloc[0]; s=pd.Series(dict(hip=hip,**stars.hipparcos(r))); q=refine(cmd,s,E[hip]['t']); cr=np.cross(E[hip]['s'],E[hip]['vw']); cr/=np.linalg.norm(cr); print(hip,'older star position moves the line by %.0f km (its own error %.0f km, ours %.0f km)'%((np.array(q['w'])-np.array(E[hip]['w']))@cr,q['sig'],E[hip]['sig']))
