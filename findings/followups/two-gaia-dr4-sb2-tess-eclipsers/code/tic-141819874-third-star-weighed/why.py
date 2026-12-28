"""Gaia's published pair orbit: K 68.1+-2.1 85.7+-1.6, e .011, gof 23.6, 28 of 28 visits. Can its own velocities reproduce it?"""
from tripl import *
import pandas as pd,glob
s=pd.read_csv(glob.glob('rv_*.csv')[0]);ts=s.obs_time_rv.values-1802.5;vs=s.radial_velocity.values;es=s.radial_velocity_error.values
F2=lambda c,n:(4.5*n)**.5*((c/n)**(1/3)+2/9/n-1)
from delay import kep as _k
def orb(t,p):
    ec=np.clip(np.hypot(p[3],p[4]),0,.9);w=np.arctan2(p[4],p[3]);return kep(t,P,ec,w,T0+P*p[5])
def go(nm,t,a,ea,b,eb,outer=None):
    o=0 if outer is None else outer*kep(t,G['P'],G['e'],G['w'],G['tp']);best=None
    for ph in np.arange(0,1,.125):
        f=lambda p:np.r_[(p[2]+p[0]*orb(t,p)+o-a)/ea,(p[2]-p[1]*orb(t,p)+o-b)/eb];r=least_squares(f,[80,80,-16,.01,.01,ph],x_scale=[1,1,1,.02,.02,.05])
        if best is None or r.cost<best.cost:best=r
    p=best.x;K=sorted(abs(p[:2]));e=np.hypot(p[3],p[4]);m=1.0361e-7*(K[0]+K[1])**2*P*(1-e*e)**1.5;print('%-52s visits %d K %.1f %.1f e %.3f gof %.1f min masses %.3f %.3f'%(nm,len(t),*K,e,F2(2*best.cost,2*len(t)-6),m*K[1],m*K[0]))
c=np.r_
go('19 split, right order',T,A,EA,B,EB);go('19 split, as listed',T,v1,e1,v2,e2)
go('19 split + 9 blended used twice',c[T,ts],c[A,vs],c[EA,es],c[B,vs],c[EB,es]);go('same, as listed',c[T,ts],c[v1,vs],c[e1,es],c[v2,vs],c[e2,es])
go('19 split, right order, star 3 pull taken out',T,A,EA,B,EB,17.07);go('28, star 3 pull taken out',c[T,ts],c[A,vs],c[EA,es],c[B,vs],c[EB,es],17.07)
