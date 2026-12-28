"""Builds bright-star-vanishings.csv from events.jsonl: which stars vanish fully, and the best large town."""
import json, numpy as np, pandas as pd, geonamescache, stars, ground
from refine import cities
bv=stars.tsv('hip2.tsv').set_index('HIP')['B-V']; C=pd.DataFrame(geonamescache.GeonamesCache(min_city_population=15000).get_cities().values())[['name','countrycode','latitude','longitude','population']]; C=C[C.population>=50000].reset_index(drop=True)
def disc(V,c):      # apparent width of a star in mas from brightness and colour (black body); gives 20 mas for Aldebaran, as measured
    T=4600*(1/(.92*c+1.7)+1/(.92*c+.62)); x=lambda T:np.expm1(26160/T); return 1919.3e3*10**(-(V+26.74)/5)*np.sqrt(x(T)/x(5772))
rows=[]
for l in open('events.jsonl'):
    e=json.loads(l); v=np.linalg.norm(e['vw'])/86400; th=disc(e['hp'],bv.get(e['hip'],.5)); w=th*e['km_per_mas']; f=min(1,(e['D']/w)**2); T=cities(e,e['D'],C); T['s']=T.odds*np.sqrt(T['pop']); T=T[T.odds>=.05].sort_values('s',ascending=False)
    jd,la,lo,al,sa=ground.path(e['t'],e['w'],e['vw'],np.array(e['s']),np.array(e['u'])); g=np.where((al>5)&(sa<-6))[0]
    rows.append(dict(time_utc=ground.cal(e['t']),star_hip=e['hip'],star_mag=round(e['hp'],2),asteroid=e['name'],width_km=e['D'],width_measured='yes' if e['D_known'] else 'no',seconds=round(e['D']/v,1),light_lost='all' if w<.8*e['D'] else ('nearly all' if f>.95 else f'about {100*f:.0f}%'),path_error_km=round(e['sig']),night_path=' > '.join('%.0f %.0f'%(la[i],lo[i]) for i in (g[0],g[len(g)//2],g[-1])) if len(g) else '',towns='; '.join(f'{r.city} {r.cc} {100*r.odds:.0f}%' for r in T.head(4).itertuples())))
R=pd.DataFrame(rows); R.to_csv('bright-star-vanishings.csv',index=False); print(R.light_lost.value_counts().head(3).to_dict()); print(sorted(set(R.star_hip))); pd.set_option('display.width',250,'display.max_colwidth',90); F=R[(R.light_lost=='all')&(R.night_path!='')]; print(len(F)); print(F[(F.star_mag<2.2)|((F.towns!='')&(F.path_error_km<60))].drop(columns=['width_measured','light_lost']).to_string())
