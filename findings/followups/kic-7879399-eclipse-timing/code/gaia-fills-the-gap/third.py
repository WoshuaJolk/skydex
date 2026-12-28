"""Models for the clock of KIC 7879399. Then: third star that fits the clock (light travel time), with and without the Gaia path of the pair."""
import os,sys,numpy as np,pandas as pd,orbit
from sky import passes
from multiprocessing import Pool
AU=499.004784/60;o=pd.read_csv('oc_all.csv');tT=o.year.values-2017.5;oT=o.oc.values;eT=np.where(o.src=='Gaia',np.maximum(o.err,.5),.4)
g=passes('ea/2105626305482465280.csv');wg=1/np.hypot(g['s'],.05);G0=orbit.base(g);S_,C_=np.sin(g['psi']),np.cos(g['psi']);PX=1.96
proj=lambda L,w:np.linalg.qr(L*w[:,None])[0]
QT=proj(np.c_[np.ones(len(tT)),tT],1/eT);QA=proj(G0,wg)
def res(Q,y,w):r=y*w;r=r-Q@(Q.T@r);return r@r
def XY(t,P,e,Tp):E=orbit.kepler(2*np.pi*(((t-Tp)/P)%1),e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
def parts(q):
    lp,e,u,w,lm,ci,Om,mb=q;P=np.exp(lp);Tp=u*P;m3=np.exp(lm);a=(mb+m3)**(1/3)*P**(2/3)*m3/(mb+m3);si=np.sqrt(1-ci*ci);sw,cw=np.sin(w),np.cos(w);X,Y=XY(tT,P,e,Tp);r=[res(QT,oT-a*si*AU*(X*sw+Y*cw),1/eT),0]
    X,Y=XY(g['t'],P,e,Tp);cO,sO=np.cos(Om),np.sin(Om);A=cw*cO-sw*sO*ci;B=cw*sO+sw*cO*ci;F=-sw*cO-cw*sO*ci;G=-sw*sO+cw*cO*ci;r[1]=res(QA,g['y']-PX*a*(S_*(B*X+G*Y)+C_*(A*X+F*Y)),wg);return r
SKY=int(os.environ.get('SKY',1))
def lp(q):
    if not(np.log(4)<q[0]<np.log(300) and 0<=q[1]<.95 and abs(q[2])<1.2 and np.log(.01)<q[4]<np.log(5) and -1<q[5]<1 and .7<q[7]<2.5):return -1e300
    a=parts(q);return -.5*(a[0]+SKY*a[1])-.5*((q[7]-1.5)/.3)**2
def chain(seed):
    from scipy.optimize import minimize
    R=np.random.default_rng(seed);n=40;c=[np.array([R.uniform(np.log(8),np.log(80)),R.uniform(0,.8),R.uniform(-.5,.5),R.uniform(0,6.283),R.uniform(-2.5,.8),R.uniform(-1,1),R.uniform(0,6.283),1.5]) for _ in range(1500)];c.sort(key=lambda q:-lp(q));X=[]
    for q in c[:8]:
        for _ in range(2):r=minimize(lambda z:-lp(z),q,method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,adaptive=True));q=r.x
        X.append((r.fun,q))
    X.sort(key=lambda r:r[0]);good=[x for f,x in X if f<X[0][0]+6];W=[]
    while len(W)<n:
        x=good[len(W)%len(good)]+R.normal(size=8)*np.array([.05,.02,.01,.05,.05,.05,.05,.05])
        if lp(x)>-1e299:W.append(x)
    W=np.array(W);L=np.array([lp(q) for q in W]);out=[]
    for it in range(NS):
        for h in(0,1):
            I=np.arange(h,n,2);J=R.choice(np.arange(1-h,n,2),(len(I),2))
            for i,(j,k) in zip(I,J):
                if R.random()<.5:z=((R.random()*(2**.5-2**-.5)+2**-.5)**2);q=W[j]+z*(W[i]-W[j]);H=7*np.log(z)
                else:q=W[i]+.6*(W[j]-W[k])+R.normal(size=8)*1e-4;H=0
                l=lp(q)
                if np.log(R.random())<H+l-L[i]:W[i],L[i]=q,l
        if it>NS//3 and it%10==0:out+=[np.r_[q,l] for q,l in zip(W.copy(),L)]
    return np.array(out)
NS=int(os.environ.get('NS',400))
if __name__=='__main__':
    n=len(tT)
    if SKY:
        for nm,A in(('constant period',np.c_[tT**0,tT]),('steadily changing period',np.c_[tT**0,tT,tT**2]),):print('%-28s chi2 %.0f, n %d'%(nm,orbit.lsq(A,oT,1/eT)[1],n))
        b=min((orbit.lsq(np.c_[tT**0,tT,np.clip(tT-t0,0,None)],oT,1/eT)[1],t0) for t0 in np.arange(-6,4,.05));print('one sudden change               chi2 %.0f at %.1f'%(b[0],b[1]+2017.5))
        b=min((orbit.lsq(np.c_[tT**0,tT,np.clip(tT-t0,0,None),np.clip(tT-t1,0,None)],oT,1/eT)[1],t0,t1) for t0 in np.arange(-6,4,.1) for t1 in np.arange(t0+.5,6.5,.1));print('two sudden changes              chi2 %.0f at %.1f and %.1f'%(b[0],b[1]+2017.5,b[2]+2017.5));print('Gaia path, straight: chi2 %.1f for %d passes'%(res(QA,g['y'],wg),len(wg)))
    with Pool(int(os.environ.get('NP',6))) as p:c=p.map(chain,range(6))
    C=np.vstack(c);np.save('best.npy' if SKY else 'free.npy',C[:,:8]);i=C[:,-1].argmax();print('SKY',SKY,'best chi2 clock %.1f sky %.1f'%tuple(parts(C[i,:8])),'per chain',[round(-2*x[:,-1].max(),1) for x in c]);d=pd.DataFrame(dict(P=np.exp(C[:,0]),e=C[:,1],m3=np.exp(C[:,4]),inc=np.degrees(np.arccos(abs(C[:,5]))),peri=2017.5+((C[:,2]*np.exp(C[:,0])+np.exp(C[:,0])/2)%np.exp(C[:,0]))-np.exp(C[:,0])/2));print(d.quantile([.025,.16,.5,.84,.975]).round(2).T.to_string());print('m3 per chain',[round(float(np.exp(np.median(x[:,4]))),2) for x in c])
