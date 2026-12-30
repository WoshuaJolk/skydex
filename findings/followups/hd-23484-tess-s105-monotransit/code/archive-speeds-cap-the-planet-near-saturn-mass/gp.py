# same test with noise that stays similar for days to weeks (spots, calibration): size and length fitted for each instrument. planted planets, wrong transit times, eccentric orbits
import sys,json,numpy as np, lim as L
from scipy.optimize import minimize
from multiprocessing import Pool
al=np.load('allowed.npy'); Pg=al[:,0]; OK=(al[:,1]>0)&(Pg>67)
def setup(names):
    t,v,s,G=L.prep(names); e=np.concatenate([L.D[n][2] for n in names]); g=np.concatenate([[i]*len(L.D[n][0]) for i,n in enumerate(names)]); C=np.zeros((len(t),)*2); par={}
    for i,n in enumerate(names):
        m=np.where(g==i)[0]; X=G[m][:,G[m].any(0)]; d=abs(t[m][:,None]-t[m][None])
        def cov(p): a,l,j=np.exp(p); return a*a*np.exp(-d/l)+np.diag(e[m]**2+j*j)
        def nl(p):
            if not(-1<p[0]<4 and np.log(2)<p[1]<np.log(80) and -1<p[2]<4): return 1e9
            K=np.linalg.inv(cov(p)); A=X.T@K@X; b=np.linalg.solve(A,X.T@K@v[m]); r=v[m]-X@b; return .5*(r@K@r-np.linalg.slogdet(K)[1]+np.linalg.slogdet(A)[1])
        q=min((minimize(nl,p0,method='Nelder-Mead') for p0 in([2.5,2.5,2.],[2.,3.5,2.7],[2.8,1.5,1.])),key=lambda r:r.fun); par[n]=np.exp(q.x); C[np.ix_(m,m)]=cov(q.x)
    U=np.linalg.inv(np.linalg.cholesky(C)); A=U@G; pr=np.zeros((0,G.shape[1]))
    if 'CORALIE' in names: j=names.index('CORALIE')+0; pr=np.zeros((3,G.shape[1])); pr[:,j:j+3]=(np.eye(3)-1/3)/6.5
    AA=np.vstack([A,pr]); Q=np.linalg.qr(AA)[0]; return dict(t=t,v=v,U=U,Q=Q,n=len(pr),par=par)
def proj(S,X): Y=np.hstack([X@S['U'].T,np.zeros((len(X),S['n']))]); return Y-(Y@S['Q'])@S['Q'].T
def shape(t,P,T0,e=0,w=np.pi/2):
    if e==0: return -np.sin(2*np.pi*(t[None]-T0)/P[:,None])
    f0=np.pi/2-w; E0=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f0/2)); M=E0-e*np.sin(E0)+2*np.pi*(t[None]-T0)/P[:,None]; E=M+e*np.sin(M)
    for _ in range(25): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(f+w)+e*np.cos(w)
def scan(S,P,T0=L.T0,v=None,e=0,w=np.pi/2):
    r=proj(S,(S['v'] if v is None else v)[None])[0]; K=np.zeros(len(P)); E=K.copy()
    for i in range(0,len(P),2000): x=proj(S,shape(S['t'],P[i:i+2000],T0,e,w)); n=(x*x).sum(1); K[i:i+2000]=x@r/n; E[i:i+2000]=n**-.5
    return K,E
W=[(67,118),(145,175),(175,300),(300,600),(600,1000)]
def rnd(k):   # wrong transit time: anywhere more than 10 d away from the real one within +-1 period
    h=np.random.default_rng(k); T=L.T0-h.uniform(10,160); m=(Pg>=145)&(Pg<175)&OK; K,E=scan(S,Pg[m],T); z=K/E; m2=(Pg>=67)&(Pg<300)&OK; K2,E2=scan(S,Pg[m2],T); return z.max(),(K2/E2).max()
def noise(k):
    h=np.random.default_rng(1000+k); Ci=np.linalg.inv(S['U']); v=Ci@h.normal(0,1,len(S['t'])); m=(Pg>=145)&(Pg<175)&OK; K,E=scan(S,Pg[m],v=v); return (K/E).max()
if __name__=='__main__':
    for names in(['CORALIE'],['FEROS'],['CORALIE','FEROS']):
        S=setup(names); print(names,' noise (size, days, white):',{k:x.round(1).tolist() for k,x in S['par'].items()}); K,E=scan(S,Pg); U=np.maximum(K,0)+3*E
        if len(names)==2: np.savetxt('limit.csv',np.c_[Pg,OK,K,E,L.mj(U,Pg)][::1],fmt='%.3f',delimiter=',')
        for lo,hi in W: m=OK&(Pg>=lo)&(Pg<hi); b=np.argmax(np.where(m,K/E,-9)); f=lambda x:(L.mj(U,Pg)[m]<x).mean()*100; print('  P %d-%d: error %.1f, 3 sigma limit median %.1f worst %.1f m/s; mass median %.2f worst %.2f MJ; best %.1f +- %.1f at %.1f d; share of periods with limit below 0.3 MJ %.0f%%, 0.6 MJ %.0f%%'%(lo,hi,np.median(E[m]),np.median(U[m]),U[m].max(),np.median(L.mj(U,Pg)[m]),L.mj(U,Pg)[m].max(),K[b],E[b],Pg[b],f(.3),f(.6)))
    with Pool(8) as p: Z=np.array(p.map(rnd,range(400))); N=np.array(p.map(noise,range(400)))
    m=(Pg>=145)&(Pg<175)&OK; z=(K/E)[m].max(); m2=(Pg>=67)&(Pg<300)&OK; z2=(K/E)[m2].max(); print('145-175 d: best signal %.1f sigma; wrong transit times as good: %d of 400; pure noise: %d of 400. 67-300 d: %.1f sigma, wrong times %d of 400'%(z,(Z[:,0]>=z).sum(),(N>=z).sum(),z2,(Z[:,1]>=z2).sum()))
    # planted planets
    h=np.random.default_rng(5); ch=np.flatnonzero((Pg>=145)&(Pg<175)&OK)
    for M in(.15,.3,.6):
        g=[]; 
        for i in h.choice(ch,200): P=Pg[i:i+1]; k0=M/L.mj(1.,P[0]); k_,e_=scan(S,P,v=S['v']+k0*shape(S['t'],P,L.T0)[0]); g.append((k_[0]/k0,(np.maximum(k_[0],0)+3*e_[0])>k0,k_[0]/e_[0]>3))
        g=np.array(g); print('planted %.2f MJ: recovered size %.2f +- %.2f, would be allowed by our limit %.0f%%, seen above 3 sigma %.0f%%'%(M,g[:,0].mean(),g[:,0].std(),100*g[:,1].mean(),100*g[:,2].mean()))
    for e in(.2,.4,.6):
        o=[]; Pq=Pg[OK&(Pg<300)][::5]
        for w in np.arange(0,2*np.pi,np.pi/6): k_,e_=scan(S,Pq,e=e,w=w); o.append(L.mj(np.maximum(k_,0)+3*e_,Pq)*np.sqrt(1-e*e))
        o=np.array(o); print('eccentricity %.1f: 3 sigma mass limit, median %.2f, 95%% of periods and angles below %.2f, worst %.2f MJ'%(e,np.median(o),np.percentile(o,95),o.max()))
