import numpy as np,multiprocessing as mp,sys,time
C=299792.458
WB=3600+0.8*np.arange(2751);WR=5760+0.8*np.arange(2326);WZ=7520+0.8*np.arange(2881)
W=3600+0.8*np.arange(7781); iR=int(round((5760-3600)/.8)); iZ=int(round((7520-3600)/.8))
F=np.load('data/flux.npy',mmap_mode='r');IV=np.load('data/ivar.npy',mmap_mode='r')
def spec(r):
    f=np.zeros(7781);v=np.zeros(7781);a=F[r].astype(float);b=IV[r].astype(float); b[~np.isfinite(a)|(b<0)]=0;a[b==0]=0
    for o,s,n in((0,0,2751),(iR,2751,2326),(iZ,5077,2881)): f[o:o+n]+=a[s:s+n]*b[s:s+n]; v[o:o+n]+=b[s:s+n]
    return np.divide(f,v,out=np.zeros(7781),where=v>0),v
def gau(w,l0,sig): return np.exp(-.5*((w-l0)/sig)**2)/(sig*2.5066283)
FW=np.array([1500,2000,2800,4000,5600,8000,12000.]);SH=np.array([-1500,-750,0,750,1500.])
LINES={'Hb':(4862.7,(4600,5140),[(4862.7,350),(4960.3,500),(5008.2,700)]),'Ha':(6564.6,(6270,6860),[(6564.6,350),(6549.9,250),(6585.3,300),(6718.3,300),(6732.7,300),(6302,300),(6365.5,250)])}
def lsq(A,y,v):
    AW=A*v[:,None]; M=AW.T@A; 
    try: Ci=np.linalg.inv(M)
    except np.linalg.LinAlgError: return None
    p=Ci@(AW.T@y); return p,Ci,float((v*(y-A@p)**2).sum())
def oiii(f,v,z):
    w=W/(1+z); m=(w>4980)&(w<5035)&(v>0)
    if m.sum()<40: return 0,0,200.
    best=None
    for s in(90,130,180,250,350):
        sg=5008.24*s/C; A=np.c_[gau(w[m],5008.24,sg),np.ones(m.sum()),w[m]-5008]; r=lsq(A,f[m],v[m])
        if r and(best is None or r[2]<best[2]): best=(r[0][0],np.sqrt(r[1][0,0]),r[2],s)
    return (best[0],best[1],best[3]) if best else(0,0,200.)
def diff(f1,v1,f2,v2,k,line,z):
    l0,(a,b),mk=LINES[line]; w=W/(1+z); m=(w>a)&(w<b)&(v1>0)&(v2>0)
    if m.sum()<0.85*(b-a)*(1+z)/.8: return None
    for c,h in mk: m&=abs(w-c)*C/c>h
    x=w[m]; d=f2[m]*k-f1[m]; v=1/(k*k/v2[m]+1/v1[m]); best=None
    for it in range(2):
        for fw in FW:
            for s in SH:
                A=np.c_[gau(x,l0*(1+s/C),l0*fw/2.3548/C),np.ones(len(x)),(x-l0)/100]; r=lsq(A,d,v)
                if r and(best is None or r[2]<best[4]): best=(r[0][0],np.sqrt(r[1][0,0]),fw,s,r[2],A@r[0])
        if best is None: return None
        if it==0:
            g=(d-best[5])**2*v<25*max(1,best[4]/len(x)); x,d,v=x[g],d[g],v[g]; best=None
    # correlated scatter: compare rebinned (10 A) residual variance with expectation
    res=(d-best[5]); n=len(x)//20*20; B=(res[:n]*v[:n]).reshape(-1,20).sum(1)/np.sqrt(v[:n].reshape(-1,20).sum(1)); infl=max(1,1.0*np.sqrt(np.mean(B**2)),np.sqrt(best[4]/len(x)))
    return best[0],best[1]*infl,best[2],best[3],infl
def epoch(f,v,line,z,ns):
    l0,(a,b),mk=LINES[line]; w=W/(1+z); m=(w>a)&(w<b)&(v>0); 
    if m.sum()<100: return None
    x=w[m];y=f[m];u=v[m];best=None; N=[gau(x,c,c*ns/C) for c,_ in mk]; t=(x-l0)/100
    for fw in FW:
        for s in SH[1:4]:
            A=np.c_[gau(x,l0*(1+s/C),l0*fw/2.3548/C),np.ones(len(x)),t,t*t,np.array(N).T]; r=lsq(A,y,u)
            if r and(best is None or r[2]<best[4]): best=(r[0][0],np.sqrt(r[1][0,0]),fw,s,r[2],r[0][1])
    if best is None: return None
    infl=max(1,np.sqrt(best[4]/len(x))); return best[0],best[1]*infl,best[2],best[5]
def pair(r1,r2,z,mod=None):
    f1,v1=spec(r1);f2,v2=spec(r2)
    if mod: f1,f2=mod(f1,f2,z)
    o1,e1,s1=oiii(f1,v1,z);o2,e2,s2=oiii(f2,v2,z); sc=o1>10*e1>0 and o2>10*e2>0
    k=o1/o2 if sc else 1.; out=[k if sc else np.nan,np.hypot(e1/o1,e2/o2) if sc else .15]
    for L in LINES:
        d=diff(f1,v1,f2,v2,k,L,z)
        if d is None: out+=[np.nan]*13; continue
        p=epoch(f1,v1,L,z,s1);q=epoch(f2,v2,L,z,s2)
        if p is None or q is None: out+=[np.nan]*13; continue
        out+=[*d,p[0],p[1],p[2],q[0]*k,q[1]*k,q[2],p[3],q[3]*k]
    return out
COL=['k','ke']+[f'{L}_{c}' for L in LINES for c in('d','de','dfw','dsh','infl','b1','e1','fw1','b2','e2','fw2','c1','c2')]
def job(t): return pair(*t)
def cut(t,L,ke_floor=.10):
    b1,b2,e1,e2=t[L+'_b1'],t[L+'_b2'],t[L+'_e1'],t[L+'_e2']; hi=np.fmax(b1,b2);lo=np.fmin(b1,b2);eh=np.where(b1>b2,e1,e2);el=np.where(b1>b2,e2,e1)
    d=abs(t[L+'_d']); ke=np.where(np.isfinite(t['k']),np.hypot(ke_floor,t['ke']),.15)
    same=np.sign(t[L+'_d'])==np.sign(b2-b1)
    lo0=np.fmax(lo,0)
    return same&(d>6*t[L+'_de'])&(d>3*ke*np.fmax(lo0,0))&(hi>1.5*lo0)&(hi-1.3*lo0>2*np.hypot(eh,1.3*el)),hi/np.fmax(lo,np.fmax(el,1e-9))
if __name__=='__main__':
    O=np.load('data/obs.npy',mmap_mode='r'); s=np.load('data/sel.npz'); P=np.load('data/pairs.npz'); ob=s['obs']
    m=np.isin(P['i'],ob)&np.isin(P['j'],ob)&(P['dz']<.003)&((P['dt']>=90)|(P['dt']<30)); i=np.searchsorted(ob,P['i'][m]);j=np.searchsorted(ob,P['j'][m]);dt=P['dt'][m]
    a=np.array(O[ob]); z=np.where(a['DELTACHI2'][i]>a['DELTACHI2'][j],a['Z'][i],a['Z'][j])
    if len(sys.argv)>1: q=np.random.default_rng(0).choice(len(i),int(sys.argv[1]),False); i,j,dt,z=i[q],j[q],dt[q],z[q]
    t0=time.time()
    with mp.Pool(4) as p: R=np.array(p.map(job,list(zip(i,j,z)),chunksize=50),float)
    T=np.rec.fromarrays([i,j,dt,z,s['lab'][i]]+list(R.T),names=['i','j','dt','z','lab']+COL); np.save('data/meas.npy' if len(sys.argv)<2 else 'data/mtest.npy',T)
    print(len(T),round(time.time()-t0,1))
    for lo,hi in((0,30),(90,180),(180,365),(365,600)):
        g=(T['dt']>=lo)&(T['dt']<hi); cb,rb=cut(T,'Hb');ca,ra=cut(T,'Ha'); c=(ca|cb)&g
        print(lo,hi,'pairs',g.sum(),'meas Hb',np.isfinite(T['Hb_d'][g]).sum(),'Ha',np.isfinite(T['Ha_d'][g]).sum(),'pass Hb',(cb&g).sum(),'Ha',(ca&g).sum(),'objs',len(np.unique(T['lab'][c])),'of',len(np.unique(T['lab'][g])),'scaled pass',(c&np.isfinite(T['k'])).sum())
