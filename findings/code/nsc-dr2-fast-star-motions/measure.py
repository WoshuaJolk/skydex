"""The measurement. measure.py fetch [test] | classify [test|first]. Test uses stars dropped from the first sample, which are outside sample2.csv.
fetch: every measurement in a cone of max(15, 4 pm + 11) arcsec with the identifier, position, number of detections and motion of its entry; 20 stars per request, two at a time, cached per star.
classify: outcome2.judge() on the detections found by common.ontrack(); writes outcomes.csv."""
import sys,csv,json,os,time,math,hashlib,collections,numpy as np,concurrent.futures as cf; import dl,outcome2 as Q; from common import *
OD=C+'out/'; os.makedirs(OD,exist_ok=True); LOG='measure.log'; h=lambda i:hashlib.sha256(i.encode()).hexdigest()
OC=('id','ora','odec','ondet','pmra','pmdec','pmraerr','pmdecerr')
def log(*a):
    with open(LOG,'a') as f: print(time.strftime('%H:%M:%S'),*a,file=f,flush=True)
    print(*a,flush=True)
def sample(test):
    ALL=json.load(open(C+'pool2.json')); S=[o for o in ALL if o['stratum']=='main' and (o['role']=='control' or o['bin']>=3)]; P={o['source_id']:o['star']['pm'] for o in S}
    if not test: return [(o['star'],o['role'],o['parent'],P[o['parent']] if o['role']=='control' else o['star']['pm']) for o in S]
    ids={o['source_id'] for o in ALL}; T=[o['star'] for o in json.load(open(C+'cand.json'))['out'] if o['ok'] and o['stratum']=='main' and o['role']=='program' and o['bin']>=3 and o['source_id'] not in ids]; return [(s,'program','',s['pm']) for s in T[:40]]
def fetch(S):
    todo=[s for s,*_ in S if not os.path.exists(OD+s['source_id']+'.json')]; fail=[]; n=[0,0]
    def sql(i,s): return f"(SELECT {i} i,o.id,o.ra ora,o.dec odec,o.ndet ondet,o.pmra,o.pmdec,o.pmraerr,o.pmdecerr,m.exposure,m.mjd,m.ra,m.dec,m.raerr,m.decerr,m.mag_auto,m.filter FROM nsc_dr2.object o JOIN nsc_dr2.meas m ON m.objectid=o.id WHERE q3c_radial_query(o.ra,o.dec,{s['ra']:.8f},{s['dec']:.8f},{max(15,4*s['pm']/1000+11)/3600:.6f}))"
    def go(B):
        n[0]+=1
        try: R=dl.rows(dl.q(' UNION ALL '.join(sql(i,s) for i,s in enumerate(B)),'i,',tries=3,t=280))
        except Exception as e:
            if len(B)>1: go(B[:len(B)//2]); go(B[len(B)//2:])
            else: fail.append(B[0]['source_id']); log('FAILED',B[0]['source_id'],str(e)[:100])
            return
        by=collections.defaultdict(lambda:dict(o={},m=[]))
        for r in R:
            d=by[int(r['i'])]; d['o'].setdefault(r['id'],{k:r[k] for k in OC[1:]}); d['m'].append({k:r[k] for k in('id','exposure','mjd','ra','dec','raerr','decerr','mag_auto','filter')})
        for i,s in enumerate(B): f=OD+s['source_id']+'.json'; open(f+'.tmp','w').write(json.dumps(by[i])); os.replace(f+'.tmp',f)
        n[1]+=len(B)
        if n[0]%10==0: log('requests',n[0],'stars',n[1],'of',len(todo))
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(go,[todo[i:i+18] for i in range(0,len(todo),18)]))
    log('fetch done: requests',n[0],'stars',n[1],'of',len(todo),'failed',len(fail)); return fail
f=lambda v:float(v) if v not in('',None) else float('nan')
def load(i):
    d=json.load(open(OD+i+'.json')); M=meas(d['m']); M['id']=np.array([r['id'] for r in d['m']]); return d['o'],M
def entries(s,O,M,I):
    E=[]
    for k,n in collections.Counter(M['id'][I]).items():
        o=O[k]; dx,dy=off(s,f(o['ora']),f(o['odec'])); E.append(dict(id=k,non=n,ndet=int(o['ondet']),pmra=f(o['pmra']),pmdec=f(o['pmdec']),pmraerr=f(o['pmraerr']),pmdecerr=f(o['pmdecerr']),dx=float(dx),dy=float(dy)))
    return E
def nearest(s,O):
    best=None
    for k,o in O.items():
        dx,dy=off(s,f(o['ora']),f(o['odec'])); d=math.hypot(dx,dy)
        if best is None or d<best[0]: best=(d,dict(id=k,ndet=int(o['ondet']),pmra=f(o['pmra']),pmdec=f(o['pmdec']),pmraerr=f(o['pmraerr']),pmdecerr=f(o['pmdecerr'])))
    return best
def plain20(s,E): pm=math.hypot(s['pmra'],s['pmdec']); return any(e['ndet']>=3 and math.hypot(e['pmra']-s['pmra'],e['pmdec']-s['pmdec'])<.2*pm for e in E)
def one(s,role,parent,v):
    import grouping as G; i=s['source_id']; O,M=load(i); I=ontrack(s,M); E=entries(s,O,M,I); nr=nearest(s,O); c,a,l,r=Q.judge(s,E,v,nr and nr[1]); b=max(E,key=lambda e:(e['non'],e['ndet'])) if E else None
    old=ontrack(s,meas(json.load(open(C+f'meas/{i}.json')))) if os.path.exists(C+f'meas/{i}.json') else None; alt=lambda q:Q.judge(s,entries(s,O,M,ontrack(s,M,q)),v)[1]
    sh=[]
    for x,y in((10,0),(-10,0),(0,10),(0,-10)): J=ontrack(s,M,RTRACK,(x,y)); sh.append((len(J)>=6,Q.judge(s,entries(s,O,M,J),v)[1] if len(J) else False))
    return dict(source_id=i,role=role,parent=parent,cls=c,any=int(a),big=int(l),near=int(r),ndet=len(I),same_as_frozen='' if old is None else int(len(old)==len(I)),entries=len(E),entries2=sum(e['non']>=2 for e in E),top=round(b['non']/len(I),2) if E else '',big_id=b['id'] if E else '',big_pmra=round(b['pmra'],1) if E else '',big_pmdec=round(b['pmdec'],1) if E else '',near_dist=round(nr[0],2) if nr else '',near_own=int(bool(nr) and nr[1]['id'] in {e['id'] for e in E}),any03=int(alt(.3)),any08=int(alt(.8)),any_first=int(G.classify(s,E)=='correct'),any_plain20=int(plain20(s,E)),shift6=sum(z[0] for z in sh),shift_ok=sum(z[1] for z in sh))
if __name__=='__main__':
    test='test' in sys.argv; S=sample(test)
    if sys.argv[1]=='fetch': sys.exit(len(fetch(S))>0)
    if 'first' in sys.argv:
        L=sorted([x for x in S if x[1]=='control'],key=lambda x:h(x[0]['source_id']))[:100]; R=[one(*x) for x in L]; lost=100-sum(r['any'] for r in R); print('first 100 controls: lost any',lost,'largest',100-sum(r['big'] for r in R),'nearest',100-sum(r['near'] for r in R),'| classes',dict(collections.Counter(r['cls'] for r in R)),'| same detections as frozen',sum(r['same_as_frozen']==1 for r in R),'of',sum(r['same_as_frozen']!='' for r in R)); sys.exit(lost>20)
    R=[one(*x) for x in S]; o='outcomes_test.csv' if test else 'outcomes.csv'; w=csv.DictWriter(open(o,'w'),R[0]); w.writeheader(); w.writerows(R); print('classified',len(R),'to',o,'| detections differ from the frozen lists',sum(r['same_as_frozen']==0 for r in R))
    if test: print(collections.Counter(r['cls'] for r in R)); [print(r) for r in R[:4]]
