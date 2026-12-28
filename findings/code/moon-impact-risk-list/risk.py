from mh import *
MU={4:4902.800118,5:398600.435507}; RAD={4:RM,5:RE}
phi=lambda z: np.exp(-z*z/2)/np.sqrt(2*np.pi)
def reff(b,v): return RAD[b]*np.sqrt(1+2*MU[b]/RAD[b]/np.maximum(v,.3)**2)
def segments(r,z,b,cut):
    m=r[r['body']==b]; m=m[np.lexsort((m['t'],m['clone']))]; by={}
    for x in m: by.setdefault(int(x['clone']),[]).append((x['t'],x['r'],x['v']))
    out=[]
    for i in range(len(z)-1):
        if i not in by or i+1 not in by: continue
        for tp,rp,vp in by[i]:
            c=[q for q in by[i+1] if abs(q[0]-tp)<40]
            if not c: continue
            q=min(c,key=lambda q:abs(q[0]-tp)*1e5+np.linalg.norm(q[1]-rp)*.02); d=q[1]-rp; L=np.linalg.norm(d)
            if L<1e-6: continue
            u=np.clip(-(rp@d)/(L*L),0,1); h=z[i+1]-z[i]; v=np.linalg.norm(vp)/86400; dens=phi(z[i]+u*h)*h/L
            if dens*2*reff(b,v)<cut: continue
            out.append((z[i]+u*h,np.linalg.norm(rp+u*d),L/h,tp+u*(q[0]-tp),v,dens,z[i],z[i+1]))
    return out
def par2state(o,X):
    A=np.tile(o.A,(len(X),1))
    for q in (0,1,2):
        if o.iA[q] is not None: A[:,q]=X[:,o.iA[q]]
    return el2state(X[:,:6],o.t0),A
def pas(o,Z,b,t,w=30):
    """closest pass of the target nearest in time to t, for points Z in unit-Gaussian space"""
    s,A=par2state(o,o.x0+Z@o.B.T); r=run(s,o.t0,A,tstart=t-w,t1=t+w,nth=1,thr=0.15*AU); r=r[r['body']==b]; F=np.full((len(Z),3),np.nan); V=F.copy(); T=np.full(len(Z),np.nan)
    for i in range(len(Z)):
        q=r[r['clone']==i]
        if len(q): k=np.argmin(np.abs(q['t']-t)+q['dmin']/2e6); F[i]=q['r'][k]; V[i]=q['v'][k]; T[i]=q['t'][k]
    return F,V,T
def home(o,b,g):
    """find the most probable strike line: returns centre c along unit vector e1, sensitivities, miss distance"""
    K=o.B.shape[1]; zc=np.zeros(K); zc[0]=g[0]; h=np.full(K,1e-2); h[0]=max(2e4/g[2],1e-10); t=g[3]
    for it in range(7):
        for rep in range(3):
            Z=np.vstack([zc]+[zc+sg*h[j]*np.eye(K)[j] for sg in (1,-1) for j in range(K)]); F,V,T=pas(o,Z,b,t)
            if not np.isfinite(F).all():
                h/=20; continue
            J=((F[1:K+1]-F[K+1:])/(2*h[:,None])).T; mv=np.linalg.norm(J,axis=0)*h; bad=mv>1e5
            if not bad.any(): break
            h=np.where(bad,h*3e4/np.maximum(mv,1),h)
        else: return None
        if not np.isfinite(F).all(): return None
        t=T[0]; U,S,Vt=np.linalg.svd(J,full_matrices=False); e=Vt[0]; c=e@zc-(U[:,0]@F[0])/S[0]; zn=c*e; step=np.linalg.norm(J@(zn-zc)); v=np.linalg.norm(V[0])/86400
        if abs(c)>6: return None
        if it>=1 and step<2e6 and abs(U[:,1]@F[0])>8*S[1]+12*RAD[b]+.15*step: return None
        conv=abs(U[:,0]@F[0])<RAD[b]*.5 and np.linalg.norm(zn-zc-(e@(zn-zc))*e)<.3
        zc=zn if step<3e6 or it>2 else zc+(zn-zc)*3e6/step
        h=np.clip(5e4/np.maximum(np.linalg.norm(J,axis=0),1e-9),1e-11,.7)
        if conv: return dict(c=c,e=e,s1=S[0],s2=S[1],miss=abs(U[:,1]@F[0]),d0=np.linalg.norm(F[0]),t=t,v=v,Vt=Vt)
    return None
def strike(o,b,q,rng,N=3000,wide=1.):
    """probability for one strike line by sampling all orbit uncertainties; last LEAD days are flown in full"""
    K=o.B.shape[1]; R=reff(b,q['v']); lead=12. if q['v']>2 else 45.; e=q['e']; Q=np.linalg.qr(np.c_[e,np.eye(K)])[0][:,:K]; Q[:,0]=e; h1=max(3*R/q['s1'],1e-11); hs=np.r_[h1,np.full(K-1,1.5)]
    zc=q['c']*e; Z=np.vstack([zc]+[zc+sg*hs[j]*Q[:,j] for sg in (1,-1) for j in range(K)]); s,A=par2state(o,o.x0+Z@o.B.T); T=q['t']-lead
    f=goto(s,o.t0,A,T)
    if not np.isfinite(f).all(): return None
    p,n=f[1:K+1],f[K+1:]; L=(p-n)/2; W=(p+n)/2-f[0]; hw=wide*8*R/q['s1']; a=rng.uniform(-hw,hw,N); y=rng.standard_normal((N,K-1)); u=np.c_[a,y]/hs
    r=run(f[0]+u@L+(u*u)@W,T,A[0],tstart=T+.5,t1=q['t']+lead,nth=1,thr=1.5e6,cap=N*14); h=r[(r['body']==b)&(r['dmin']<RAD[b])]; w=phi(q['c']+a[h['clone']])*2*hw; P=w.sum()/N
    edge=np.mean(np.abs(a[h['clone']])>.85*hw) if len(h) else 0
    return dict(P=float(P),err=float(np.sqrt(max((w**2).sum()/N-P*P,0)/N)),hits=len(h),edge=float(edge),t=float(np.median(h['t'])) if len(h) else q['t'],v=float(np.median(np.linalg.norm(h['v'],axis=1))/86400) if len(h) else q['v'],hw=hw)
def analyse(o,b=4,n=400,t1=jd(2101),cut=3e-7,pmin=1e-7,rng=None,N=3000):
    rng=rng or np.random.default_rng(1); o.split(jd(2065)); keep=[k for k in range(o.res.shape[1]) if np.abs(o.res[:,k]).max()>0]; o.B=np.c_[o.dir,o.res[:,keep]]
    z=np.linspace(-4.2,4.2,n); s,A=o.states(z); r=run(s,o.t0,A,t1=t1,nth=1); seg=sorted(segments(r,z,b,cut),key=lambda g:g[1]); done=[]; res=[]; tried={}
    for g in seg:
        if g[1]>8e5+0.15*(g[7]-g[6])*g[2]: continue
        k=round(g[3]/20)
        if any(abs(d['t']-g[3])<25 and abs(d['c']-g[0])*g[2]<3e5 for d in done) or tried.get(k,0)>=4: continue
        tried[k]=tried.get(k,0)+1; q=home(o,b,g)
        if q is None or any(abs(d['t']-q['t'])<25 and abs(d['c']-q['c'])<(d['hw'] if 'hw' in d else 0)+4*reff(b,q['v'])/q['s1'] for d in done): continue
        R=reff(b,q['v']); done.append(q); q['hw']=8*R/q['s1']
        est=phi(q['c'])*2*R/q['s1']*min(1,R/(q['s2']+1))*np.exp(-.5*(max(q['miss']-R,0)/(q['s2']+R/3))**2)
        if est<pmin/20: continue
        x=strike(o,b,q,rng,N)
        if x and x['edge']>.02: x=strike(o,b,q,rng,N*3,wide=4.)
        if x and x['hits'] and x['P']*3>pmin:
            if x['hits']<150: 
                x2=strike(o,b,q,rng,N*6); x=x2 or x
            res.append(dict(des=o.des,**x,c=float(q['c']),s1=float(q['s1']),s2=float(q['s2']),miss=float(q['miss'])))
    return res
def bydate(res,gap=25):
    out=[]
    for r in sorted(res,key=lambda r:r['t']):
        if out and r['t']-out[-1]['t']<gap: o=out[-1]; o['err']=float(np.hypot(o['err'],r['err'])); o['P']+=r['P']; o['hits']+=r['hits']
        else: out.append(dict(r))
    return out
