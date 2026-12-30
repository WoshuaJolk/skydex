"""Local fit of two NIRCam directions and rates, with light travel time."""
from physical import basis,motion,sec,norm
import orbit as solar
import pandas as pd,numpy as np
from scipy.optimize import least_squares
from scipy.linalg import solve_triangular
T=solar.T
cday=173.1446326846693
mu=.00029631
class Trial:
    def __init__(self,est,C):
        self.est=est;self.C=C
        self.white=solve_triangular(np.linalg.cholesky(C),np.eye(len(C)),lower=True)
        t=est.tdb.to_numpy()
        self.t=t;self.dt=.04
        tt=(t[:,None]+np.array([-.04,0,.04])/24).ravel()
        ss=motion()(tt)
        self.path=lambda z:solar.pred(z,tt,ss)
        self.H,self.E,self.N=solar.axes(est.ra.to_numpy(),est.de.to_numpy())
        self.meas=est[['ve','vn']].to_numpy()
        self.basis=basis(est.ra.iloc[0],est.de.iloc[0])
        self.ob=motion()(self.t[0])
        self.ov=motion().derivative()(self.t[0])
    def state(self,x):
        e,n,ve,vn,r,v=x
        # Trial parameters are offsets and apparent motion changes, Web range
        # and barycentric line-of-sight speed. Transform to barycentric state.
        u=self.basis[0]+np.array([e,n])@self.basis[1:]/sec
        P=self.ob+r*u
        vel=self.ov+r*24/sec*((self.meas[0]+[ve,vn])@self.basis[1:])
        H=P/norm(P)
        dr=(v-H@vel)/(H@u+v/cday)
        vel=(vel+dr*u)/(1.-dr/cday)
        dt=T-self.t[0]+r/cday
        return np.r_[P+vel*dt-.5*mu*P/norm(P)**3*dt**2,vel]
    def err(self,z):
        y=self.path(z).reshape(-1,3,3)
        u=y[:,1]-self.H
        v=(y[:,2]-y[:,0])/(2*self.dt)
        k=np.column_stack([(u*self.E).sum(1),(u*self.N).sum(1),(v*self.E).sum(1),(v*self.N).sum(1)])*sec
        k[:,2:]-=self.meas
        return k
    def flatten(self,z):return self.white@self.err(z).ravel()
    def optimize(self,r=None,v=0.):
        n=5 if r is None else 4
        x0=np.array([0.,0.,-.005,.0,36 if r is None else r,v])
        f=lambda x: self.flatten(self.state(np.r_[x,x0[n:]]))
        h=np.array([.0004,.0004,.0001,.0001,.002])[:n]
        def jac(x):return np.stack([(f(x+e)-f(x-e))/(2*eps) for e,eps in zip(np.diag(h),h)],axis=-1)
        q=least_squares(f,x0[:n],jac=jac,max_nfev=22,x_scale='jac',ftol=1e-9,xtol=1.e-11)
        x=np.r_[q.x,x0[n:]];z=self.state(x)
        return dict(rho=x[4],v=v,chi=float(q.fun@q.fun),raw=self.err(z),x=x,z=z,el=elements(z),cov=np.linalg.inv(q.jac.T@q.jac))
def grid(q,full=False):
    results=[]
    for r in np.linspace(17,64,95):
        # Velocity limits on a physically bound orbit.
        for v in ([0.,-.001,.001,-.002,.002,-.003,.003,-.004,.004] if full else [0.]):
            x=q.optimize(r,v)
            results.append([r,v,x['chi'],*x['el'],*x['z'],*x['x'][:4]])
    return pd.DataFrame(results,columns='rho rad chi R a e peri inc esc x y z u v w east north ve vn'.split())
def elements(z):
    p=z[:3];v=z[3:]
    R=np.linalg.norm(p);vv=np.dot(v,v);ang=np.cross(p,v)
    evec=np.cross(v,ang)/solar.mu.sum()-p/R
    a=1./(2./R-vv/solar.mu.sum());e=np.linalg.norm(evec)
    q=(ang@ang)/(solar.mu.sum()*(1.+e))
    inc=np.rad2deg(np.arccos(np.clip(ang@np.array([0,-.397777156,.917482062])/np.linalg.norm(ang),-1,1)))
    return R,a,e,q,inc,np.sqrt(vv*R/(2.*solar.mu.sum()))
def main():
    trial=Trial(pd.read_csv('phasefit.csv'),pd.read_csv('cov.csv').values)
    x=trial.optimize()
    print('zero radial velocity optimum',x['rho'],'au, chi-square',x['chi'])
    return trial,x
if __name__=='__main__':
    trial,_=main()
    grid(trial,True).to_csv('recomputed-grid.csv',index=False)
