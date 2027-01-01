"""v2 census scoring: centred windows, T=8.0 (candidate >=7.0), shape vet = max R over the pair's sectors,
R cut = 2 x largest R of known binaries passing T, harmonic check."""
import json,sys,collections,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import rep
sys.path.insert(0,'data/vet'); import shape as SH
T=8.0
R=[json.loads(l) for l in open('data/b_census_v2.jsonl')]
R=[r for r in R if r['testable'] and r['peaks']]
by=collections.defaultdict(list)
for r in R: by[r['num']].append(r)
PC='data/paircache_v2.json'; pc=json.load(open(PC)) if os.path.exists(PC) else {}
hits=[]
for n,v in by.items():
    for a in v:
        for b in v:
            if abs(a['sector']-b['sector'])<10: continue
            key=a['file']+'|'+b['file']
            if key not in pc: pc[key]=rep.pair_score(a['file'],b['file'],n,n,a['peaks'],X=T-1)
            s=pc[key]
            if s and s['score']>=T-1: hits.append(dict(num=n,A=a['sector'],B=b['sector'],**s))
json.dump(pc,open(PC,'w'))
npair=sum(1 for v in by.values() for a in v for b in v if abs(a['sector']-b['sector'])>=10)
cache=json.load(open('data/satcache.json'))
import urllib.request
for h in hits:
    n=h['num']
    if n not in cache:
        try:
            d=json.loads(urllib.request.urlopen(f"https://ssd-api.jpl.nasa.gov/sbdb.api?sstr={n}&sat=1&phys-par=1",timeout=60).read())
            cache[n]={'name':d['object']['fullname'],'sat':[x.get('ref') for x in (d.get('sat') or [])],'D':next((p['value'] for p in d.get('phys_par',[]) if p['name']=='diameter'),None),'spin':next((p['value'] for p in d.get('phys_par',[]) if p['name']=='rot_per'),None)}
        except Exception as e: cache[n]={'err':str(e)}
    h['info']=cache[n]
json.dump(cache,open('data/satcache.json','w'))
# harmonic check within each asteroid
byn=collections.defaultdict(list)
for h in hits: byn[h['num']].append(h)
best={}
for n,v in byn.items():
    v.sort(key=lambda h:-h['score'])
    for h in v:
        h['harm_of']=next((round(o['P'],2) for o in v if o is not h and o['score']>=T-1 and any(abs(h['P']/(m*o['P'])-1)<0.02 for m in (2,3))),None)
    cand=[h for h in v if h['harm_of'] is None] or v
    best[n]=max(cand,key=lambda h:h['score'])
SC='data/shapecache_v2.json'; sc=json.load(open(SC)) if os.path.exists(SC) else {}
for h in best.values():
    k=f"{h['num']}:{h['P']:.2f}:{h['A']}:{h['B']}"
    if k not in sc:
        try:
            xs=[SH.shape(h['num'],h['P'],h['A']),SH.shape(h['num'],h['P'],h['B'])]; xs=[x for x in xs if x is not None]
            sc[k]=max(xs) if xs else None
        except Exception as e: sc[k]=None
    h['R']=sc[k]
json.dump(sc,open(SC,'w'))
kR=[h['R'] for h in best.values() if h['info'].get('sat') and h['score']>=T and h['R'] is not None]
Rcut=2*max(kR) if kR else None
print('testable sectors',len(R),'asteroids',len(by),'season pairs',npair,'T',T,'known-binary max R',max(kR) if kR else None,'R cut',Rcut)
for h in sorted(best.values(),key=lambda h:-h['score']):
    i=h['info']; tier='DET' if h['score']>=T else 'cand'
    vet='impostor' if (Rcut and h['R'] is not None and h['R']>=Rcut) else 'ok'
    print(f"{h['score']:5.2f} {tier:4s} {i.get('name','?'):32s} P={h['P']:7.2f} S{h['A']}/S{h['B']} D={i.get('D')} spin={i.get('spin')} R={h['R']} {vet} known={'YES' if i.get('sat') else 'no'}")
json.dump(hits,open('data/hits_v2.json','w'))
