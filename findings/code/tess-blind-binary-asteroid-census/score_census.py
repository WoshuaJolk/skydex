"""Score census light curves with the frozen blind rule. Re-runnable; appends."""
import json,sys,collections,os
sys.path.insert(0,'.'); import rep
R=[json.loads(l) for l in open('./b_census.jsonl')]
R=[r for r in R if r['testable'] and r['peaks']]
by=collections.defaultdict(list)
for r in R: by[r['num']].append(r)
PC='./paircache.json'
pc=json.load(open(PC)) if os.path.exists(PC) else {}
hits=[]
for n,v in by.items():
    for a in v:
        for b in v:
            if abs(a['sector']-b['sector'])<10: continue
            key=a['file']+'|'+b['file']
            if key not in pc: pc[key]=rep.pair_score(a['file'],b['file'],n,n,a['peaks'])
            s=pc[key]
            if s and s['score']>=4.0: hits.append(dict(num=n,A=a['sector'],B=b['sector'],**s))
json.dump(pc,open(PC,'w'))
npair=sum(1 for v in by.values() for a in v for b in v if abs(a['sector']-b['sector'])>=10)
print('testable sectors',len(R),'asteroids',len(by),'season pairs',npair)
import urllib.request
cache=json.load(open('./satcache.json')) if os.path.exists('./satcache.json') else {}
for h in hits:
    n=h['num']
    if n not in cache:
        try:
            d=json.loads(urllib.request.urlopen(f"https://ssd-api.jpl.nasa.gov/sbdb.api?sstr={n}&sat=1&phys-par=1",timeout=60).read())
            cache[n]={'name':d['object']['fullname'],'sat':[x.get('ref') for x in (d.get('sat') or [])],'D':next((p['value'] for p in d.get('phys_par',[]) if p['name']=='diameter'),None),'spin':next((p['value'] for p in d.get('phys_par',[]) if p['name']=='rot_per'),None)}
        except Exception as e: cache[n]={'err':str(e)}
    h['info']=cache[n]
json.dump(cache,open('./satcache.json','w'))
best={}
for h in hits:
    if h['num'] not in best or h['score']>best[h['num']]['score']: best[h['num']]=h
sys.path.insert(0,'.'); import shape as SH
SC='./shapecache.json'; sc=json.load(open(SC)) if os.path.exists(SC) else {}
for h in best.values():
    k=f"{h['num']}:{h['P']:.2f}"
    if h['score']>=5 and not h['info'].get('sat') and k not in sc:
        try: sc[k]=min(x for x in (SH.shape(h['num'],h['P'],h['A']),SH.shape(h['num'],h['P'],h['B'])) if x is not None)
        except Exception as e: sc[k]=None
    h['R']=sc.get(k)
json.dump(sc,open(SC,'w'))
for h in sorted(best.values(),key=lambda h:-h['score']):
    i=h['info']; print(f"{h['score']:5.2f} {i.get('name','?'):32s} P={h['P']:7.2f} S{h['A']}/S{h['B']} D={i.get('D')} spin={i.get('spin')} R={h.get('R')} known={'YES '+str(i.get('sat'))[:40] if i.get('sat') else 'no'}")
json.dump(hits,open('./hits.json','w'))
