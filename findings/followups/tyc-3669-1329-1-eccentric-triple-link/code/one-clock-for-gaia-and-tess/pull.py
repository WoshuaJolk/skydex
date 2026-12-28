"""Same clock with the direct pull of the bright star added (coplanar, circular pair): delay = A*light travel + B*0.6 min*(true minus mean anomaly).
Gaia shape: TESS dips scaled + free smooth waves that are symmetric about mid-eclipse."""
import tess
from tess import *
from scipy.optimize import minimize
c0,D=times('main');_,Dalt=times('alt');o0=orb('tyc');t,f,e=prep('g',8)
g_=np.linspace(0,1,2001);PHI=g_[(H(g_,14)@c0).argmin()]
Bunit=.5726115**2/o0['P']*1440/2/np.pi*(1/1.958)*(1-o0['e']**2)**-1.5   # minutes per radian, bright star = 0.511... of all mass
def nuM(t,o):
    E=kep(2*np.pi*(t-o['T'])/o['P'],o['e']);nu=2*np.arctan2(np.sqrt(1+o['e'])*np.sin(E/2),np.sqrt(1-o['e'])*np.cos(E/2));M=E-o['e']*np.sin(E);return nu-M
def gr(d):
    ph=(t-d/1440-2900)/P0;q=H(ph,14)@c0-1;x=2*np.pi*(ph-PHI);A=np.c_[np.ones(len(t)),q,np.cos(x),np.cos(2*x),np.cos(4*x)]/e[:,None];p=np.linalg.lstsq(A,f/e,rcond=None)[0];return f/e-A@p,p
class M_:
    def __init__(s,o,DD=D,fl=.25,use='gt'):s.o=o;s.D=DD;s.y=DD.oc.values;s.er=np.hypot(DD.err.values,fl);s.tt=DD.t.values;s.L=(z1(s.tt,o),nuM(s.tt,o)*Bunit);s.G=(z1(t,o),nuM(t,o)*Bunit);s.use=use
    def chi(s,x,A,B):
        r=((s.y-x[0]-x[1]*(s.tt-2900)/1000-A*s.L[0]-B*s.L[1])/s.er) if 't' in s.use else np.zeros(1);q=gr(x[0]+x[1]*(t-2900)/1000+A*s.G[0]+B*s.G[1])[0] if 'g' in s.use else np.zeros(1);return r@r+(q@q)/S2
    def fit(s,free,A=0,B=0):
        V=np.c_[np.ones(len(s.y)),(s.tt-2900)/1000]/s.er[:,None];x0=np.linalg.lstsq(V,(s.y-A*s.L[0]-B*s.L[1])/s.er,rcond=None)[0];best=None
        fu=lambda p:s.chi(p[:2],*( (p[2],p[3]) if free=='AB' else (p[2],B) if free=='A' else (A,p[2]) if free=='B' else (A,B)))
        for d in(-1.5,0,1.5):
            st=[x0[0],x0[1]+d]+({'AB':[A,B],'A':[A],'B':[B],'':[]}[free]);r=minimize(fu,st,method='Nelder-Mead',options=dict(xatol=.003,fatol=.01,maxiter=700,maxfev=700,initial_simplex=np.array([st]+[[v+(1. if i==j else 0) for j,v in enumerate(st)] for i in range(len(st))])))
            if best is None or r.fun<best.fun:best=r
        return best
S2=1.;s0=minimize(lambda x:(gr(x[0]+x[1]*(t-2900)/1000-3.4*z1(t,o0))[0]**2).sum(),[0,-7.],method='Nelder-Mead');S2=s0.fun/(len(t)-7)
def err(m,free,b,i):   # 1 sigma from profile
    h=1.;v=b.x[i]+h
    if free=='A':c=m.fit('',A=v,B=m.B0).fun
    return h/np.sqrt(max(c-b.fun,1e-6))
def job(k):
    p=dict(o0);p['T']=o0['T']+o0['P']*k/36;m=M_(p);return k,m.fit('',A=-3.44,B=1.).fun
if __name__=='__main__':
    print('Gaia chi2/dof with free smooth waves %.2f; pull unit %.2f min/rad, half-size of pull curve %.2f min; light half-size expected 3.44'%(S2,Bunit,np.ptp(nuM(np.linspace(0,170,2000),o0))/2*Bunit))
    for nm,DD in(('SPOC',D),('QLP',Dalt)):
        for use in('t','gt'):
            m=M_(o0,DD,use=use);n=m.fit('').fun;p=m.fit('',A=-3.44,B=1).fun;l=m.fit('',A=-3.44).fun;a=m.fit('A',A=-3.4,B=1);a0=m.fit('A',A=-3.4);b=m.fit('AB',A=-3.4,B=1);rv=m.fit('',A=3.44,B=1).fun;m.B0=1;ea=err(m,'A',a,2)
            print(nm,use,'chi2: no delay %.1f | light only, fixed %.1f | light + pull, nothing free %.1f | reversed %.1f || A free no pull %.2f (%.1f) | A free with pull %.2f +- %.2f (%.1f) | both free A %.2f B %.2f (%.1f)'%(n,l,p,rv,a0.x[2],a0.fun,a.x[2],ea,a.fun,b.x[2],b.x[3],b.fun),flush=True)
    from multiprocessing import Pool
    with Pool(9) as pp:r=pp.map(job,range(36))
    print('fixed prediction started at 36 dates (4.7 d steps):',' '.join('%.0f'%x[1] for x in r))
