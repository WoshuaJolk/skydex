# ranges of the joint orbit (walkers), direction test, forecast, residuals
import numpy as np, joint as J, fitrv as F, orbit as O
from multiprocessing import Pool
from scipy.optimize import least_squares
MS,eMS=.73,.04
def full(q):   # q[:7] orbit, q[7] ratio, q[8] turn between the sky and the speed argument
    m=J.model(np.r_[q[:8]]); 
    if len(q)>8 and q[8]!=0:
        q2=np.array(q[:8]); q2[3]+=q[8]; g=J.model(q2); return g[0],m[1],m
    return m[0],m[1],m
def lp(q):
    if not(0<=q[1]<.9 and .005<q[6]<2 and .05<q[7]<8 and abs(q[8])<=np.pi and np.log(3)<q[0]<np.log(6)): return -1e99
    a,b,_=full(q); return -.5*((a**2).sum()+(b**2).sum())+np.log(abs(np.sin(q[5]))+1e-9)
def chain(a):
    seed,N,tied=a; g=np.random.default_rng(seed); n=9; W=30; b=np.load('best.npy')[1 if tied else 0]; sc=np.array([.004,.03,.03,.2,.2,.1,.01,.05,.1]); act=np.arange(7) if tied else np.arange(9)
    x=np.array([np.r_[b,0.]+g.normal(0,1,n)*sc*np.isin(np.arange(n),act) for _ in range(W)]); 
    if tied: x[:,7]=1.
    x[:,1]=abs(x[:,1]); l=np.array([lp(q) for q in x]); out=[]
    for k in range(N):
        for i in range(W):
            K=g.choice([z for z in range(W) if z!=i],2,replace=False)
            if g.random()<.5: z=(1+g.random())**2/2; y=x[K[0]]+z*(x[i]-x[K[0]]); c=(len(act)-1)*np.log(z)
            else: y=x[i]+(1. if g.random()<.1 else 2.38/np.sqrt(2*len(act)))*(x[K[0]]-x[K[1]])+0; y[act]+=g.normal(0,1e-5,len(act)); c=0
            m=lp(y)
            if np.log(g.random())<m-l[i]+c: x[i],l[i]=y,m
        if k>N//3 and k%6==0: out.append(np.c_[x,l])
    return np.concatenate(out)
def der(q):
    a,b,m=full(q); P,e,K,plx=np.exp(q[0]),q[1],m[2],m[3]; si=abs(np.sin(q[5])); M=MS; mp=1.
    for _ in range(8): mp=K/28.4329*np.sqrt(1-e*e)/si*((M+mp/1047.6))**(2/3)*P**(1/3)
    return P,e,np.degrees(np.arccos(abs(np.cos(q[5])))),K,mp,(M*P*P)**(1/3),(b**2).sum()
def rvp(q,t):
    P,e=np.exp(q[0]),q[1]; E=O.kepler(2*np.pi*(((t-q[2]*P)/P)%1),e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+q[3])+e*np.cos(q[3])
if __name__=='__main__':
    with Pool(8) as p: R=p.map(chain,[(s,1500,s<4) for s in range(8)],chunksize=1)
    T,G=np.concatenate(R[:4]),np.concatenate(R[4:]); print('chains, median P and tilt:',[(round(float(np.exp(np.median(c[:,0]))),3),round(float(np.median([der(q)[2] for q in c[::20]])),0)) for c in R])
    D=np.array([der(q) for q in T[::7]]); 
    for n,v in zip('period ecc tilt K mass_MJ a_au'.split(),D.T): print('tied %-8s'%n,np.percentile(v,[2.5,16,50,84,97.5]).round(3))
    print('free size ratio',np.percentile(G[:,7],[2.5,16,50,84,97.5]).round(2)); print('turn sky against speeds (deg)',np.degrees(np.percentile(G[:,8],[2.5,16,50,84,97.5])).round(0))
    for turn in (0,45,90,135,180,-45,-90,-135):
        b=np.load('best.npy')[1]; best=9e9
        for i in range(8):
            z=least_squares(lambda y:np.concatenate(full(np.r_[y,1.,np.radians(turn)])[:2]),np.r_[b[:4],np.random.default_rng(i).uniform(0,6.28),np.random.default_rng(i+9).uniform(.3,2.8),b[6]],x_scale=[.03,.1,.1,.3,.3,.3,.05],max_nfev=60); best=min(best,2*z.cost)
        print('turned by %4d deg: chi2 %.1f'%(turn,best))
    b=T[np.argmax(T[:,-1])][:9]; m=full(b)[2]; print('residuals m/s',[(round(t+2017.5,2),round(-(-r)*s,1)) for t,r,s in zip(F.t,m[1],F.e)])
    tt=np.array([2026.67,2027.0,2027.5,2028.0,2028.5,2029.0])-2017.5; X=np.array([full(q)[2][2]*rvp(q,tt) for q in T[::25]]); C=T[::25]; print('forecast (m/s, against the star mean):',[(round(a+2017.5,2),np.percentile(X[:,i],[16,50,84]).round(1).tolist()) for i,a in enumerate(tt)])
    off=m[4]; print('offsets',np.round(off,1)); f=np.linspace(2004,2029,376)-2017.5; c=m[2]*rvp(b,f)
    open('pts_curve.csv','w').write('y,v\n'+''.join('%.2f,%.1f\n'%(a+2017.5,z) for a,z in list(zip(f,c))[::3]))
    for n,k in(('pts_old',F.old),('pts_new',~F.old)): open(n+'.csv','w').write('y,v\n'+''.join('%.3f,%.1f\n'%(a+2017.5,z-off[0 if n=='pts_old' else 1]) for a,z in zip(F.t[k],F.v[k])))
