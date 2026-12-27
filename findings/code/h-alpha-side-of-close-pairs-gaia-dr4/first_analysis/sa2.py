"""Where on the sky is the H-alpha light? Per-visit line position against the rest of the spectrum, and its dependence on Gaia's scan angle.
sa2.py run OUT.jsonl ids.csv [neighbours used per target, default 4]     reads dl/xp/<id>.parquet written by cdnfetch.py
Sign: a line source at (E,N) mas from the continuum moves the line by +(E sin psi + N cos psi). Method of mean() and of the projection is that of ideas/gpu-model_work/sa.py (frozen); new: nuisance terms, block shuffles, halves, telescopes, harmonics, fake line, neighbours."""
import os,sys,json,zlib; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from scipy.interpolate import LSQUnivariateSpline
P=''; SL='csl_dr4.parquet'; PIX=58.933
def scan():
    p=P+'dl/scan_'
    if not os.path.exists(p+'a2.npy'):
        import pyarrow.parquet as pq
        for c,n in (('obmt_time','t'),('scan_angle_fov1','a1'),('scan_angle_fov2','a2')): x=pq.read_table(SL,columns=[c])[c].to_numpy(); np.save(p+n+'.npy',x if n=='t' else x.astype(np.float32))
        t=np.load(p+'t.npy'); assert (np.diff(t)>0).all()
    return [np.load(p+n+'.npy',mmap_mode='r') for n in ('t','a1','a2')]
SC=scan()
def psi(tid):
    ob=204800*((tid>>17)&0x3FFFFFFFFFF); fov=(tid>>15)&3; j=np.clip(np.searchsorted(SC[0],ob)-1,0,len(SC[0])-1); a=np.where(fov==0,SC[1][j],SC[2][j]).astype(float); a[np.abs(SC[0][j]-ob)>30e9]=np.nan; return np.radians(a),fov,(tid>>12)&7
class V: pass
def load(d,sid,band):
    """list of visits: v.u,v.f,v.e arrays; v.a scan angle; v.z nuisance (telescope, across rate, across position, time), v.row, v.t"""
    d=d[d.source_id==sid]; d=d[~d.transit_id.duplicated()]; a,fov,row=psi(d.transit_id.values.astype(np.int64)); T=[]
    for k,r in enumerate(d.itertuples()):
        u,f,e,ms=(getattr(r,band+x) for x in ('_pseudo_wavelength','_flux','_flux_error','_masked_samples'))
        if u is None or f is None or e is None or len(u)<30 or len(u)!=len(f) or not np.isfinite(a[k]): continue
        u,f,e=(np.asarray(x,float) for x in (u,f,e)); ok=np.isfinite(u)&np.isfinite(f)&(e>0)
        if ms is not None and len(ms): ok[[i for i in ms if i<len(ok)]]=False
        if ok.sum()<30: continue
        v=V(); v.u,v.f,v.e=u[ok],f[ok],np.hypot(e[ok],.02*np.abs(f[ok])); v.a=a[k]; v.row=int(row[k]); v.fov=int(fov[k]); v.t=float(r.rp_obs_time) if np.isfinite(r.rp_obs_time) else np.nan; v.gate=getattr(r,band+'_gate'); v.rate=getattr(r,band+'_ac_rate'); v.ac=getattr(r,band+'_ac_window_centre'); v.rate=float(v.rate) if v.rate is not None and np.isfinite(v.rate) else 0.; v.ac=float(v.ac) if v.ac is not None and np.isfinite(v.ac) else 990.
        T.append(v)
    t=np.array([v.t for v in T]); m=np.nanmedian(t) if len(t) else 0
    for v in T:
        if not np.isfinite(v.t): v.t=m
    return T
def mean(T,it=4):
    s=np.zeros(len(T)); F=np.array([v.f.sum() for v in T]); F=np.where(F>0,F,1.); keep=np.ones(len(T),bool)
    for k in range(it):
        U=np.concatenate([v.u-s[i] for i,v in enumerate(T) if keep[i]]); Y=np.concatenate([v.f/F[i] for i,v in enumerate(T) if keep[i]]); o=np.argsort(U); U,Y=U[o]+np.arange(len(U))*1e-9,Y[o]; kn=np.arange(U[0]+2,U[-1]-2,.6 if len(U)>1500 else 1.0); kn=kn[np.searchsorted(U,kn+.3)-np.searchsorted(U,kn-.3)>=1]
        w=np.ones(len(U))
        for _ in range(3): sp=LSQUnivariateSpline(U,Y,kn,w=w,k=3); r=Y-sp(U); sc=1.48*np.median(np.abs(r))+1e-9; w=1/np.sqrt(1+(r/(4*sc))**2)
        d=sp.derivative()
        for i,v in enumerate(T):
            x=v.u-s[i]; A=np.c_[sp(x),d(x)]/v.e[:,None]; c,*_=np.linalg.lstsq(A,v.f/v.e,rcond=None); F[i]=c[0] if c[0]>0 else F[i]; s[i]+=np.clip(-c[1]/max(c[0],1e-9),-1,1)
        s-=np.median(s); keep=(np.abs(s)<4)&(F>.2*np.median(F))
    return sp,s,F,keep
def linefn(sp,line):
    side=np.r_[line-6:line-3.4:.1,line+3.4:line+6:.1]; pc=np.polyfit(side,sp(side),2); g=np.arange(line-5,line+5.01,.02); y=np.where(np.abs(g-line)<4.5,(sp(g)-np.polyval(pc,g))*np.clip(4.5-np.abs(g-line),0,1),0)
    return (lambda u:np.interp(u,g,y,left=0,right=0)),float(np.polyval(pc,line)),float(y.max()/abs(np.polyval(pc,line)))
def shifts(T,sp,s,keep,line,L,W=14,fake=0.):
    """per-visit displacement (mas) of the line template L; fake: use the same template moved by that many samples, true line and its motion projected out"""
    d1,d2=sp.derivative(),sp.derivative(2); D=[];H=[];I=[]; dL=lambda u:(L(u+.05)-L(u-.05))/.1; c=line+fake
    for i,v in enumerate(T):
        if not keep[i]: continue
        x=v.u-s[i]; k=np.abs(x-c)<W
        if k.sum()<18: continue
        x=x[k]; z=(x-c)/W; m=sp(x); w=1/v.e[k]; N=[m,d1(x),d2(x),z*m,z*z*m,np.ones(len(x)),L(x)]
        if fake: N+=[dL(x),L(x-fake)]
        N=np.c_[tuple(N)]*w[:,None]; q,_=np.linalg.qr(N/np.sqrt((N**2).sum(0)+1e-30)); y=v.f[k]*w; y=y-q@(q.T@y); Fi=v.f[k].sum()/m.sum(); h=-dL(x-fake)*Fi*w; h=h-q@(q.T@h); hh=h@h
        if hh<=0: continue
        pm=PIX/np.median(np.diff(v.u)); D.append(h@y/hh*pm); H.append(hh/pm**2); I.append(i)
    return np.array(D),np.array(H),np.array(I)
def weights(d,hh):
    x=np.abs(d-np.median(d))*np.sqrt(hh); sg=1.48*np.median(x); return hh/sg**2/(1+(x/sg/4)**2)
def solve(d,wt,S,C,Z):
    """weighted fit d = E S + N C + Z b. S, C may be (many, visits) for shuffles. Returns chi2 gain (and E,N, errors for one)"""
    r=np.sqrt(wt); q,_=np.linalg.qr(Z*r[:,None]); y=d*r; y=y-q@(q.T@y); S=np.atleast_2d(S)*r; C=np.atleast_2d(C)*r; Sq,Cq=S@q,C@q; a=(S**2).sum(1)-(Sq**2).sum(1); b=(C**2).sum(1)-(Cq**2).sum(1); c=(S*C).sum(1)-(Sq*Cq).sum(1); u,v=S@y,C@y; D=a*b-c*c; E,N=(b*u-c*v)/D,(a*v-c*u)/D; return E*u+N*v,E,N,np.sqrt(b/D),np.sqrt(a/D)
def test(d,hh,v,n=2000,block=True,seed=1):
    """offset fits of one set of per-visit shifts; p from shuffled scan angles, by visit and by group of visits (same day)"""
    A=np.array([x.a for x in v]); wt=weights(d,hh); O=np.ones((len(d),1)); z=lambda q:(q-q.mean())/(q.std()+1e-9); Z=np.c_[O,z(np.array([x.fov for x in v],float)),z(np.array([x.rate for x in v])),z(np.array([x.ac for x in v])),z(np.array([x.t for x in v]))]; Z=Z[:,(Z**2).sum(0)>0]; t=np.array([x.t for x in v]); o=np.argsort(t); g=np.zeros(len(t),int); g[o]=np.r_[0,np.cumsum(np.diff(t[o])>1.)]
    ng=g.max()+1; ga=np.array([A[g==k][0] for k in range(ng)]); out={}; rng=np.random.default_rng(seed); S,C=np.sin(A),np.cos(A)
    for nm,Zz in (('raw',O),('nui',Z)):           # raw = constant only
        ch,E,N,eE,eN=[float(x[0]) for x in solve(d,wt,S,C,Zz)]; h2=float(solve(d,wt,np.sin(2*A),np.cos(2*A),np.c_[Zz,S,C])[0][0]); m=0; mb=0; k=0
        while k<n:
            b=min(n-k,4000); q=rng.permuted(np.tile(A,(b,1)),axis=1); m+=int((solve(d,wt,np.sin(q),np.cos(q),Zz)[0]>=ch).sum())
            if block: q=rng.permuted(np.tile(ga,(b,1)),axis=1)[:,g]; mb+=int((solve(d,wt,np.sin(q),np.cos(q),Zz)[0]>=ch).sum())
            k+=b
            if min(m,mb if block else m)>=50: break
        out[nm]=dict(E=E,N=N,eE=eE,eN=eN,ch=ch,p=(m+1)/(k+1),pb=(mb+1)/(k+1) if block else None,h2=h2)
    out['n']=len(d); out['ng']=int(ng); return out
def agree(d,hh,v,n=400):
    """time halves, telescopes: offsets and how well they agree (chi2 for 2 degrees of freedom)"""
    t=np.array([x.t for x in v]); f=np.array([x.fov for x in v]); A=np.array([x.a for x in v]); wt=weights(d,hh); o={}
    for nm,m in (('time',t<np.median(t)),('fov',f==0)):
        r=[]
        for k in (m,~m):
            if k.sum()<8: break
            r.append([float(x[0]) for x in solve(d[k],wt[k],np.sin(A[k]),np.cos(A[k]),np.ones((k.sum(),1)))])
        if len(r)==2: a,b=r; o[nm]=dict(a=a[1:],b=b[1:],chi2=(a[1]-b[1])**2/(a[3]**2+b[3]**2)+(a[2]-b[2])**2/(a[4]**2+b[4]**2))
    return o
def cont(sp,line): return float(np.median(sp(np.r_[line-6:line-3.4:.1,line+3.4:line+6:.1])))
def plant(T,s,F,sp,line,Lt,lt,ct,dE,dN):
    """add the target's line (profile Lt relative to its continuum ct, centred at lt) to a neighbour's visits at offset dE,dN mas"""
    c=cont(sp,line); 
    for i,v in enumerate(T): pm=PIX/np.median(np.diff(v.u)); x=v.u-s[i]-(dE*np.sin(v.a)+dN*np.cos(v.a))/pm; g=Lt(x-line+lt)/ct*c*F[i]; g*=1+.0*g; v.f=v.f+g; v.e=np.hypot(v.e,.02*np.abs(g))
    return T
def response(T,sp,s,F,keep,line,L,ct,D0,I0,step=10.):
    """how much of a real displacement of this source's own line the fit returns: move the line by 10 mas east, then north"""
    out=[]
    for th in (np.pi/2,0.):
        X=[V() for _ in T]; [x.__dict__.update(t.__dict__) for x,t in zip(X,T)]
        for i,x in enumerate(X): pm=PIX/np.median(np.diff(x.u)); z=x.u-s[i]; k=step*np.cos(x.a-th)/pm; x.f=x.f+F[i]*(L(z-k)-L(z))
        q,qs,qF,qk=mean(X); g=np.arange(line-1,line+1,.05); ln=float(g[(-q.derivative(2)(g)).argmax()]); L2,c2,h2=linefn(q,ln); D,H,I=shifts(X,q,qs,qk,ln,L2); a=dict(zip(I0,D0)); j=[m for m,i in enumerate(I) if i in a]; tr=np.array([step*np.cos(X[I[m]].a-th) for m in j]); out.append(float(np.polyfit(tr,D[j]-np.array([a[I[m]] for m in j]),1,w=np.sqrt(weights(D,H)[j]))[0]))
    return out
def one(sid,NB=4,n=100000):
    d=pd.read_parquet(P+f'dl/xp/{sid}.parquet'); out=dict(id=str(sid)); 
    for band,(a,b) in (('rp',(8,18)),('bp',(38,50))):
        try:
            T=load(d,sid,band)
            if len(T)<12: out[band]=dict(n=len(T)); continue
            sp,s,F,keep=mean(T); g=np.arange(a,b,.05); line=float(g[(-sp.derivative(2)(g)).argmax()]); L,ct,h=linefn(sp,line); D,H,I=shifts(T,sp,s,keep,line,L); v=[T[i] for i in I]; o=test(D,H,v,n if band=='rp' else 10000); o.update(line=line,height=h,rpflux=float(np.median([x.f.sum() for x in T])),agree=agree(D,H,v)); out[band]=o
            if band=='rp':
                out['visits']=[[round(float(x),4) for x in (D[k],1/np.sqrt(H[k]),v[k].a,v[k].fov,v[k].rate,v[k].ac,v[k].t,v[k].row,v[k].gate)] for k in range(len(D))]
                out['resp']=response(T,sp,s,F,keep,line,L,ct,D,I)
                Df,Hf,If=shifts(T,sp,s,keep,line,L,fake=9.); out['fake']=test(Df,Hf,[T[i] for i in If],10000); base=(L,line,ct)
        except Exception as e: out[band]=dict(err=type(e).__name__+' '+str(e)[:80])
    if NB and 'rp' in out and 'line' in out['rp']:
        fl=out['rp']['rpflux']; ids=[int(x) for x in pd.unique(d.source_id) if x!=sid]; C=[]
        for i in ids:
            T=load(d,i,'rp')
            if len(T)>=20: C.append((abs(np.log(max(np.median([x.f.sum() for x in T]),1)/fl)),i,T))
        C.sort(key=lambda x:x[:2]); out['nb']=[]; rng=np.random.default_rng(zlib.crc32(str(sid).encode()))
        for _,i,T in C[:NB]:
            try:
                sp,s,F,keep=mean(T); r=dict(id=str(i),flux=float(np.median([x.f.sum() for x in T]))); g0=float(base[1])
                for off in (0,2,5,10):
                    th=rng.uniform(0,2*np.pi); X=[V() for _ in T]; [x.__dict__.update(t.__dict__) for x,t in zip(X,T)]; X=plant(X,s,F,sp,g0,*base,off*np.sin(th),off*np.cos(th)); sq,sq_s,Fq,kq=mean(X); g=np.arange(g0-1.5,g0+1.5,.05); ln=float(g[(-sq.derivative(2)(g)).argmax()]); L,ct,h=linefn(sq,ln); D,H,I=shifts(X,sq,sq_s,kq,ln,L); o=test(D,H,[X[k] for k in I],10000 if off==0 else 2000,seed=2); o['true']=[off*np.sin(th),off*np.cos(th)]; o['height']=h; r[str(off)]=o
                out['nb'].append(r)
            except Exception as e: out['nb'].append(dict(id=str(i),err=type(e).__name__+' '+str(e)[:80]))
    return out
def line_(o):
    r=o.get('rp',{}); 
    if 'raw' not in r: return f"{o['id']} {r}"
    a,b=r['raw'],r['nui']; f=o.get('fake',{}).get('raw',{}); q=o.get('bp',{}).get('raw',{}); return '%s n %d/%d h %.2f | E %.1f+-%.1f N %.1f+-%.1f ch %.1f p %.5f block %.5f | nui E %.1f N %.1f p %.5f block %.5f | h2 %.1f | halves %.1f fov %.1f | fake p %.4f | resp %.2f %.2f | bp E %.1f+-%.1f N %.1f+-%.1f p %.4f'%(o['id'],r['n'],r['ng'],r['height'],a['E'],a['eE'],a['N'],a['eN'],a['ch'],a['p'],a['pb'],b['E'],b['N'],b['p'],b['pb'],a['h2'],r['agree'].get('time',{}).get('chi2',-1),r['agree'].get('fov',{}).get('chi2',-1),f.get('p',9),*o.get('resp',[0,0]),q.get('E',0),q.get('eE',0),q.get('N',0),q.get('eN',0),q.get('p',9))
if __name__=='__main__':
    from multiprocessing import Pool
    O,L=sys.argv[2:4]; NB=int(sys.argv[4]) if len(sys.argv)>4 else 4; done={json.loads(l)['id'] for l in open(O)} if os.path.exists(O) else set(); ids=[str(x) for x in pd.read_csv(L).source_id if str(x) not in done and os.path.exists(P+f'dl/xp/{x}.parquet')]; print(len(ids),'to do',flush=True)
    from functools import partial
    with Pool(3) as p, open(O,'a') as f:
        for o in p.imap_unordered(partial(one,NB=NB),[int(i) for i in ids]): f.write(json.dumps(o)+'\n'); f.flush(); print(line_(o),flush=True)
