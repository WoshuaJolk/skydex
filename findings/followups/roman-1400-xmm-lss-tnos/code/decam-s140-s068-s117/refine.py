"""Joint fit of Roman positions and DECam map likelihood; Metropolis chain for the forecast error."""
import sys; from search import *
def rebuild(i): return pickle.load(open(f'pack_{i}.pkl','rb'))
@nb.njit(cache=True)
def like(P,buf,meta,s,PX):
    u=0.;w=0.
    for k in range(len(meta)):
        j=meta[k,0]; x=P[2*j]/PX-meta[k,1]; y=P[2*j+1]/PX-meta[k,2]; a=int(np.floor(x)); b=int(np.floor(y))
        if a>=0 and b>=0 and a+1<meta[k,3] and b+1<meta[k,4]:
            o=meta[k,5]; n=meta[k,3]; c=(buf[o+b*n+a],buf[o+b*n+a+1],buf[o+(b+1)*n+a],buf[o+(b+1)*n+a+1])
            if c[0]!=0 and c[1]!=0 and c[2]!=0 and c[3]!=0:
                fx=x-a;fy=y-b; u+=s[k]*((c[0]*(1-fx)+c[1]*fx)*(1-fy)+(c[2]*(1-fx)+c[3]*fx)*fy); w+=s[k]**2
    return u,w
def fit(i,top,r=0,n=6000,seed=1):
    o=objs([i])[i]; T,buf,meta,s,info=rebuild(i); td=utc2tdb(T); ob=obs_ctio(T); z=np.load(top); g,gd=z['Q'][r]
    F=pickle.load(open(f'fam_{i}.pkl','rb')); K=Track(o,F,T); p0=o.fit4(g,gd)[0]; tgt=((K.poly(z['Q'][r])@K.K)[0]+z['off'][r]@K.D).reshape(-1,2)
    W=1/np.r_[o.err,o.err]; y=o.obsxy.T.ravel()
    fr=lambda p:o.proj(o.sky(p,o.t,o.ob)[0]).T.ravel(); fd=lambda p:o.proj(o.sky(p,td,ob)[0])
    st=np.array([.01,.01,.01,.01,1e-7,1e-6])
    for _ in range(3):  # start: match the found track and Roman together
        A=np.stack([np.r_[(fr(p0+st*np.eye(6)[k])-fr(p0))*W,(fd(p0+st*np.eye(6)[k])-fd(p0)).ravel()/.2/np.sqrt(len(T))*3] for k in range(6)],1); b=np.r_[(y-fr(p0))*W,(tgt-fd(p0)).ravel()/.2/np.sqrt(len(T))*3]; q,*_=np.linalg.lstsq(A,b,rcond=None); p0=p0+q*st
    # linear model from here
    R0=fr(p0); D0=fd(p0).ravel(); JR=np.stack([fr(p0+st*np.eye(6)[k])-R0 for k in range(6)],1); JD=np.stack([(fd(p0+st*np.eye(6)[k]).ravel()-D0) for k in range(6)],1)
    def L(q):
        u,w=like(D0+JD@q,buf,meta,s,PX); r=(y-R0-JR@q)*W; return .5*max(u,0)**2/max(w,1e-9)-.5*r@r,u/max(w,1e-9)**.5,r@r
    H=(JR*W[:,None]).T@(JR*W[:,None])+JD.T@JD/len(T)*200/.45**2; C=np.linalg.cholesky(np.linalg.inv(H)); rng=np.random.default_rng(seed); x=np.zeros(6); l=L(x); best=(l,x); ch=[]; ac=0
    for k in range(n*5):
        xn=x+C@rng.standard_normal(6)*.8; ln=L(xn)
        if np.log(rng.random())<ln[0]-l[0]: x,l=xn,ln; ac+=1
        if l[0]>best[0][0]: best=(l,x)
        if k>n and k%20==0: ch.append(x)
    ch=p0+np.array(ch)*st; pb=p0+best[1]*st
    e=np.array([o.elems(p) for p in ch[::4]]); print(i,'score',round(best[0][1],2),'Roman chi2',round(best[0][2],1),'dof',2*len(o.t)-6,'accept',round(ac/n/5,2)); print('  a,e,inc,r',np.round(o.elems(pb),3),'+-',e.std(0).round(3),'q',round(pb.size and o.elems(pb)[0]*(1-o.elems(pb)[1]),2)); 
    pickle.dump((pb,ch),open(f'orbit_{i}.pkl','wb'))
    for d in (60130,60300,60520,60620,60680):
        t=np.array([d+.2]); q=np.array([o.proj(o.sky(p,utc2tdb(t),obs_ctio(t))[0])[0] for p in ch[::8]]); print('   forecast mjd',d,'1sig axes"',np.sqrt(np.linalg.eigvalsh(np.cov(q.T))).round(2))
if __name__=='__main__': fit(sys.argv[1],sys.argv[2])
