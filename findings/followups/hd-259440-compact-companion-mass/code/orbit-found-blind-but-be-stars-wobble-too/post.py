"""Mass of the companion with all errors: shape and time of the orbit (published errors), K, parallax (+-.03 mas), mass of the Be star, noise of the passes. Own stretch-move walkers."""
from hd import *
from multiprocessing import Pool
ERR={'SALT+C12':(.08,9.4,10.1),'SALT+M18':(.24,4.0,19.9)}
def job(a):
    n,own,lo,hi,useK,seed=a;P,e0,T0,w0,K0,sK=SOL[n];se,sT,sw=ERR[n];d=ld(I,own);A=B5(d);S,C=np.sin(d['psi']),np.cos(d['psi']);g=np.random.default_rng(seed);q0=.4216-ZP
    # x: e T w cos(tilt) node M1 lnM2 parallax lnnoise
    def lp(x):
        e,T,w,ci,O,m1,lm,q,lj=x
        if not(0<=e<.95 and abs(ci)<1 and lo<m1<hi and np.log(.2)<lm<np.log(30) and -5.5<lj<-1.5 and q>.2):return -np.inf
        a=size(np.exp(lm),m1,P);v=d['s']**2+np.exp(2*lj);iw=v**-.5;E=kepler(2*np.pi*((d['t']-(T-J)/365.25)*365.25/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,co,so=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
        r=(d['y']-a*q*(S*((c*so+s*co*ci)*X+(-s*so+c*co*ci)*Y)+C*((c*co-s*so*ci)*X+(-s*co-c*so*ci)*Y)))*iw;B=A*iw[:,None];M=B.T@B;b=B.T@r;c2=r@r-b@np.linalg.solve(M,b)
        K=a*np.sqrt(1-ci*ci)/(P/365.25)/np.sqrt(1-e*e)*KM
        return -.5*(c2+np.log(v).sum()+((e-e0)/se)**2+((T-T0)/sT)**2+((w-np.radians(w0))/np.radians(sw))**2+((q-q0)/.03)**2+(((K-K0)/sK)**2 if useK else 0))
    W=60;x=np.array([g.normal(e0,.05,W).clip(.05,.9),g.normal(T0,sT,W),g.normal(np.radians(w0),.2,W),g.uniform(-.9,.9,W),g.uniform(0,6.28,W),g.uniform(lo,hi,W),g.uniform(np.log(.6),np.log(8),W),g.normal(q0,.02,W),g.uniform(-4,-3,W)]).T;L=np.array([lp(z) for z in x]);out=[]
    for k in range(4500):
        for h in(0,1):
            i=np.arange(h,W,2);o=x[1-h::2];z=((1+g.random(len(i)))**2/2);j=g.integers(0,len(o),len(i));y=o[j]+z[:,None]*(x[i]-o[j]);l=np.array([lp(v) for v in y]);ok=np.log(g.random(len(i)))<8*np.log(z)+l-L[i];x[i[ok]]=y[ok];L[i[ok]]=l[ok]
        if k>=1500 and k%10==0:out.append(x.copy())
    o=np.array(out);m=np.exp(o[...,6]);h=[np.median(m[:len(m)//2]),np.median(m[len(m)//2:])];o=o.reshape(-1,9);m=m.ravel();a=np.array([size(b,c,P) for b,c in zip(m,o[:,5])])*o[:,7]*1e3
    return a_(n,own,lo,hi,useK)+' mass %.2f (68%% %.2f to %.2f, 95%% %.2f to %.2f) halves %.2f %.2f | above 3: %.2f%%, below 1.1: %.0f%% | orbit %.0f (%.0f to %.0f) uas | e %.2f+-%.2f | tilt %.0f (%.0f to %.0f)'%(np.median(m),*np.percentile(m,[16,84,2.5,97.5]),*h,100*np.mean(m>3),100*np.mean(m<1.1),*np.percentile(a,[50,16,84]),o[:,0].mean(),o[:,0].std(),*np.degrees(np.arccos(np.percentile(o[:,3],[50,84,16])))),n+('s' if own else '')+f'{lo}{hi}{useK}',m[::7]
def a_(n,own,lo,hi,K):return '%-9s %s Be %g-%g %s'%(n,'strict' if own else 'Gaia  ',lo,hi,'with K   ' if K else 'without K')
if __name__=='__main__':
    T=[(n,o,lo,hi,K) for n in ERR for o,lo,hi,K in((0,13,19,1),(0,13,25,1),(0,13,19,0),(1,13,19,1))]
    with Pool(8) as p:R=p.map(job,[t+(k,) for k,t in enumerate(T)],chunksize=1)
    for r in R:print(r[0])
    import json
    for n,k in(('pts_c12.csv','SALT+C1213191'),('pts_m18.csv','SALT+M1813191')):
        m=next(r[2] for r in R if r[1]==k);h,b=np.histogram(m,np.arange(0,4.01,.1));csv.writer(open(n,'w')).writerows([('mass','share')]+[(round((x+y)/2,2),round(float(v)/len(m)*100,2)) for x,y,v in zip(b[:-1],b[1:],h)])
