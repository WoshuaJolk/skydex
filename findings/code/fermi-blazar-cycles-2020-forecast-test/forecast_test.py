"""Do the gamma-ray cycles published in 2020 forecast the later data?
Each published period is frozen. Phase and amplitude come from data before 1 November 2017 only.
Score r = correlation of that sine with the log flux after the cut.
Compared with (a) noise without a cycle, (b) the same noise plus a steady cycle of the fitted size.
Noise = damped random walk plus white scatter, fitted to the data before the cut. Runs are kept
only when their sine explains 0.8 to 1.2 times the share of the variance that the real one does.
usage: python3 forecast_test.py [half|full|drop]   (treatment of upper limits; default half)"""
import csv,os,sys
os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
H=os.path.dirname(os.path.abspath(__file__));CUT,YR,N=531187205,365.25*86400,30000
# periods of the sine fit in table 3 of the same paper (MCMC column; the value nearer to table 1 where two are given)
SINE={'GB6 J0043+3426':2.1,'PKS 0208-512':2.7,'MG1 J021114+1051':1.8,'TXS 0518+211':2.9,'OJ 014':4.6,'S4 1144+40':3.5,'PG 1246+586':2.2,'TXS 1452+516':2.2,'PG 1553+113':2.2,'PKS 2155-304':1.7,'PKS 2255-282':1.3,'TXS 0059+581':2.2,'PKS 0250-225':1.2,'PKS 0301-243':2.1,'PKS 0426-380':3.2,'PKS 0447-439':2.5,'PKS 0454-234':2.3,'S3 0458-02':1.8,'S5 0716+71':2.7,'S4 0814+42':2.8,'MG2 J130304+2434':2.1,'87GB 164812.2+524023':2.8,'TXS 1902+556':3.7,'PKS 2052-47':1.7}
UL=sys.argv[1] if len(sys.argv)>1 else 'half'
def data():
    d={}
    for r in csv.DictReader(open(os.path.join(H,'light_curves.csv'))):
        u=int(r['upper_limit'])
        if u and UL=='drop': continue
        d.setdefault(r['source'],[float(r['period_yr_2020']),[],[]]);q=d[r['source']]
        q[1].append(float(r['met_s']));q[2].append(np.log10(float(r['flux_ph_cm2_s'])*(.5 if u and UL=='half' else 1)))
    return {k:(p,np.array(t),np.array(y)) for k,(p,t,y) in d.items()}
def X(t,P):
    w=2*np.pi*t/(P*YR);return np.column_stack([np.sin(w),np.cos(w),np.ones_like(t)])
def cov(t,p): return p[0]*np.exp(-abs(t[:,None]-t)/YR/p[1])+(p[2]+1e-6)*np.eye(len(t))
def noise(t,y):
    y=y-y.mean();v=y.var()
    def f(q):
        L=np.linalg.cholesky(cov(t,np.exp(q)));z=np.linalg.solve(L,y);return .5*z@z+np.log(np.diag(L)).sum()
    b=[tuple(np.log([v*.02,v*10])),tuple(np.log([.03,5])),tuple(np.log([v*.01,v*3]))]
    return np.exp(min((minimize(f,np.log([v*.7,T,v*.3]),method='L-BFGS-B',bounds=b) for T in(.1,.5,2)),key=lambda r:r.fun).x)
def score(t,Y,P):
    a=t<CUT;M=X(t,P);c=np.linalg.pinv(M[a])@Y[a];R=Y[a]-M[a]@c
    r2=1-(R**2).sum(0)/((Y[a]-Y[a].mean(0))**2).sum(0);m=M[~a,:2]@c[:2];m=m-m.mean(0);q=Y[~a]-Y[~a].mean(0)
    return r2,(m*q).sum(0)/np.sqrt((m*m).sum(0)*(q*q).sum(0)),c
def run(z):
    k,(P,t,y),seed=z;g=np.random.default_rng(seed);a=t<CUT;r2,r,c=score(t,y[:,None],P);o=dict(name=k,P=P,r2=r2[0],r=r[0]);s=X(t,P)[:,:2]@c[:2,0]
    for kind in('none','steady','loose','wide','half'):
        L=np.linalg.cholesky(cov(t,noise(t[a],y[a] if kind=='none' else (y-s)[a])));Y=L@g.standard_normal((len(t),N))
        if kind=='steady': Y+=s[:,None]
        if kind=='loose':           # the real period differs from the published one by up to 0.15 yr
            amp=np.hypot(*c[:2,0]);Y+=amp*np.sin(2*np.pi*(t[:,None]/YR/(P+g.uniform(-.15,.15,N))+g.random(N)))
        if kind in('wide','half'):  # the real period lies anywhere between the two published ones, 0.15 yr added at both ends
            lo,hi=min(P,SINE[k])-.15,max(P,SINE[k])+.15;amp=np.hypot(*c[:2,0])*(.5 if kind=='half' else 1);Y+=amp*np.sin(2*np.pi*(t[:,None]/YR/g.uniform(lo,hi,N)+g.random(N)))
        s2,sr,_=score(t,Y,P);o[kind]=sr[(s2>.8*r2)&(s2<1.2*r2)]
    return o
if __name__=='__main__':
    D=data()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(run,[(k,v,i) for i,(k,v) in enumerate(D.items())]))
    print('upper limits:',UL)
    w=csv.writer(open(os.path.join(H,'scores.csv'),'w',newline='')) if UL=='half' else None
    if w: w.writerow('source,period_yr_2020,variance_explained_before_pct,r_observed,r_steady_median,r_steady_low5,p_no_cycle'.split(','))
    for o in sorted(R,key=lambda o:-o['r2']):
        q=[o['name'],o['P'],round(100*o['r2'],1),round(o['r'],3),round(np.median(o['steady']),3),round(np.quantile(o['steady'],.05),3),round(np.mean(o['none']>=o['r']),4)];print(*q,len(o['none']))
        if w: w.writerow(q)
    g=np.random.default_rng(1)
    for lab,s in(('all 24',R),('without PG 1553+113',[o for o in R if '1553' not in o['name']]),('only those with 700 or more no-cycle runs',[o for o in R if len(o['none'])>=700])):
        T={k:sum(g.choice(o[k],200000) for o in s) for k in('none','steady','loose')};x=sum(o['r'] for o in s)
        print(f"{lab} ({len(s)}): sum of r {x:.2f}; "+'; '.join(f"{k} {v.mean():.2f}+-{v.std():.2f}" for k,v in T.items())+f"; p(no cycle >= seen) {np.mean(T['none']>=x):.3f}; p(steady <= seen) {np.mean(T['steady']<=x):.6f}; p(loose period <= seen) {np.mean(T['loose']<=x):.6f}")
    # how many of the 24 could be steady cycles? m random sources steady, the rest without a cycle
    x=sum(o['r'] for o in R)
    for kind in('steady','loose'):
        for m in range(25):
            pick=np.argsort(g.random((60000,len(R))),1)<m
            T=sum(np.where(pick[:,i],g.choice(o[kind],60000),g.choice(o['none'],60000)) for i,o in enumerate(R))
            if np.mean(T<=x)<.05: print(f'{kind}: {m} or more of {len(R)} excluded at 95 percent (p {np.mean(T<=x):.3f})');break
    for kind in('wide','half'):
        T=sum(g.choice(o[kind],200000) for o in R);print(f"{kind}: {T.mean():.2f}+-{T.std():.2f}; p(<= seen) {np.mean(T<=x):.5f}; fewest runs kept {min(len(o[kind]) for o in R)}")
        for m in range(25):
            pick=np.argsort(g.random((60000,len(R))),1)<m
            T=sum(np.where(pick[:,i],g.choice(o[kind],60000),g.choice(o['none'],60000)) for i,o in enumerate(R))
            if np.mean(T<=x)<.05: print(f'{kind}: {m} or more of {len(R)} excluded at 95 percent (p {np.mean(T<=x):.3f})');break
    print('periods of tables 1-2 and 3 differ by over 0.15 yr:',', '.join(k for k in D if abs(D[k][0]-SINE[k])>.151))
    P,t,y=D['PG 1553+113'];a=t<CUT;c0=score(t,y[:,None],P)[2][:,0];G=np.arange(1.98,2.42,.002);F=[np.linalg.lstsq(X(t[~a],p),y[~a],rcond=None) for p in G]
    i=int(np.argmin([f[1][0] for f in F]));c=F[i][0];m=t[~a].mean()/YR;ph=lambda c,p:2*np.pi*m/p+np.arctan2(c[1],c[0])
    print(f"PG 1553+113 after the cut, free period: {G[i]:.2f} yr; size {np.hypot(*c[:2]):.3f} dex (before the cut {np.hypot(*c0[:2]):.3f}); ahead of the forecast by {((ph(c,G[i])-ph(c0,P))/2/np.pi+.5)%1-.5:.2f} cycle at mid-window")
