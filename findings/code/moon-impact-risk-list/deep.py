import sys,time,glob; from risk import *
def deep(o,dates,b=4,n=400,cut=1e-6,rng=None,N=4000):
    rng=rng or np.random.default_rng(3); out=[]
    Tm=float(np.median(dates)); o.split(max(Tm,o.t0+400)); keep=[k for k in range(o.res.shape[1]) if np.abs(o.res[:,k]).max()>0]; o.B=np.c_[o.dir,o.res[:,keep]]
    z=np.linspace(-4.5,4.5,n); s,A=o.states(z); allr=run(s,o.t0,A,tstart=min(dates)-32,t1=max(dates)+32,nth=1)
    for T in dates:
        r=allr[np.abs(allr['t']-T)<32]; seg=sorted(segments(r,z,b,cut),key=lambda g:g[1]); done=[]; P=0;V=0;H=0;best=None; tried=0; near=None
        for g in seg:
            if tried>=5 or g[1]>4e5+.1*(g[7]-g[6])*g[2]: break
            if any(abs(d['c']-g[0])*g[2]<2e5 for d in done): continue
            tried+=1; q=home(o,b,g)
            if q is None or any(abs(d['c']-q['c'])<8*reff(b,q['v'])/q['s1'] for d in done): continue
            done.append(q); near=min(near or 1e99,q['d0'])
            if q['d0']>12*q['s2']+3*reff(b,q['v']): continue
            x=strike(o,b,q,rng,N)
            if x and x['edge']>.02: x=strike(o,b,q,rng,N*3,wide=4.) or x
            if x is None: continue
            if 0<x['hits']<200: x=strike(o,b,q,rng,N*8) or x
            if best is None or x['P']>best['P']: best=dict(x,c=float(q['c']),s1=float(q['s1']),s2=float(q['s2']),miss=float(q['d0']))
            P+=x['P']; V+=x['err']**2; H+=x['hits']
        out.append(dict(des=o.des,T=T,P=P,err=float(np.sqrt(V)),hits=H,lines=len(done),near=near,best=best))
    return out
def groups(m,gap=20):
    g=[]
    for t,d,v,w in sorted(m):
        if g and t-g[-1]['t1']<gap: q=g[-1]; q['t1']=t; q['w']+=w; q['k']+=1; q['ts'].append(t); q['d']=min(q['d'],d)
        else: g.append(dict(t1=t,w=w,k=1,ts=[t],d=d))
    for q in g: q['T']=float(np.median(q['ts']))
    return g
if __name__=='__main__':
    k,m,lim=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); obs=load(); fn='deep_%d.jsonl'%k; done={json.loads(l)['des'] for l in open(fn)} if os.path.exists(fn) else set(); only=sys.argv[4].split(',') if len(sys.argv)>4 else None; T0=time.time(); S=[]
    for f in glob.glob('scan_*.jsonl'):
        for l in open(f):
            if l.endswith('\n'):
                r=json.loads(l); g=[q for q in groups(r.get('moon') or []) if q['k']>=(2 if r['n']<2000 else 3) or q['d']<3e4]
                if g and r['des'] in obs: S.append((r['des'],g))
    seen=set(); S=[x for x in S if not (x[0] in seen or seen.add(x[0]))]
    S.sort(key=lambda x:x[0]); S=[x for x in S if x[0] in only] if only else [x for x in S if sum(map(ord,x[0]))%m==k]
    if k==0: print(sum(len(g) for _,g in S)*(1 if only else m),'object-dates (approx)',flush=True)
    out=open(fn if not only else 'deep_test.jsonl','a')
    for d,g in S:
        if d in done and not only: continue
        if time.time()-T0>lim: break
        t=time.time()
        try: R=deep(Obj(obs[d]),[q['T'] for q in g])
        except Exception as e: R=[dict(des=d,error=repr(e)[:100],P=0,T=0)]
        out.write(json.dumps(dict(des=d,sec=round(time.time()-t,1),res=R))+'\n'); out.flush()
        if only:
            for x in R: print(d,cal(x['T'])[:10] if x['T'] else '',x.get('error',''),'P %.2e +- %.0e hits %d lines %d'%(x['P'],x.get('err',0),x.get('hits',0),x.get('lines',0)),'' if not x.get('best') else 'miss %.0f s2 %.0f v %.1f c %.2f'%(x['best']['miss'],x['best']['s2'],x['best']['v'],x['best']['c']),'%.1fs'%(time.time()-t))
