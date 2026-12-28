"""Sizes and total mass from the light, colour and distance; period with the 1998 point"""
import numpy as np,ecl,json
from ecl import *
g=np.random.default_rng(1);R=np.load('boot.npy');n=40000;R=R[g.integers(0,len(R),n)];s,k=R[:,5],R[:,6];r1=s/(1+k);r2=s-r1;rq=np.hypot(r1,r2)
def V(x):return 14.738-(-.02704+.01424*x-.2156*x*x+.01426*x**3)          # Gaia DR3 documentation, G - V
pc=lambda nm,v:print('%-46s %.2f (16-84%%: %.2f to %.2f; 5-95%%: %.2f to %.2f)'%(nm,np.median(v),*np.percentile(v,[16,84,5,95])))
def run(fade_,av,dav=.35,par=.1650,ep=.015,nm=''):
    p=g.normal(par,ep,n);ok=p>.08;d=1000/np.where(ok,p,1);A=np.maximum(0,g.normal(av,dav,n));v0=V(2.290)+g.normal(0,.05,n)-A;kk=10.859-fade_+.0+g.normal(0,.025,n)-.115*A
    S=1.330*(v0-kk-2.405)+5.869+g.normal(0,.03,n)           # Salsi et al. 2020, giants
    th=10**((S-v0)/5);Rq=th/2*1e-3*d*215.03;a=Rq/rq;M=(a/215.03)**3/(865.45/365.25)**2
    print('--',nm,'V %.2f'%V(2.290));pc('distance pc',d[ok]);pc('(V-K)0',(v0-kk)[ok]);pc('radius star 1',(a*r1)[ok]);pc('radius star 2',(a*r2)[ok]);pc('orbit au',(a/215.03)[ok]);pc('total mass',M[ok]);return M[ok],d[ok],(a*r1)[ok],(a*r2)[ok]
M,d,R1,R2=run(.18,2.6,nm='K corrected for the 1998 eclipse');run(0,2.6,nm='K not corrected');run(.18,2.2,.1,nm='dust 2.2');run(.18,3.0,.1,nm='dust 3.0');run(.18,2.6,par=.1122,nm='raw parallax')
for lo_ in(1.8,2.4,4.0):
    w=abs(M/lo_-1)<.05;print('if total mass %.1f: distance %.0f (%.0f-%.0f), radii %.1f and %.1f'%(lo_,np.median(d[w]),*np.percentile(d[w],[16,84]),np.median(R1[w]),np.median(R2[w])))
Mt=2.4;a=(Mt*(865.45/365.25)**2)**(1/3);print('sum of speeds for total mass %.1f: %.1f km/s; for 4: %.1f'%(Mt,a/(865.45/365.25)*29.785/np.sqrt(1-.44**2),(4/Mt)**(1/3)*a/(865.45/365.25)*29.785/np.sqrt(1-.44**2)))
D=load();q0=fit(D);D['W1']=np.vstack([D['W1'],[50987.378,.186,.02]]);q=fit(D);show(q0,nm='without 1998');show(q,nm='with 1998')
def boot(z):
    h=np.random.default_rng(z);E={}
    for b,x in D.items():
        m=np.floor(x[:,0]).astype(int);u=np.unique(m);E[b]=np.concatenate([x[m==j] for j in h.choice(u,len(u))])
    x=D['W1'][-1:].copy();x[0,1]+=h.normal(0,.02);E['W1']=np.vstack([E['W1'][E['W1'][:,0]>51000],x]);y=fit(E,ks=(.7,1.1),ci=(.031,));return y.x if y else None
from multiprocessing import Pool
with Pool(8) as p:B2=np.array([z for z in p.map(boot,range(160)) if z is not None])
print('period with 1998: %.3f +- %.3f; next main %.2f +- %.2f; T %.3f'%(np.median(B2[:,0]),B2[:,0].std(),np.median(B2[:,1]+3*B2[:,0]),(B2[:,1]+3*B2[:,0]).std(),np.median(B2[:,1])))
# plot data: fades folded on the second eclipse
x=q.x;P=x[0];S0=x[1]+.7163*P
f=lambda t:((t-S0+P/2)%P)-P/2
pl={b:[[round(float(f(t)),2),round(float(m-z),3)] for t,m,z in zip(D[b][:,0],D[b][:,1],[x[13+B.index(b)]]*len(D[b])) if abs(f(t))<20] for b in('r','g','G','W1')}
h=np.arange(-20,20.1,.5);pl['model']=[[round(float(z),2),round(float(y),4)] for z,y in zip(h,fade(S0+h,'r',x[:7],np.exp(x[8])))]
json.dump(pl,open('plot.json','w'));print({k:len(v) for k,v in pl.items()},pl['W1'],'1998 at',f(50987.378))
from astropy.time import Time
print(Time([50987.378,61621.9,61376.4,62241.8],format='mjd').iso)
