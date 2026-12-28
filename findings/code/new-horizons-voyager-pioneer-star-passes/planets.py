# Which known planetary systems come within reach of a spacecraft? (Needs the internet, about a minute.)
# Each host star is followed on its own, except where passes.py gives the shared motion of a pair.
import os,urllib.request,urllib.parse,numpy as np,pandas as pd
import archive
from galaxy import meet
from probes import P
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('raw',exist_ok=True)
q="select hostname,pl_name,gaia_dr3_id,ra,dec,sy_dist,sy_plx,sy_pmra,sy_pmdec,st_radv,sy_pnum from pscomppars"
if not os.path.exists('raw/planets.csv'): open('raw/planets.csv','wb').write(urllib.request.urlopen('https://exoplanetarchive.ipac.caltech.edu/TAP/sync?'+urllib.parse.urlencode(dict(query=q,format='csv')),timeout=110).read())
p=pd.read_csv('raw/planets.csv'); p['id']=p.gaia_dr3_id.fillna('').astype(str).str.extract(r'(\d{15,20})')[0]; h=p.sort_values('pl_name').groupby('hostname').first().reset_index()
I=sorted(h.id.dropna().unique()); Q={f'raw/h{i}':f"SELECT source_id,ra,dec,parallax,pmra,pmdec,radial_velocity FROM gaiadr4.gaia_source WHERE source_id IN ({','.join(I[i::8])})" for i in range(8)}
Q={k:v for k,v in Q.items() if not os.path.exists(k+'.csv')}; archive.many(Q)
g=pd.concat([pd.read_csv(f'raw/h{i}.csv',dtype={'source_id':str}) for i in range(8)]); m=h.merge(g,left_on='id',right_on='source_id',how='left',suffixes=('_a','')); F=lambda a,b:m[a].where(m[a].notna(),m[b]); R=[]
for src in('gaia','archive'):
    x=pd.DataFrame(dict(host=m.hostname,planets=m.sy_pnum,speed_from=src,ra=F('ra','ra_a'),dec=F('dec','dec_a'),plx=F('parallax','sy_plx'),pmra=F('pmra','sy_pmra'),pmdec=F('pmdec','sy_pmdec'),rv=m.radial_velocity if src=='gaia' else m.st_radv)); R.append(x[x[['ra','dec','plx','pmra','pmdec','rv']].notna().all(axis=1)&(x.plx>0)])
x=pd.concat(R,ignore_index=True); print('known planetary systems:',len(h),'; with a measured motion:',x.host.nunique(),'; without:',len(h)-x.host.nunique()); O=[]
for n in P:
    d,t,v=meet(x.ra,x.dec,x.plx,x.pmra,x.pmdec,x.rv,P[n][0],grav=False); k=(t>0)&(d<8)&(t<8000); b=x[k].copy(); b['pc'],b['kyr'],b['km_s']=meet(b.ra,b.dec,b.plx,b.pmra,b.pmdec,b.rv,P[n][0]); b.insert(0,'probe',n); O.append(b)
O=pd.concat(O); O['light_years']=O.pc*3.26156; O=O[O.pc<1.6].sort_values(['probe','kyr']); O['probe host planets speed_from pc light_years kyr km_s plx rv'.split()].round(3).to_csv('planets.csv',index=False)
print('within 4 light-years of any spacecraft in 8 million years:',sorted(O[O.light_years<4].host.unique()))
