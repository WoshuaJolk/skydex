"""DE440-based least-squares differential correction on individual ITF measurements."""
from solar import *
from scipy.optimize import leastsq

import time,sys,warnings
L=173.14463267
mu=gmasses.sum()
# Planet epoch grid reused across all fits. Increase resolution for verification.
class Fixed(Motion):
    data={}
    def __init__(self,t,obs,step=12.,anch=None):
        lo0=46000.
        if step not in Fixed.data:
            tm=np.arange(lo0,62000+step,step/2.)
            Fixed.data[step]=np.ascontiguousarray(np.stack([eph[0,p].compute(tm+2400000.5).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1).reshape(len(tm),27))
        i=int(np.floor(((np.min(t) if anch is None else anch)-lo0)/step))
        self.T=lo0+i*step;self.step=step
        self.t=np.ascontiguousarray(np.array(t)-self.T,dtype='f8');self.obs=np.ascontiguousarray(obs,dtype='f8')
        self.lo=int(np.floor(min(self.t.min()-7.,0.)/step));self.hi=int(np.ceil(max(self.t.max()+1.,0.)/step))
        self.planets=Fixed.data[step][2*(i+self.lo):2*(i+self.hi)+1]
        assert len(self.planets)==2*(self.hi-self.lo)+1
def propagate0(z,dt):
    p=z[:3];v=z[3:]
    a=-mu*p/(p@p)**1.5
    m=p+v*(dt/2)+a*(dt*dt/8)
    b=-mu*m/(m@m)**1.5
    return np.r_[p+dt*v+dt*dt*(a+2*b)/6,v+dt*b]
def elements(z):
    p=z[:3];v=z[3:]
    R=np.linalg.norm(p);vv=np.dot(v,v);ang=np.cross(p,v)
    evec=np.cross(v,ang)/mu-p/R
    a=1./(2./R-vv/mu);e=np.linalg.norm(evec)
    q=(ang@ang)/(mu*(1.+e))
    inc=np.rad2deg(np.arccos(np.clip(ang@np.array([0,-.397777156,.917482062])/np.linalg.norm(ang),-1,1)))
    return R,a,e,q,inc,np.sqrt(vv*R/(2.*mu))
def adjust(path,z0,hh,ee,nn,sig,prior=None,maxfev=55):
    span=np.ptp(path.t)
    if prior is None:prior=span<240.
    o=hh[0];B=np.stack([ee[0],nn[0],o])
    # Tangential and line-of-sight initial scales.
    r0=np.linalg.norm(z0[:3])
    scale=max(.0002,r0/sec*5.)
    ds=np.array([scale,scale,max(.02,.003*r0)])
    vs=np.array([max(scale/span,2.e-7)]*2+[.0005])
    def vector(p):
        return z0+np.concatenate([(p[:3]*ds)@B,(p[3:]*vs)@B])
    def resid(p,output=False):
        z=vector(p)
        dv=path.path(z)-hh
        r=np.stack([np.sum(dv*ee,axis=1),np.sum(dv*nn,axis=1)],axis=1)*sec
        if output:return z,r
        e=(r/sig[:,None]).ravel()
        if prior:
            speed2=np.dot(z[3:],z[3:])*np.linalg.norm(z[:3])/(2*mu)
            e=np.append(e,[(z[3:]@o)/.0022,max(0.,speed2-.99)*100.])
        return e
    p,_,inf,_,ier=leastsq(resid,np.zeros(6),full_output=True,epsfcn=3.e-11,maxfev=maxfev,ftol=2.e-7,xtol=1.e-8)
    y,r=resid(p,True)
    return y,r,inf['nfev'],ier
