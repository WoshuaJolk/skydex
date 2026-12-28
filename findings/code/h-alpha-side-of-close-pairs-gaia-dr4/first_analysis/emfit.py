"""Displacement of the EMISSION ONLY: the continuum under H-alpha comes from ordinary stars (dl/normals.npz), not from a polynomial, so the bump and edge that every star shows at that place do not dilute the answer. RP and BP separately.
emfit.py OUT.jsonl IDS.csv        emfit.py null OUT.csv     (the normal stars themselves, each fitted with the others: how large is a false line?)"""
import os,sys,json,csv; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sa2 import *
BD={'rp':dict(u=(15.,17.),lo=9.,hi=27.),'bp':dict(u=(13.8,16.0),lo=10.,hi=20.5)}; GP=3.0; KS=4; NZ=None
def norm():
    global NZ
    if NZ is None:
        z=np.load(os.environ.get('NORMALS',P+'dl/normals.npz')); NZ=dict(G=z['grid'],ids=z['ids'])
        for b in BD:
            g=z['grid']; m=(g>=BD[b]['lo'])&(g<=BD[b]['hi']); X=z[b][:,:-1][:,m]; X=X/X.mean(1,keepdims=True); ok=np.isfinite(X).all(1)&(X.min(1)>-.05); NZ[b]=dict(g=g[m],X=X,ok=ok)
            q=X[ok]
            for _ in range(3): mu=np.median(q,0); U,S,V=np.linalg.svd(q-mu,full_matrices=False); r=((q-mu)-(q-mu)@V[:KS].T@V[:KS]).std(1); q=q[r<np.percentile(r,96)]
            NZ[b]['mu']=mu; NZ[b]['V']=V[:6]
    return NZ
def cont(y,b,line):
    """continuum under the line from the sides, using the shapes of normal stars; y on the band grid"""
    N=norm()[b]; g=N['g']; sd=np.abs(g-line)>GP; sc=y[sd].mean(); A=np.c_[N['mu'],N['V'].T]; w=np.r_[0,.02*np.ones(len(N['V']))]; c=np.linalg.solve(A[sd].T@A[sd]+np.diag(w**2*sd.sum()),A[sd].T@(y[sd]/sc)); return sc*(A@c),float(np.std(y[sd]/sc-A[sd]@c))
def emission(sp,b,line):
    g=norm()[b]['g']; y=sp(g); C,rs=cont(y,b,line); e=(y-C)*np.clip(GP+.5-np.abs(g-line),0,1); return g,C,e,rs
def one(sid):
    d=pd.read_parquet(P+f'dl/xp/{sid}.parquet',filters=[('source_id','==',int(sid))]); out=dict(t=str(sid),s=str(sid))
    for b in BD:
        try:
            T=load(d,int(sid),b)
            if len(T)<15: continue
            sp,s,F,keep=mean(T); q=np.arange(*BD[b]['u'],.05); best=None
            for ln in np.arange(BD[b]['u'][0],BD[b]['u'][1]+.01,.25):                      # line place = where the emission peaks
                g,C,e,rs=emission(sp,b,ln); k=e.argmax(); 
                if best is None or abs(g[k]-ln)<best[0]: best=(abs(g[k]-ln),ln,g,C,e,rs)
            _,ln,g,C,e,rs=best; c0=np.interp(ln,g,C); h=float(e.max()/c0); ew=float(e.sum()*(g[1]-g[0])/c0); a_,b_=g[0],g[-1]; Cf=lambda u:np.interp(u,g,C); Ef=lambda u:np.interp(u,g,e,left=0,right=0); D=[];H=[];I=[]
            for i,v in enumerate(T):
                if not keep[i]: continue
                x=v.u-s[i]; k=(x>a_+.6)&(x<b_-.6)
                if k.sum()<9: continue
                x=x[k]; z=(x-ln)/9; w=1/v.e[k]; m=Cf(x); d1=(Cf(x+.25)-Cf(x-.25))/.5; dE=(Ef(x+.25)-Ef(x-.25))/.5; N=np.c_[m,d1,z*m,z*z*m,np.ones(len(x)),Ef(x)]*w[:,None]; Q,_=np.linalg.qr(N/np.sqrt((N**2).sum(0)+1e-30)); y=v.f[k]*w; y=y-Q@(Q.T@y); f=-dE*F[i]*w; f=f-Q@(Q.T@f); hh=f@f
                if hh<=0: continue
                pm=PIX/np.median(np.diff(v.u)); D.append(f@y/hh*pm); H.append(hh/pm**2); I.append(i)
            out[b]=dict(line=round(float(ln),2),h=round(h,4),ew=round(ew,4),rs=round(rs,4),flux=float(np.median([x.f.sum() for x in T])),height=round(h,3),i=I,d=[round(float(x),3) for x in D],e=[round(float(x),3) for x in 1/np.sqrt(H)],meta=[[round(float(x),4) for x in (T[i].a,T[i].fov,T[i].rate,T[i].ac,T[i].t,T[i].row,T[i].gate if T[i].gate is not None else 0)] for i in I])
        except Exception as e_: out[b]=dict(err=type(e_).__name__+' '+str(e_)[:80])
    return out
if __name__=='__main__':
    if sys.argv[1]=='null':
        N=norm(); w=csv.writer(open(sys.argv[2],'w')); w.writerow('id band h ew rs'.split())
        for b in BD:
            g=N[b]['g']; ln={'rp':16.,'bp':14.9}[b]
            for i,y in zip(N['ids'],N[b]['X']): C,rs=cont(y,b,ln); e=(y-C)*np.clip(GP+.5-np.abs(g-ln),0,1); c0=np.interp(ln,g,C); w.writerow([i,b,round(e[np.abs(g-ln)<1].max()/c0,4),round(e.sum()*(g[1]-g[0])/c0,4),round(rs,4)])
    else:
        O=sys.argv[1]; done={json.loads(l)['t'] for l in open(O)} if os.path.exists(O) else set(); ids=[r['source_id'] for r in csv.DictReader(open(sys.argv[2])) if r['source_id'] not in done and os.path.exists(P+'dl/xp/'+r['source_id']+'.parquet')]; print(len(ids),flush=True)
        with open(O,'a') as f:
            for k,i in enumerate(ids):
                f.write(json.dumps(one(i))+'\n'); f.flush()
                if k%50==0: print(k,flush=True)
        print('DONE',flush=True)
