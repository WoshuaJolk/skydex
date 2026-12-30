# fake speeds at the real dates: (a) spots only, (b) spots and the entry's planet. How often does each noise model favour an orbit?
import sys,json,math,numpy as np, gp as G
from multiprocessing import Pool
def one(a):
    seed,planet,gpgen=a; g=np.random.default_rng(seed); S,t,v,e,b=G.rows('entry',False); S=dict(S,tv=t); n=len(S['t'])+2+len(t); O=np.column_stack([np.ones(len(t)),b])
    H=np.array([math.log(12.9),math.log(14),math.log(2),9.43]); W=G.white(math.log(10.)); y=np.linalg.cholesky(G.cov(t,e,H))@g.normal(size=len(t))
    if planet=='planet': y=y+VR[-1]
    if planet=='line': y=y+LINE
    if planet=='real': y=v
    if planet=='loud': y=1.5*y
    r=[]
    for h in(W,H):
        C=G.cov(t,e,h); L=np.linalg.inv(np.linalg.cholesky(C)); Q,_=np.linalg.qr(L@O); z=(L@(y[None]-VR).T); z=z-Q@(Q.T@z); l=-.5*(z**2).sum(0); B=-2*(L12+l).max()+7*math.log(n); 
        P,_=np.linalg.qr(L@G.poly(t,b,1)); k=L@y; k=k-P@(P.T@k); r.append(-2*(A2-.5*(k**2).sum())+5*math.log(n)-B)
    return r
if __name__=='__main__':
    dr=np.vstack([G.pd.read_csv('zen/HD200143/data/posterior_%s.csv'%n,header=None).apply(G.pd.to_numeric,errors='coerce').dropna().values[:,:11] for n in('norv','all')]); dr=np.vstack([dr[::2],G.SEED[0]])
    S,t,v,e,b=G.rows('entry',False)
    with Pool(8) as p: A2=G.F.ast(G.S0,2); L12=np.array(p.map(G.g1,list(dr),chunksize=20))
    H=np.array([math.log(12.9),math.log(14),math.log(2),9.43]); X=G.poly(t,b,1); LINE=X[:,1]*G.ll(v,X,G.cov(t,e,H))[1][1]; print('trend used for the test: %.2f m/s per year'%(np.polyfit(t,LINE,1)[0]*365.25))
    VR=np.array([G.F.signal(q[:7],dict(S,tv=t))[2] for q in dr]); vr=VR
    with Pool(8) as p:
        LN=1
        r=p.map(one,[(0,'real',True)])[0]; print('REAL speeds through the same short cut: simple noise %.1f, spot noise %.1f'%tuple(r))
        for nm in('no','line','loud','planet'):
            R=np.array(p.map(one,[(s,nm,True) for s in range(3000)],chunksize=50)); print('%-7s simple noise: median %.1f, as high as real %.2f%% | spot noise: median %.1f, as high as real %.2f%%'%(nm,np.median(R[:,0]),100*(R[:,0]>=r[0]).mean(),np.median(R[:,1]),100*(R[:,1]>=r[1]).mean()))
