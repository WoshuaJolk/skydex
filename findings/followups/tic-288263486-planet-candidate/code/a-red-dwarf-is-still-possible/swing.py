# swing along the dip's orbit, error from wrong phases and wrong periods, and planted swings
from spk import *
from concurrent.futures import ProcessPoolExecutor
K=np.arange(-60,61,1.); W=np.arange(-40,41,2.)
def fitK(d,P,T0,vc,add=0,ph0=None):
    t,CC,NN=d; ph=np.sin(2*np.pi*(t-T0)/P); q=np.array([[0.]]); vv=(vc+W)[:,None]-0; s=np.zeros((len(W),len(K))); n=s.copy()
    for i in range(len(t)): v=(vc+W)[:,None]-(K-add)[None]*ph[i]; s+=np.interp(v,V,CC[i]); n+=np.interp(v,V,NN[i])
    L=np.where(s>0,s*s/n/2,0); return L
def run(a):
    n,_,_,_=S[a]; P={'a':1.757204,'b':1.990652}[a]; T0={'a':2459967.9509,'b':2460665.8903}[a]; vc={'a':50,'b':62}[a]; t,CC,NN,bc=load(a,0); d=(t,CC,NN); L=fitK(d,P,T0,vc); b=lambda L:K[L.max(0).argmax()]; k0=b(L); p=np.exp(L-L.max()).sum(0); p/=p.sum(); c=np.cumsum(p); f=np.interp([.16,.5,.84],c,K); pos=np.where(K>=0,p,0); cp=np.cumsum(pos/pos.sum()); u=np.interp([.95,.9987],cp,K)
    rng=np.random.default_rng(4); w=np.array([b(fitK(d,P*(1+rng.uniform(-.2,.2)),T0+rng.uniform(0,P),vc)) for _ in range(300)]); sc=1.4826*np.median(abs(w-np.median(w))); s95=np.percentile(abs(w),95)
    from rest import mass
    o='%s visits %d: swing %.0f km/s, likelihood range %.1f to %.1f, limits 95%% %.0f and 3 sigma %.0f km/s = %.0f and %.0f Jupiter masses | 300 wrong orbits: scatter %.1f km/s, 95%% within %.0f km/s, larger than 20 km/s: %d'%(n,len(t),k0,f[0],f[2],*u,mass(u[0],P,ST[a]),mass(u[1],P,ST[a]),sc,s95,(abs(w)>20).sum())
    e=max(sc,(f[2]-f[0])/2); from math import erf; m80=80/1047.6; K80=28.4329*80*(P/365.25)**(-1/3)*(ST[a]+m80)**(-2/3)/1e3; r=(K80-k0)/e; o+='\n   a star of 80 Jupiter masses gives %.1f km/s: %.1f errors away (error %.1f); with the wrong orbits, %.1f%% scatter that far'%(K80,r,e,100*np.mean(w-np.median(w)<=-(K80-k0))); return o
if __name__=='__main__':
    with ProcessPoolExecutor(2) as ex: print('\n'.join(ex.map(run,'ab')))
