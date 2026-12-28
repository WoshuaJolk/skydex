"""One orbit of the eclipsing pair around the third star.
sky: light centre = barycentre + r (m3/M - F3/F(t)), r = pair minus third star, F(t) = total brightness of the pass (median 1), F3 = steady light of the third star
clock: eclipse delay = light travel time of the pair's own orbit.  speeds: sharp lines belong to the third star, which moves opposite to the pair.
Free: P,e,Tp,w,cos i,node,pair mass,third mass,F3,parallax, two extra-noise terms; straight-line motion, clock and mean speeds solved each time."""
import os,sys,numpy as np,pandas as pd
from data import *
from multiprocessing import Pool
USE=os.environ.get('USE','scv');AU=499.004784/60;KMS=299792.458
F=g['F'];u=1/F;S_,C_=np.sin(g['psi']),np.cos(g['psi']);L0=orbit.base(g)[:,[0,1,3,4]]
o=oc.dropna(subset=['btjd','oc_min']);tc,yc,ec=o.btjd.values,o.oc_min.values,o.err_min.values
tv=rv.obs_time_rv.values;vv=rv.radial_velocity.values;ev=np.hypot(rv.radial_velocity_error.values,.3)
def XY(t,P,e,Tp):
    E=orbit.kepler(2*np.pi*(((t-Tp)/P)%1),e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def prof(L,y,s):
    w=1/s;q=np.linalg.qr(L*w[:,None])[0];r=y*w;r=r-q@(q.T@r);return r@r
def model(q):
    lP,e,x,w,ci,Om,mb,m3,F3,px=q[:10];P=np.exp(lP);Tp=2000+x*P;M=mb+m3;a=M**(1/3)*(P/365.25)**(2/3);return P,e,Tp,w,ci,Om,mb,m3,F3,px,a
def sky(q,t=None,uu=None):
    P,e,Tp,w,ci,Om,mb,m3,F3,px,a=model(q);X,Y,_=XY(tg if t is None else t,P,e,Tp);cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(Om),np.sin(Om)
    ra=a*px*((cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y);de=a*px*((cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y);k=m3/(mb+m3)-F3*(u if uu is None else uu);return ra,de,k
def delay(q,t):
    P,e,Tp,w,ci,Om,mb,m3,F3,px,a=model(q);X,Y,_=XY(t,P,e,Tp);return a*m3/(mb+m3)*np.sqrt(1-ci*ci)*AU*(X*np.sin(w)+Y*np.cos(w))
def vrel(q,t):   # speed of the pair minus the third star
    P,e,Tp,w,ci,Om,mb,m3,F3,px,a=model(q);_,_,E=XY(t,P,e,Tp);n=2*np.pi/P/(1-e*np.cos(E));return a*np.sqrt(1-ci*ci)*AU*(-np.sin(E)*n*np.sin(w)+np.sqrt(1-e*e)*np.cos(E)*n*np.cos(w))*KMS/1440
def parts(q):
    js,jc=np.exp(q[10]),np.exp(q[11]);r=[0,0,0]
    if 's' in USE:
        ra,de,k=sky(q);s=np.hypot(g['s'],js);r[0]=prof(L0,g['y']-q[9]*g['f']-k*(S_*ra+C_*de),s)+2*np.log(s).sum()
    if 'c' in USE:s=np.hypot(ec,jc);r[1]=prof(np.c_[np.ones(len(tc)),(tc-1000)/1000],yc-delay(q,tc),s)+2*np.log(s).sum()
    if 'v' in USE:r[2]=prof(np.ones((len(tv),1)),vv+q[6]/(q[6]+q[7])*vrel(q,tv),ev)
    return r
PB=(1.6,float(os.environ.get('SB',.4)));F3MAX=float(os.environ.get('F3MAX',.8))
def lp(q):
    if not(np.log(3000)<q[0]<np.log(2e5) and 0<=q[1]<.95 and abs(q[2])<1.5 and -1<q[4]<1 and .2<q[6]<4 and .1<q[7]<5 and .02<q[8]<F3MAX and -7<q[10]<1 and -4<q[11]<2.5):return -1e300
    return -.5*sum(parts(q))-.5*((q[9]-1.68)/.06)**2-.5*((q[6]-PB[0])/PB[1])**2
SC=np.array([.05,.02,.01,.05,.03,.05,.05,.05,.02,.01,.05,.05])
def chain(seed):
    from scipy.optimize import minimize
    R=np.random.default_rng(seed);n=48;c=[]
    for _ in range(1500):
        P=np.exp(R.uniform(np.log(6000),np.log(60000)));c.append(np.array([np.log(P),R.uniform(0,.9),R.uniform(-.5,.5),R.uniform(0,2*np.pi),R.uniform(-1,1),R.uniform(0,2*np.pi),1.6,R.uniform(.6,2),R.uniform(.3,.8),1.68,-2.5,.3]))
    c.sort(key=lambda q:-lp(q));X=[]
    for q in c[:8]:
        x=q
        for _ in range(3):r=minimize(lambda z:-lp(z),x,method='Nelder-Mead',options=dict(maxiter=1800,maxfev=1800,adaptive=True));x=r.x
        X.append((r.fun,x))
    X.sort(key=lambda r:r[0]);good=[x for f,x in X if f<X[0][0]+6];W=[]
    while len(W)<n:
        x=good[len(W)%len(good)]+R.normal(size=12)*SC*.3
        if lp(x)>-1e299:W.append(x)
    W=np.array(W);L=np.array([lp(q) for q in W]);out=[]
    for it in range(NS):
        for h in(0,1):
            I=np.arange(h,n,2);J=R.choice(np.arange(1-h,n,2),(len(I),2))
            for i,(j,k) in zip(I,J):
                if R.random()<.5:z=((R.random()*(2**.5-2**-.5)+2**-.5)**2);q=W[j]+z*(W[i]-W[j]);h_=11*np.log(z)
                else:q=W[i]+(.48 if R.random()<.9 else 1.)*(W[j]-W[k])+R.normal(size=12)*1e-4;h_=0
                l=lp(q)
                if np.log(R.random())<h_+l-L[i]:W[i],L[i]=q,l
        if it>NS//2 and it%10==0:out+=[np.r_[q,l] for q,l in zip(W.copy(),L)]
    return np.array(out)
OUT=os.environ.get('OUT',USE)
NS=int(os.environ.get('NS',400))
def table(C):
    d=pd.DataFrame(C,columns='lP e x w ci Om mb m3 F3 px js jc lp'.split());d['Pyr']=np.exp(d.lP)/365.25;d['inc']=np.degrees(np.arccos(d.ci));d['M']=d.mb+d.m3;d['q']=d.m3/d.mb;d['a']=d.M**(1/3)*d.Pyr**(2/3);d['sepAU']=0.;Tp=2000+d.x*np.exp(d.lP);d['peri']=2000+(Tp-544.5)/365.25;d['skyjit']=np.exp(d.js);d['clkjit']=np.exp(d.jc);return d
if __name__=='__main__':
    with Pool(int(os.environ.get('NP',8))) as p:c=p.map(chain,range(8))
    C=np.vstack(c);b=C[C[:,-1].argmax()];d=table(C);d.to_pickle(f'mc_{OUT}.pkl');print(OUT,'best -2lnL %.1f'%(-2*b[-1]),np.round(parts(b[:12]),1),'n',len(tg),len(tc),len(tv));print('per chain best',[round(-2*x[:,-1].max(),1) for x in c],'P',[round(float(np.exp(np.median(x[:,0]))/365.25),1) for x in c]);print(d[['Pyr','e','peri','inc','mb','m3','q','F3','px','a','skyjit','clkjit']].quantile([.025,.16,.5,.84,.975]).round(3).T.to_string());print('best',table(b[None]).round(3).iloc[0].to_dict())
