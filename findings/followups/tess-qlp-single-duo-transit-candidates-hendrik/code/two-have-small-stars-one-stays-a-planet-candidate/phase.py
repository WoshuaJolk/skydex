"""TIC 435235950: orbit from velocities alone (any phase, any shape), then where the dips fall"""
import numpy as np
from scipy.optimize import least_squares
from rvfit import rv
d=rv('2813440493572665088');d=d[d.rv_validity_flag];t,v,e=d.t.values,d.v.values,d.e.values
def kep(p,t):
    P,h,k,l,K,g=p;ec=np.hypot(h,k);om=np.arctan2(k,h);M=2*np.pi*(t-1000)/P+l-om;E=M+ec*np.sin(M)
    for _ in range(50):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2));return g+K*(np.cos(nu+om)+ec*np.cos(om))
def fit(v,P0=(36.1,36.23,36.35),fixP=None):
    b=None
    for P in(P0 if fixP is None else(fixP,)):
        for l in np.arange(0,6.3,1.05):
            for h,k in((0,0),(.3,0),(-.3,0),(0,.3),(0,-.3)):
                lo=[P-.4,-.6,-.6,-10,0,-60];hi=[P+.4,.6,.6,17,80,40]
                if fixP:lo[0],hi[0]=P-1e-6,P+1e-6
                r=least_squares(lambda p:(kep(p,t)-v)/e,[P,h,k,l,15,-10],bounds=(lo,hi),x_scale=[.05,.2,.2,1,5,3])
                if b is None or r.cost<b.cost:b=r
    return b
def conj(p):
    """times when the companion is in front (velocity falls through the mean) and behind"""
    P,h,k,l,K,g=p;ec=np.hypot(h,k);om=np.arctan2(k,h);o=[]
    for f in(np.pi/2-om,-np.pi/2-om):
        E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f/2));o.append(1000+P*((E-ec*np.sin(E)+om-l)/(2*np.pi)))
    return o
for f in(None,725.4974/20):
    b=fit(v,fixP=f);p=b.x;J=np.linalg.inv(b.jac.T@b.jac+1e-12*np.eye(6));print('period',f,'chi2 %.1f'%(2*b.cost),'P %.3f+-%.3f e %.2f om %.0f K %.1f+-%.1f gamma %.1f'%(p[0],J[0,0]**.5,np.hypot(p[1],p[2]),np.degrees(np.arctan2(p[2],p[1])),p[4],J[4,4]**.5,p[5]));P=p[0];a,c=conj(p)
    for T in(2850.5608,3576.0582):print('   dip %.2f: phase after "companion in front" %.3f, after "companion behind" %.3f'%(T,((T-a)/P+.5)%1-.5,((T-c)/P+.5)%1-.5))
# circular, sign free, period fixed to every allowed one
S=725.4974;w=e**-2.;o=[]
for n in range(1,29):
    x=2*np.pi*(t-2850.5608)/(S/n);A=np.c_[np.ones(len(t)),np.sin(x),np.cos(x)];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*v));o.append(((w*(v-A@c)**2).sum(),n,S/n,c,np.sqrt(np.diag(C))))
for q in sorted(o,key=lambda r:r[0])[:5]:print('circular free phase 1/%d P %.3f chi2 %.1f'%(q[1],q[2],q[0]),'sin %.1f+-%.1f cos %.1f+-%.1f'%(q[3][1],q[4][1],q[3][2],q[4][2]))
