"""One physical outer orbit for eclipse times, APOGEE speeds and Gaia tracking -> mass of the third star.
Free: P,e,Tp,w, third-star mass, tilt, node (straight-line terms solved each time). Pair 1.43+0.41 suns +-8% . arg: DYN=1 adds the third star's direct pull on the pair's clock (flat system)."""
import os,sys,numpy as np,pandas as pd
from joint import *
from multiprocessing import Pool
DYN=int(os.environ.get('DYN',0));USE=os.environ.get('USE','ktvs');AU=499.004784/60  # light-minutes per au
nk,nt,nv=len(tk),len(tt),len(ta);tT=np.r_[tk,tt];oT=np.r_[ok,ot];eT=np.r_[ek,et];LT=np.c_[np.ones(len(tT)),(tT+1000)/1000];ph=2*np.pi*(ta-T00)/P0;LV=np.c_[np.ones(nv),np.sin(ph),np.cos(ph),np.sin(2*ph),np.cos(2*ph)]
keep=np.r_[np.full(nk,'k' in USE),np.full(nt,'t' in USE)];S_,C_=np.sin(g['psi']),np.cos(g['psi'])
def proj(L,w):return np.linalg.qr(L*w[:,None])[0]
QT=proj(LT[keep],1/eT[keep]);QV=proj(LV,1/ea);QA=proj(G0,wg)
def res(Q,y,w):r=y*w;r=r-Q@(Q.T@r);return r@r
def parts(q):
    lp,e,u,w,m3,ci,Om,mb=q;P=np.exp(lp);Tp=u*P;Y=P/365.25;a=(mb+m3)**(1/3)*Y**(2/3)*m3/(mb+m3);si=np.sqrt(1-ci*ci);sw,cw=np.sin(w),np.cos(w);o=[0,0,0]
    if keep.any():
        X,Q,E=XY(tT,P,e,Tp);z=a*si*AU*(X*sw+Q*cw)
        if DYN:
            nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));M=E-e*np.sin(E);z=z+m3/(mb+m3)/2/np.pi*P0**2/P*1440*(1-e*e)**-1.5*((nu-M+np.pi)%(2*np.pi)-np.pi+e*np.sin(nu))
        o[0]=res(QT,(oT-z)[keep],1/eT[keep])
    if 'v' in USE:X,Q,E=XY(ta,P,e,Tp);dx,dy=dXY(E,P,e);o[1]=res(QV,va-a*si*AU*(dx*sw+dy*cw)*KMS/1440,1/ea)
    if 's' in USE:
        X,Q,_=XY(tg,P,e,Tp);cO,sO=np.cos(Om),np.sin(Om);A=cw*cO-sw*sO*ci;B=cw*sO+sw*cO*ci;F=-sw*cO-cw*sO*ci;G=-sw*sO+cw*cO*ci
        o[2]=res(QA,g['y']-.812*a*(S_*(B*X+G*Q)+C_*(A*X+F*Q)),wg)
    return o
LO=np.array([np.log(1500),0,-9,-9e9,.01,-1,-9e9,1.3]);HI=np.array([np.log(40000),.97,9,9e9,5,1,9e9,2.4])
def lp(q):
    if (q<=LO).any() or (q>=HI).any():return -1e300
    o=parts(q);return -.5*(o[0]+o[1]+o[2])-.5*((q[7]-1.84)/.15)**2-np.log(q[4])
def chain(seed):   # affine-invariant ensemble
    R=np.random.default_rng(seed);n=40;c=[]
    for P in np.exp(R.uniform(np.log(2500),np.log(15000),400)):
        c.append(np.array([np.log(P),R.uniform(.3,.8),R.uniform(-600,-300)/P,R.uniform(0,2*np.pi),R.uniform(.2,1.5),R.uniform(-1,1),R.uniform(0,2*np.pi),1.84]))
    from scipy.optimize import minimize
    c.sort(key=lambda q:-lp(q));X=[]
    for q in c[:10]:
        r=minimize(lambda z:-lp(z),q,method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500));X+=[(r.fun,r.x)]
    X.sort(key=lambda r:r[0]);good=[x for f,x in X if f<X[0][0]+8];W=np.array([good[i%len(good)]+R.normal(size=8)*np.array([.02,.005,.002,.03,.02,.03,.05,.05]) for i in range(n)]);L=np.array([lp(q) for q in W]);out=[]
    for it in range(NS):
        for h in(0,1):
            I=np.arange(h,n,2);J_=R.choice(np.arange(1-h,n,2),len(I))
            for i,j in zip(I,J_):
                z=((R.random()*(2**.5-2**-.5)+2**-.5)**2);q=W[j]+z*(W[i]-W[j]);l=lp(q)
                if np.log(R.random())<7*np.log(z)+l-L[i]:W[i],L[i]=q,l
        if it>NS//3 and it%10==0:out+=[np.r_[q,l] for q,l in zip(W.copy(),L)]
    return np.array(out)
NS=int(os.environ.get('NS',1500))
if __name__=='__main__':
    with Pool(int(os.environ.get('NP',8))) as p:c=p.map(chain,range(8))
    C=np.vstack(c);d=pd.DataFrame(C,columns='lnP e u w m3 ci Om mb lp'.split());d['P']=np.exp(d.lnP);d['Tp']=(d.u*d.P);d['w']=np.degrees(d.w)%360;d['Tp']=d.Tp-d.P*np.round((d.Tp+500)/d.P);d['inc']=np.degrees(np.arccos(d.ci));d['a']=(d.mb+d.m3)**(1/3)*(d.P/365.25)**(2/3);d['peri']=d.a*(1-d.e);d.to_pickle(f'mc_{USE}_{DYN}.pkl')
    b=C[C[:,-1].argmax()];print(USE,'DYN',DYN,'best chi2 (timing, speeds, sky)',np.round(parts(b[:8]),1),'P %.0f e %.2f m3 %.2f'%(np.exp(b[0]),b[1],b[4]));print(d[['P','e','Tp','w','m3','inc','a','peri']].quantile([.025,.16,.5,.84,.975]).round(2).to_string());print('m3 per chain',[round(float(np.median(x[:,4])),2) for x in c],'P per chain',[int(np.exp(np.median(x[:,0]))) for x in c])
