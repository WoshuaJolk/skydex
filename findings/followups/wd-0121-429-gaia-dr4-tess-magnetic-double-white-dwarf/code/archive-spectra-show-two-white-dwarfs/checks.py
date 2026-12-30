"""Is the split line of 27 Oct 2025 real? Same measure in each beam, each half of a night and each quarter of the 12.737-min spin. And: which speeds are allowed?"""
import numpy as np
from stack import line,X,nn
import tell as so, vltv as vv
P=764.23617/86400
for r in so.R+vv.R: r['ph']=(float(r['bjd'])/P)%1
def meas(y,e):
    """depth at the centre of the merged line (-110..-20) and on the red side (30..150) in %, line centre (weighted, |x|<450)"""
    a=(X>-110)&(X<-20);b=(X>30)&(X<150);k=abs(X+60)<400;d=np.clip(1-y[k],0,None); n=np.sqrt(33/15)
    return 100*(1-y[a].mean()),100*(1-y[b].mean()),n*100*np.sqrt((e[a]**2).sum())/a.sum()
def show(t,n,sel=None,beam='oe'):
    try: y,e=line(n,sel,beam)
    except ZeroDivisionError: print(f'  {t:26s} no exposures'); return
    d,r,s=meas(y,e); print(f'  {t:26s} centre depth {d:5.1f}±{s:.1f} %, red side {r:5.1f} %'); return d
V=[('8 Oct 2024','2024-10-08'),('19 Oct 2025','2025-10-19'),('27 Oct 2025','2025-10-27')]
for t,n in V:
    print(t,'phase %.2f'%nn[t][1]); show('all',n); show('beam o',n,None,'o'); show('beam e',n,None,'e'); m=np.median([float(r['bjd']) for r in vv.R if r['night']==n]); show('first half',n,lambda r:float(r['bjd'])<=m); show('second half',n,lambda r:float(r['bjd'])>m)
    for i in range(4): show(f'spin {i/4:.2f}-{(i+1)/4:.2f}',n,lambda r:int(r['ph']*4)==i)
import variants as v
print('speeds held, VLT nights, Gauss cores, own wide parts:')
from two import N
from scipy.optimize import least_squares
import concurrent.futures as cf
def held(a):
    ka,kb,cl=a; Y={n:v.Q[n][0] for n in N[:3]}; k=abs(X)<1200;x=X[k]; G=v.G
    def model(p):
        o=[]
        for i,m in enumerate(N[:3]):
            c=np.cos(2*np.pi*(v.PH[i]+cl*p[10])); A_,B_=p[0]+ka*c,p[1]-kb*c; t=1-(p[2]*G(x-A_,p[3])+p[4]*G(x-B_,p[5])+p[6]*G(x-A_,p[7])+p[8]*G(x-B_,p[9])); A=np.c_[t,t*x/1200,t*(x/1200)**2]; o.append((A@np.linalg.lstsq(A,Y[m][k],rcond=None)[0]-Y[m][k])/v.E[m]/np.sqrt(v.COR[m]))
        return np.concatenate(o)
    b=9e9;rng=np.random.default_rng(2)
    for _ in range(10):
        r=least_squares(model,[rng.uniform(-150,-60),rng.uniform(-100,20),.07,rng.uniform(40,110),.07,rng.uniform(60,220),.05,400,.05,400,.01],bounds=([-300,-300,0,25,0,25,0,200,0,200,-.12],[300,300,.4,110,.4,350,.3,1500,.3,1500,.12]),x_scale=[30,30,.03,30,.03,30,.03,200,.03,200,.03],max_nfev=60); b=min(b,2*r.cost)
    return b
J=[(ka,kb,cl) for cl in(0,1) for ka,kb in((0,0),(1.9,0),(20,20),(30,30),(33,33),(40,40),(50,50),(50,70),(45,30),(60,30))]
with cf.ProcessPoolExecutor(8) as ex:
    for a,c in zip(J,ex.map(held,J)): print(f'  K {a[0]:4.1f} and {a[1]:4.1f}, clock {"free" if a[2] else "Gaia"}: chi2 {c:.0f}')
