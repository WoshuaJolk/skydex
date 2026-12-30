"""All data together: Gaia 2014-2020, ZTF 2018-2025, Pan-STARRS 2010-2015. Models: constant clock, steady rate, cubic, a wide companion of 10 to 40 years with a constant clock"""
from fit import *
import sys
from psi import PSI
def load(img='mean'):     # Pan-STARRS: 'catalogue', 'images' (own photometry) or 'mean' of both. The two differ by 0.012 per exposure, so at least that much error is used
    S,PC=sets();S=clean(S);PC=clean(PC,.012);PI=clean(PSI(C),.012)
    if img=='catalogue':return S,PC
    if img=='images':return S,PI
    o={}
    for b in 'grizy':
        c,i=PC.get('P'+b),PI.get('I'+b)
        if i is None:o['M'+b]=c;continue
        m=[(k,int(np.argmin(abs(c[0]-t)))) for k,t in enumerate(i[0]) if abs(c[0]-t).min()<5/86400];x,y=np.array(m).T;ci=i[1]/np.median(i[1][x]);cc=c[1]/np.median(c[1][y])
        R=[(i[0][k],(ci[k]+cc[j])/2,(i[2][k]+c[2][j])/2) for k,j in m]+[(i[0][k],ci[k],i[2][k]) for k in range(len(ci)) if k not in x]+[(c[0][k],cc[k],c[2][k]) for k in range(len(cc)) if k not in y];o['M'+b]=tuple(np.array(R).T)
    return S,o
def amp(q,S,h1):return None
def resid(delay,S,PS,h1=True,share=True):
    """delay(t) -> cycles. Pan-STARRS bands: free level, double wave as in ZTF r (they are too few for own shapes)"""
    r=[];a=None
    for n in S:
        x,c=lin(*S[n],delay(S[n][0]),h1);r.append(x)
        if n=='zr':a=c[1:]/c[0]
    for n,(t,y,e) in PS.items():
        p=2*np.pi*delay(t);m=1+a[0]*np.cos(2*p)+a[1]*np.sin(p)+a[2]*np.cos(p);w=1/e**2;k=(w*m*y).sum()/(w*m*m).sum();r.append((y-k*m)/e)
    return np.concatenate(r)
def go(S,PS,kind,starts,PB=None):
    def dl(x):
        def f(t):
            q=[x[0],x[1],x[2] if kind in('rate','cubic') else 0.];u=cyc(t,q);y=(t-TR)/365.25
            if kind=='cubic':u=u-x[3]*(y/8)**3/(P0*86400)
            if kind=='wide':w=2*np.pi/PB;u=u-(x[2]*np.sin(w*y)+x[3]*np.cos(w*y))/(P0*86400)
            return u
        return f
    n={'const':2,'rate':3,'cubic':4,'wide':4}[kind];sc=[5,.005]+{'const':[],'rate':[1],'cubic':[1,5],'wide':[10,10]}[kind];best=None
    for s in starts:
        z=least_squares(lambda x:resid(dl(x),S,PS),s[:n],x_scale=sc,max_nfev=60)
        if best is None or z.cost<best.cost:best=z
    return best,dl(best.x)
def report(img):
    S,PS=load(img);ST=[(a,b,c,0.) for a in(-250,-150,-50,50,150,250) for b in(1.,2.,3.) for c in(-4.,-8.)]
    z,_=go(S,{},'rate',ST);S=scale(S,z.x);z0,_=go(S,{},'rate',[tuple(z.x)+(0,)]);V=np.linalg.inv(z0.jac.T@z0.jac);print('Gaia + ZTF: rate %.2f +- %.2f'%(z0.x[2],V[2,2]**.5));N=sum(len(v[0]) for v in S.values())
    z,_=go(S,PS,'rate',ST);nP=sum(len(v[0]) for v in PS.values());r=z.fun[N:];s=max(1,np.sqrt(np.sum(r**2)/(nP-len(PS))));PS={n:(t,y,e*s) for n,(t,y,e) in PS.items()};print('Pan-STARRS',{n:len(v[0]) for n,v in PS.items()},'errors x %.2f'%s)
    z,f=go(S,PS,'rate',[tuple(z.x)+(0,)]+ST[:8]);V=np.linalg.inv(z.jac.T@z.jac);c0=2*z.cost;print('ALL: rate %.2f +- %.2f, chi2 %.1f of %d'%(z.x[2],V[2,2]**.5,c0,N+nP));q=z.x
    zc,fc=go(S,PS,'const',ST);print('constant clock: chi2 +%.1f'%(2*zc.cost-c0));z3,_=go(S,PS,'cubic',[tuple(q)+(0.,)]);v=np.linalg.inv(z3.jac.T@z3.jac);print('with a change of the rate: chi2 %.1f, rate %.2f +- %.2f, cubic %.1f +- %.1f s at 8 years'%(2*z3.cost-c0,z3.x[2],v[2,2]**.5,z3.x[3],v[3,3]**.5))
    for d in(-4.81,-6.69,-8.08,-8.25,-3.96,-7.0):
        g=lambda x:(lambda t:cyc(t,[x[0],x[1],d]));b=min((least_squares(lambda x:resid(g(x),S,PS),s[:2],x_scale=[5,.005]).cost for s in [tuple(q)]+ST[:18:2]));print('   rate fixed %.2f: chi2 +%.1f'%(d,2*b-c0))
    for PB in(10,12,15,20,25,30,40,60):
        w,_=go(S,PS,'wide',[(q[0]+a,q[1]+b,x,y) for a in(-40,40) for b in(-.01,.01) for x,y in((0,A) for A in(-60,60,-200,200))],PB);print('   constant clock + wide companion of %d yr: chi2 %+.1f, half swing %.0f s'%(PB,2*w.cost-c0,np.hypot(*w.x[2:4])))
    return S,PS,q
if __name__=='__main__':report(sys.argv[1] if len(sys.argv)>1 else 'mean')
