"""One model for all: TESS sector times (primary) and every Gaia point. Does the planet of the entry fit 2014-2026?"""
from etv import *
from gaia import rows
from scipy.optimize import least_squares
from orbitk import kep
L,s,o=run();ty,e=o[:,1],np.hypot(o[:,3],.5);oc=o[:,2]
tg,yg,eg,_=rows();m=np.median(yg);yg,eg=yg/m,np.hypot(eg/m,.003);pg=phase(tg)
def curve(t,q,kind):     # seconds; q: a, b, [c quadratic], K, P(yr), e, w, phase
    x=(t-2900)/1000;f=q[0]+q[1]*x
    if 'q' in kind:f=f+q[2]*x*x
    if 'p' in kind:
        K,Pp,ec,w,ph=q[3:8];nu=kep(2*np.pi*((t-1600)/365.25/Pp+ph),ec);f=f+K*((1-ec*ec)/(1+ec*np.cos(nu))*np.sin(nu+w)+ec*np.sin(w))
    if 'c' in kind:f=f+np.where(t<q[2]*1000,q[3]*(q[2]*1000-t)/1000,0)      # one sudden change of period
    return f
def gres(h,f):u=pg-f/P/86400;v=np.where(abs(u)<.12,u/h[4],u);z=np.clip(s(v),.01,9);c=np.cos(2*np.pi*u);return (yg-h[0]*z**h[1]*(1+h[2]*c+h[3]*np.cos(4*np.pi*u)))/eg
H=[1,.73,0,0,1.03]
def fit(kind,gaia=True,emax=.0,pr=(3,12)):
    n={'p':8,'pq':8,'l':2,'q':3,'c':4}[kind];best=None;rg=np.random.default_rng(1)
    def full(x):
        q=x[:n].copy()
        if kind=='p':q[2]=0
        return q
    r=lambda x:np.r_[(oc-curve(ty,full(x),kind))/e,gres(x[n:],curve(tg,full(x),kind)) if gaia else 0*x[n:]]
    for k in range(1 if n<4 else 40):
        q=np.r_[0,0,np.zeros(max(0,n-2))]
        if n==8:q=np.r_[0,0,0,rg.uniform(4,20),rg.uniform(*pr),rg.uniform(0,max(emax,1e-6)),rg.uniform(0,6.28),rg.random()]
        if kind=='c':q=np.array([0,0,rg.uniform(.3,1.7),rg.uniform(0,60)])
        lo=np.r_[np.full(n,-1e4),.8,.2,-.2,-.2,.9];hi=np.r_[np.full(n,1e4),1.2,2,.2,.2,1.15]
        if n==8:lo[3:8]=[0,pr[0],-1e-9,-99,-99];hi[3:8]=[400,pr[1],emax+1e-6,99,99]
        if kind=='c':lo[2],hi[2]=-.05,2.3
        try:z=least_squares(r,np.r_[q,H],bounds=(lo,hi),x_scale=np.r_[[5]*2,[5]*(n-2) if n<8 else [5,3,.5,.1,.3,.05],.01,.1,.01,.01,.01],max_nfev=150)
        except ValueError:continue
        if best is None or z.cost<best.cost:best=z
    return best,full(best.x),n
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('no change','l',True,0,None),('steady change (parabola)','q',True,0,None),('planet, circular, 3-12 yr','p',True,.0,(3,12)),('planet, any ellipse, 3-12 yr','p',True,.9,(3,12)),('one companion, any ellipse, 3-60 yr','p',True,.95,(3,60)),('planet, circular + parabola','pq',True,.0,(3,12)),('planet, ellipse + parabola','pq',True,.9,(3,12)),('one sudden change of period','c',True,0,None),('TESS ONLY planet, circular','p',False,.0,(3,12)),('TESS ONLY planet, ellipse','p',False,.9,(3,12)),('TESS ONLY parabola','q',False,0,None)]
    with Pool(9) as p:R=p.starmap(fit,[(k,g,em,pr or (3,12)) for _,k,g,em,pr in J],chunksize=1)
    H0=min(R[6][0].cost,R[4][0].cost)
    for (nm,k,g,em,pr),(z,q,n) in zip(J,R):
        a=(((oc-curve(ty,q,k))/e)**2).sum();h=least_squares(lambda h:gres(h,curve(tg,q,k)),H).x if not g else z.x[n:];b=(gres(h,curve(tg,q,k))**2).sum();cy=curve(np.array([0,365,730,1095,1460,1825.]),q,k);print('%-38s TESS chi2 %6.1f (10) Gaia %6.1f (88) sum %.1f'%(nm,a,b,a+b),np.round(q,2),'| predicts 2015..2020:',np.round(cy,0))
