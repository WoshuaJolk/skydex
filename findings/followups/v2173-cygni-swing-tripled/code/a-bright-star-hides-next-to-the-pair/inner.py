"""With the neighbour in the model: is there the 85.9-day orbit asked for by the TESS dip times? And any other short orbit?"""
from fov import *
g=addfov(target(),'EA.dat');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;v=g['fov'];ex=.1;w=1/np.hypot(g['s'],ex);tb=bt(g)+17000
def cols(p):d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);return d,np.c_[B(g,2),(v>0)*d*d/1e3,(v<0)*d*d/1e3]
def solve(y,M=None,x0=(-38,8,3,0)):
    def f(p,ret=0):
        d,A=cols(p);A=A if M is None else np.c_[A,M];q=orbit.lsq(A,y-d*u,w)[0];r=y-d*u-A@q;return (r,q) if ret else r*w
    b=least_squares(f,x0,x_scale=[10]*4,max_nfev=30);r,q=f(b.x,1);return 2*b.cost,b.x,q,r
def anom(m,e):
    x=m+e*np.sin(m)
    for _ in range(30):x=x-(x-e*np.sin(x)-m)/(1-e*np.cos(x))
    return x
def orb(P3,e,ph):
    E=anom((2*np.pi*((tb-20000)/P3-ph)+np.pi)%(2*np.pi)-np.pi,e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
c0,x0,q0,r0=solve(g['y']);print('neighbour only: chi2 %.0f, n %d, rms %.2f'%(c0,len(t),r0.std()));K=np.sqrt(c0/(len(t)-13))
# orbit from the entry's own fit of dip_times.csv
d=pd.read_csv('par/dip_times.csv');T=d.time.values
def dip(p):
    E=anom((2*np.pi*((T-20000)/p[0]-p[2])+np.pi)%(2*np.pi)-np.pi,p[1]);A=np.c_[np.cos(E)-p[1],np.sqrt(1-p[1]**2)*np.sin(E)];q=np.linalg.lstsq(A,d.orbit_fit.values,rcond=None)[0];return A@q-d.orbit_fit.values,q
b=min((least_squares(lambda p:dip(p)[0],[85.9,.4,h],x_scale=[.1,.1,.05]) for h in np.arange(0,1,.1)),key=lambda z:z.cost);P3,e,ph=b.x;q=dip(b.x)[1];asini=np.hypot(*q)/499.005;print('entry orbit: P %.2f e %.2f, line-of-sight size %.3f au, rms to its table %.2f s'%(P3,e,asini,np.sqrt(np.mean(b.fun**2))))
X,Y=orb(P3,e,ph);M=np.c_[S*X,C*X,S*Y,C*Y];c1,x1,q1,_=solve(g['y'],M);print('with 85.9 d orbit, free shape: chi2 %.0f'%c1,'terms',q1[-4:].round(3))
# fixed physics: line-of-sight terms known; unknown node O and inclination i. pair's sky orbit x (1-share)
plx=2.90
w1=np.arctan2(q[0],q[1]) # z = a sin i (X sin w + Y cos w)
def sky(i,O,f):
    a=asini/np.sin(i)*plx*f;A=a*(np.cos(w1)*np.cos(O)-np.sin(w1)*np.sin(O)*np.cos(i));Bb=a*(np.cos(w1)*np.sin(O)+np.sin(w1)*np.cos(O)*np.cos(i));F=a*(-np.sin(w1)*np.cos(O)-np.cos(w1)*np.sin(O)*np.cos(i));G=a*(-np.sin(w1)*np.sin(O)+np.cos(w1)*np.cos(O)*np.cos(i));return C*(A*X+F*Y)+S*(Bb*X+G*Y)
from itertools import product
for f in(1,.6,.4,.2):
    best=min((solve(g['y']-sky(np.radians(i),np.radians(O),f),x0=x0)[0],i,O) for i,O in product((25,40,60,80,100,120,140,155),range(0,360,30)));print('entry orbit, wobble reaching the light centre x%.1f (at least %.2f mas): best chi2 %.0f at i %d node %d; change %+.0f, in errors %+.1f'%(f,asini*plx*f,best[0],best[1],best[2],best[0]-c0,np.sign(best[0]-c0)*np.sqrt(abs(best[0]-c0))/K),flush=True)
# recovery: fakes
R=np.random.default_rng(3);res=q0;D,A=cols(x0);mod=D*u+A@q0;sig=np.hypot(g['s'],ex)*K;n0=[];
for f in(0,.6,.4,.2):
    o=[]
    for _ in range(40):
        z=mod+R.normal(0,sig)+(sky(np.arccos(R.uniform(-.9,.9)),R.uniform(0,6.28),f) if f else 0);a=solve(z,x0=x0)[0];o.append(a-solve(z,M,x0=x0)[0])
    print('fakes x%.1f: chi2 drop median %.0f, 5%% %.0f, 95%% %.0f'%(f,np.median(o),*np.quantile(o,(.05,.95))),flush=True)
print('real drop %.0f'%(c0-c1))
