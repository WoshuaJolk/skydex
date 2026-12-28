from geom import *
from pathlib import Path
import ctypes as c
gmasses=pd.read_csv('DE440.csv').GM.to_numpy().copy()
base=Path(__file__).resolve().parent
lib=c.CDLL(str(base/'engine.so'))
double=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
go=lib.integrate;go.argtypes=[double,c.c_double,c.c_int,c.c_int,double,double,c.c_int,double,double,double];go.restype=None
class Motion:
 def __init__(self,T,t,obs,step=8):
    self.T=T;self.step=step;self.t=np.ascontiguousarray(np.array(t)-T,dtype='f8');self.obs=np.ascontiguousarray(obs,dtype='f8')
    self.lo=int(np.floor(min(self.t.min()-6,0.)/self.step));self.hi=int(np.ceil(max(self.t.max()+5,0.)/self.step))
    jt=T+2400000.5+np.arange(2*self.lo,2*self.hi+1)*self.step/2
    self.planets=np.stack([eph[0,p].compute(jt).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1).reshape((len(jt),27)).copy()
 def path(self,z):
    dest=np.empty_like(self.obs)
    go(np.ascontiguousarray(z,dtype='f8'),self.step,self.lo,self.hi,self.planets,gmasses,len(self.t),self.t,self.obs,dest)
    return dest
def ecliptic(u):
 e=unit(np.cross(np.array([0,-.397777156,.917482062]),u))
 return e,np.cross(u,e)
def make_fake(name,t,obs,ra,de,T=60815,n=2750):
 # Anchor at epoch T with isotropic sampling across the field circle. 10 percent retrograde.
 rng=np.random.default_rng(26418+sum(ord(k)*i for i,k in enumerate(name,1)))
 center=sky(np.array([float(T)]),['W84'])[1][0]
 alpha=rng.uniform(0,2*np.pi,n);rad=np.sqrt(rng.random(n))*1.14
 u=axes(ra+np.cos(alpha)*rad/np.cos(np.deg2rad(de)),de+np.sin(alpha)*rad)[0]
 r=np.exp(rng.uniform(np.log(25.),np.log(135.),n))
 r[:n//2]=rng.uniform(31,62,n//2)
 r[:n//10]=rng.uniform(135,400,n//10)
 dot=u@center;delta=np.sqrt(dot**2+r*r-center@center)-dot
 x=center+delta[:,None]*u
 east,north=ecliptic(unit(x))
 theta=np.deg2rad(rng.uniform(-45,45,n)+180*(rng.random(n)<.10))
 vc=np.sqrt(gmasses.sum()/r)[:,None]
 v=vc*(rng.uniform(.64,1.2,n)[:,None]*(east*np.cos(theta)[:,None]+north*np.sin(theta)[:,None])+unit(x)*rng.uniform(-.44,.44,n)[:,None])
 # x at nominal emission, advance to T for integration.
 dt=delta[:,None]/173.14463267
 acc=-x*gmasses.sum()/(r[:,None]**3)
 z=np.c_[x+dt*v+.5*dt*dt*acc,v+dt*acc]
 m=rng.uniform(19.25,24.,n);m[:n//6]=rng.uniform(21,22.5,n//6)
 orbits=pd.DataFrame(z,columns='x y z vx vy vz'.split());orbits['r']=r;orbits['id']=np.arange(n);orbits['mag']=m
 orbits['T']=T
 path=Motion(T,t,obs)
 coords=np.stack([path.path(zz) for zz in z])
 return orbits,coords
def injectlist(a):
 outdir=Path('seeds');outdir.mkdir(exist_ok=True)
 for name,p in a.groupby('name'):
    t,obs,_,ok=sky(p.mjd.to_numpy(),['W84']*len(p));assert ok.all()
    ini,dirs=make_fake(name,t,obs,p.ra.median(),p.dec.median())
    ini.to_csv(outdir/(name+'.csv'),index=False)
    for j,key in enumerate(p.key):
        ra,dec=ang(dirs[:,j]);a=pd.DataFrame(dict(id=ini.id,ra=ra,dec=dec,mag=ini.mag))
        a.to_csv(outdir/(key+'.csv'),index=False)
if __name__=='__main__':injectlist(pd.read_csv('choices.csv'))
