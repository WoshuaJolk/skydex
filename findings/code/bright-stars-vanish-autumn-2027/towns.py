"""Prints the odds for each large town for the events in events.jsonl."""
import json, sys, geonamescache, pandas as pd, ground
from refine import cities
C=pd.DataFrame(geonamescache.GeonamesCache(min_city_population=15000).get_cities().values())[['name','countrycode','latitude','longitude','population']]
if __name__=='__main__':
    lim,least=int(sys.argv[1]),float(sys.argv[2]); only=sys.argv[3:]
    for l in open('events.jsonl'):
        e=json.loads(l)
        if only and str(e['hip']) not in only: continue
        T=cities(e,e['D'],C); T=T[(T['pop']>=lim)&(T.odds>=least)].sort_values('utc'); print('\n##',ground.cal(e['t'],'%Y-%m-%d %H:%M UTC'),'HIP',e['hip'],'mag %.1f'%e['hp'],e['name'],'D %.0f km, %.1f s, error %.0f km'%(e['D'],e['D']/(sum(v*v for v in e['vw'])**.5/86400),e['sig'])); print(T.head(70).to_string(index=False) if len(T) else '   no large towns')
