# shape of the outer transit -> which of the 18 periods fits the duration. run: shape.py seed
import glob,sys,numpy as np
from astropy.io import fits
T0,PS=1485.40115,739.12290; PI,TI=10.29785,1476.080; R=np.random.default_rng(int(sys.argv[1])); RHO=1.16/1.08458**3
S=[]
for s,n,f,c,ex in((6,0,'lc/hlsp*s0006-*',30,30),(33,1,'lc/hlsp*s0033-*',10,10),(88,3,'lc/tess*s0088-*',10,2)):
    d=fits.open(glob.glob(f)[0])[1].data; y=d['SAP_FLUX'].astype(float); t=d['TIME'].astype(float); k=np.isfinite(t+y)&(d['QUALITY']==0)&(abs(t-T0-n*PS)<.75); k&=abs((t-TI+PI/2)%PI-PI/2)>.12; t,y=t[k]-T0-n*PS,y[k]
    if ex==2: i=np.floor(t*144).astype(int); u=[j for j in np.unique(i) if (i==j).sum()>=3]; t,y=np.array([t[i==j].mean() for j in u]),np.array([np.median(y[i==j]) for j in u])
    y/=np.median(y[abs(t)>.25]); S.append((t,y,c/1440)); 
def disk(z,p): # share of the planet disk over the star, uniform
    a=np.clip((z*z+p*p-1)/(2*z*p+1e-12),-1,1); b=np.clip((z*z+1-p*p)/(2*z+1e-12),-1,1); A=p*p*np.arccos(a)+np.arccos(b)-.5*np.sqrt(np.clip((1+p-z)*(z+p-1)*(z-p+1)*(z+p+1),0,None)); return np.where(z>=1+p,0,np.where(z<=1-p,p*p,A))
u1,u2=.30,.25; I0=1-u1/3-u2/6
def model(t,p,b,vel,t0,c):
    o=0
    for x in np.linspace(-.5,.5,7)[:]*c*6/7: z=np.hypot(b,(t+x-t0)*vel); mu=np.sqrt(np.clip(1-np.clip(z,0,.995)**2,0,1)); o=o+disk(z,p)*(1-u1*(1-mu)-u2*(1-mu)**2)/I0
    return 1-o/7
def lnl(q): # p b vel t0*3 lnsig*3
    p,b,v=q[:3]
    if not(0<p<.2 and 0<=b<1+p and .5<v<40): return -1e30
    L=0
    for (t,y,c),t0,ls in zip(S,q[3:6],q[6:9]):
        m=model(t,p,b,v,t0,c); X=np.c_[m,m*t,m*t*t]; a=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@a; L+=-.5*(r*r).sum()/np.exp(2*ls)-len(t)*ls
    return L-np.log(v) if max(abs(q[3:6]))<.1 else -1e30
n=24; q=np.array([.05,.3,5.5,0,0,0,-7.5,-7.5,-7.5])+R.normal(0,1,(n,9))*[.004,.2,.5,.01,.01,.01,.1,.1,.1]; q[:,1]=abs(q[:,1]); l=np.array([lnl(x) for x in q]); o=[]
for i in range(int(sys.argv[2])):
    for a in range(n):
        b,c=R.choice([j for j in range(n) if j!=a],2,replace=False); x=q[a]+(1 if i%10==0 else 2.38/18**.5*R.choice([.4,1]))*(q[b]-q[c])+R.normal(0,1e-5,9); x[1]=abs(x[1]); k=lnl(x)
        if np.log(R.random())<k-l[a]: q[a],l[a]=x,k
    if i>int(sys.argv[2])//3 and i%5==0: o.append(q.copy())
np.save(f'shape_{sys.argv[1]}.npy',np.concatenate(o))
