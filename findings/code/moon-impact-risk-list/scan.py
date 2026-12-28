import sys,time; from brute import *
k,m,lim=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); N=1500; fn='scan_%d.jsonl'%k; done=set()
if os.path.exists(fn): done={json.loads(l)['des'] for l in open(fn)}
T=time.time(); out=open(fn,'a')
while time.time()-T<lim:
    L=[l for i,l in enumerate(open('orbits.jsonl')) if i%m==k and l.endswith('\n')]; new=0
    for l in L:
        o=json.loads(l)
        if o['des'] in done or time.time()-T>lim: continue
        done.add(o['des']); new+=1; t=time.time(); R={'des':o['des']}
        try:
            if not o.get('cov'): raise ValueError('no covariance')
            q=Obj(o)
            if q.t0<2446140: raise ValueError('orbit dated before 1985')
            rng=np.random.default_rng(7); sd=np.sqrt(np.diag(q.C)); w,U=np.linalg.eigh(q.C/np.outer(sd,sd)); Lc=sd[:,None]*U*np.sqrt(np.maximum(w,0)); X=q.x0+rng.standard_normal((N,len(q.x0)))@Lc.T
            ok=(X[:,0]<.98)&(X[:,0]>0)&(X[:,1]>.01); X=X[ok]; s,A=par2state(q,X)
            pr=run(s[:250],q.t0,A[:250],nth=1,thr=4e6,cap=250*200,eps=1e-5); R['pilot']=int(((pr['body']==4)&(pr['t']<jd(2101))).sum())
            pm=np.sort(pr[(pr['body']==4)&(pr['t']<jd(2101))],order='t'); vv=np.sqrt(np.maximum((np.linalg.norm(pm['v'],axis=1)/86400)**2-2*MU[4]/pm['dmin'],.01)); w0=reff(4,vv)/4e6/min(250,len(X)); best=max([w0[(pm['t']>=t0)&(pm['t']<t0+40)].sum() for t0 in pm['t']],default=0.); R['best']=float('%.2e'%best)
            if best<3e-6: R['n']=0; R['moon']=[]; R['earth']=[]; R['sec']=round(time.time()-t,1); out.write(json.dumps(R)+'\n'); out.flush(); continue
            r=run(s,q.t0,A,nth=1,thr=3.2e5,cap=N*80,eps=1e-5); r=r[r['t']<jd(2101)]
            for b,nm,cap_r in ((4,'moon',1.5e5),(5,'earth',1.5e5)):
                x=r[r['body']==b]; v=np.linalg.norm(x['v'],axis=1)/86400; vi=np.sqrt(np.maximum(v**2-2*MU[b]/x['dmin'],.01)); bb=x['dmin']*v/vi; g=bb<cap_r
                R[nm]=[[round(float(a),2),round(float(d)),round(float(c),2),float('%.3e'%(1/len(X)*(reff(b,c)/cap_r)**2))] for a,d,c in zip(x['t'][g],x['dmin'][g],vi[g])]
            R['n']=int(len(X))
        except Exception as e: R['error']=repr(e)[:120]
        R['sec']=round(time.time()-t,1); out.write(json.dumps(R)+'\n'); out.flush()
    if not new: time.sleep(4)
