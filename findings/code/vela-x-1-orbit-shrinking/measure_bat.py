"""Centres of the eclipses of Vela X-1 from the Swift/BAT single-pointing light curve. Writes bat_eclipses.csv.
Use: python measure_bat.py <folder with VelaX-1.orbit.lc.txt> <output folder>   (under a minute)
File: https://swift.gsfc.nasa.gov/results/transients/VelaX-1.orbit.lc.txt"""
import csv, sys
import numpy as np
RAW=sys.argv[1]
def load(n):
    T=[]
    for l in open(f'{RAW}/{n}.orbit.lc.txt'):
        if l[0]=='#': continue
        f=l.split()
        if len(f)<11: continue
        t,r,e=float(f[0]),float(f[1]),float(f[2])
        if f[10]!='0' or e<1e-3 or abs(r)>10: continue
        T.append((51910+t/86400,r,e))
    return np.array(T).T
def prof(x,c,hi,he,wi,we):
    # transmission: 1 outside, 0 inside; linear ramps centred on -hi, +he
    a=np.clip((-(x-c+hi))/wi+.5,0,1); b=np.clip((x-c-he)/we+.5,0,1)
    return np.maximum(a,b)
def fitc(x,r,w,shape,grid,win=.25):
    best=[];
    for c in grid:
        m=np.abs(x-c)<win; X=x[m]-c; p=prof(X,0,*shape)
        A=np.c_[np.ones(m.sum()),p,p*X,p*X*X]; W=w[m]
        M=A.T@(A*W[:,None]); v=A.T@(W*r[m]); s=np.linalg.lstsq(M,v,rcond=None)[0]
        best.append((W*(r[m]-A@s)**2).sum()/W.sum())
    b=np.array(best);i=int(b.argmin())
    if 0<i<len(b)-1:
        d=b[i-1]-2*b[i]+b[i+1]; o=.5*(b[i-1]-b[i+1])/d if d>0 else 0
    else:o=0
    return grid[i]+o*(grid[1]-grid[0]),b[i]
def phase(t,T0,P,q=0):
    n=(t-T0)/P
    for _ in range(5): n=(t-T0-.5*q/365.25*P*P*n*n)/P
    k=np.round(n); return n-k,k
def weights(r,e,x):
    o=np.abs(x)>.16; s=1.4826*np.median(np.abs(r[o]-np.median(r[o])))
    return 1/(e**2+(.35*s)**2)
def shape(x,r,w,hs,ws):
    g=np.arange(-.02,.0201,.002);B=(9e9,)
    for hi in hs:
        for he in hs:
            for wi in ws:
                for we in ws:
                    # centre held at zero so hi/he are defined by 50% edges
                    m=np.abs(x)<.25;X=x[m];p=prof(X,0,hi,he,wi,we);A=np.c_[np.ones(m.sum()),p,p*X,p*X*X];W=w[m]
                    s=np.linalg.lstsq(A.T@(A*W[:,None]),A.T@(W*r[m]),rcond=None)[0]
                    v=(W*(r[m]-A@s)**2).sum()
                    if v<B[0]:B=(v,hi,he,wi,we)
    return B[1:]
rng=np.random.default_rng(5)
def boot(x,r,w,k,sh,grid,n=60):
    u=np.unique(k);ix={c:np.where(k==c)[0] for c in u};o=[]
    for _ in range(n):
        j=np.concatenate([ix[c] for c in rng.choice(u,len(u))]);o.append(fitc(x[j],r[j],w[j],sh,grid)[0])
    o=np.array(o);return 1.4826*np.median(np.abs(o-np.median(o))),o.std()
YR=lambda y:51544.0+365.25*(y-2000)
if __name__=='__main__':
    T0,P=52974.227,8.964357                     # Kreykenbohm et al. (2008), mid-eclipse
    t,r,e=load('VelaX-1');r=np.minimum(r,.05)   # flares are cut at 0.05 count/cm2/s
    x,k=phase(t,T0,P);w=weights(r,e,x);ref=t<YR(2011);ws=[.01,.02,.03,.05]
    sh=shape(x[ref],r[ref],w[ref],np.arange(.085,.1201,.005),ws);h=(sh[0]+sh[1])/2;sh=(h,h,sh[2],sh[3]);g=np.arange(-.05,.0501,.002)
    o=csv.writer(open(sys.argv[2]+'/bat_eclipses.csv','w',newline=''));o.writerow(['years','orbits','cycle_2008_clock','centre_minus_2008_clock_d','err_d'])
    E=[2005,2007,2010,2013,2016,2019,2021,2024,2027]
    for a,b in zip(E[:-1],E[1:]):
        m=(t>=YR(a))&(t<YR(b));c=fitc(x[m],r[m],w[m],sh,g)[0];s=max(boot(x[m],r[m],w[m],k[m],sh,g))
        o.writerow([f'{a}-{b}',len(np.unique(k[m&(np.abs(x)<.25)])),int(round(k[m].mean())),'%.4f'%(c*P),'%.4f'%(s*P)])
