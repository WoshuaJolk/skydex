"""Eclipse delay against the size of Gaia's light orbit, with the three-body terms as free waves."""
import numpy as np,pandas as pd
from mass import *
rng=np.random.default_rng(3);S=1.591385,.010787;PLX=2.929521+.050689,.00836;INC=75.9974,.4078   # parallax with the Gaia DR4 offset
def exp(p,pe,n=20000):return rng.normal(*S,n)/rng.normal(p,pe,n)*np.sin(np.radians(rng.normal(*INC,n)))*499.0048
T=T[T.inlier];t=T.t_mid.values;y=T.obs_oc_s.values;er=np.hypot(T.err_s.values,3);sec=T.secondary.values.astype(float)
FLAT=(Pi**2/(2*np.pi*Po))*.327*(1-e*e)**-1.5*86400     # size of the three-body term for one common plane, s
def run(tilt,free,m=None):
    """tilt: angle between the two orbits (deg), None = no three-body terms. The two waves at half the outer period are free."""
    w=er if m is None else np.where(m>0,er/np.sqrt(np.maximum(m,1)),1e6)
    def f(x,full=0):
        P,Tp,ec=x if free else (Po,x[1],e);v=outer(t,P,Tp,ec);M=2*np.pi*(t-Tp)/P;c=[(1-ec**2)/(1+ec*np.cos(v))*np.sin(v),(1-ec**2)/(1+ec*np.cos(v))*np.cos(v),np.ones(len(t)),sec,(t-3000)/1000];y2=y
        if tilt is not None:
            d=np.mod(v-M+np.pi,2*np.pi)-np.pi+ec*np.sin(v);y2=y-FLAT*(1.5*np.cos(np.radians(tilt))**2-.5)*d;c+=[np.sin(2*v)+ec*np.sin(v)+ec/3*np.sin(3*v),np.cos(2*v)+ec*np.cos(v)+ec/3*np.cos(3*v)]
        X=np.array(c).T;q=np.linalg.lstsq(X/w[:,None],y2/w,rcond=None)[0];r=(y2-X@q)/w
        return (q,r) if full else np.r_[r,(x[1]-To)/5.7,(x[0]-420.80)/.36,(x[2]-e)/.02]
    r=least_squares(f,[Po,To,.1535],x_scale=[1,5,.02]);q,z=f(r.x,1);return np.hypot(q[0],q[1]),np.degrees(np.arctan2(q[1],q[0])),(z**2).sum(),r.x,q
if __name__=='__main__':
    D=exp(*PLX);O=exp(1000/335.55,.01);print('expected delay if the third star is dark: %.1f +- %.1f s (parallax fitted with the orbit, offset removed), %.1f s (335.55 pc)'%(D.mean(),D.std(),O.mean()));print('size of the three-body term %.1f s'%FLAT);ss=T.sector.unique()
    for tilt,free in((None,0),(None,1),(0,0),(0,1),(7,1),(15,1),(30,1),(40,1)):
        a,w,c,x,q=run(tilt,free);J=[]
        for s in ss:J.append(run(tilt,free,(T.sector!=s).values*1.)[0])     # leave out one sector at a time
        J=np.array(J);je=np.sqrt((len(J)-1)/len(J)*((J-J.mean())**2).sum());z=a/D;sg=np.hypot(z.std(),je/D.mean());print('tilt',tilt,'shape free' if free else 'shape of Gaia','delay %.1f +- %.1f s (one sector left out %.1f..%.1f) angle %.0f chi2 %.0f'%(a,je,J.min(),J.max(),w,c),'orbit',x.round(3),'waves',q[5:].round(1),'ratio %.3f +- %.3f  light %.1f +- %.1f %%'%(z.mean(),sg,100*(1-1/z.mean())*.327,100*sg*.327))
