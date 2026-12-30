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
