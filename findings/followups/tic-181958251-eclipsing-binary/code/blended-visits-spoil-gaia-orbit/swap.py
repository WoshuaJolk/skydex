"""Gaia's own velocities: as listed, with the two suspicious visits swapped, and left out"""
import numpy as np
from scipy.optimize import least_squares
Z=np.load('spec.npz');T=Z['T'];D=Z['D'];k=np.isfinite(D[:,0]);T,D=T[k],D[k];P,T0=4.0458068,2705.24363
def orb(p,t):
    K1,K2,a,b,g,dt=p;e=np.hypot(a,b);w=np.arctan2(b,a);nu=np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));M=2*np.pi*(t-T0-dt)/P+E-e*np.sin(E);E=M.copy()
    for _ in range(50):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));c=np.cos(nu+w)+e*np.cos(w);return g+K1*c,g-K2*c
def fit(T,v1,e1,v2,e2,s0,circ=False):
    def rs(p):
        q=np.r_[p[0],p[1],(0,0) if circ else p[2:4],p[4:]];a,b=orb(q,T);return np.r_[(v1-a)/np.hypot(e1,s0),(v2-b)/np.hypot(e2,s0)]
    B=min((least_squares(rs,[s*84,s*84,.01,.01,-11,0],x_scale=[1,1,.01,.01,1,.02]) for s in(1,-1)),key=lambda r:r.cost);x=B.x;C=np.linalg.pinv(B.jac.T@B.jac);return x,np.sqrt(np.diag(C)),2*B.cost,B.fun
v1,e1,v2,e2,ro=D.T
def rep(n,s,sel=None,s0=0):
    a,b,c,d=np.where(s,v2,v1),np.where(s,e2,e1),np.where(s,v1,v2),np.where(s,e1,e2);q=np.ones(len(T),bool) if sel is None else sel;x,e,c2,r=fit(T[q],a[q],b[q],c[q],d[q],s0);ec=np.hypot(x[2],x[3]);f=1.0361e-7*(1-ec**2)**1.5*(abs(x[0])+abs(x[1]))**2*P
    print('%-28s chi2 %.0f of %d  K %.1f+-%.1f %.1f+-%.1f e %.3f+-%.3f gamma %.1f shift %.0f+-%.0f min  masses %.3f %.3f'%(n,c2,2*q.sum()-6,abs(x[0]),e[0],abs(x[1]),e[1],ec,np.hypot(e[2],e[3])/2**.5,x[4],x[5]*1440,e[5]*1440,f*abs(x[1]),f*abs(x[0])));return x,r
no=np.zeros(len(T),bool);sw=ro==0;print('visits not marked reordered:',T[sw].round(2),'phases',((T[sw]-T0)/P%1).round(3))
rep('as listed',no);rep('as listed, no swapped two',no,~sw);x,r=rep('those two swapped',sw);rep('swapped, extra error 1.5',sw,None,1.5)
n=len(T)
for i in range(n):print('  %.2f phase %.3f  %+.1f %+.1f'%(T[i],((T[i]-T0)/P)%1,r[i]*(e2 if sw[i] else e1)[i],r[n+i]*(e1 if sw[i] else e2)[i]),end='')
print()
# which visits would the data itself swap?
for i in range(n):
    a=v1[i]+v2[i];ph=((T[i]-T0)/P)%1;ex=x[0]*np.sin(2*np.pi*ph)*-1
    s=(v1[i]-v2[i])*(-1 if sw[i] else 1)
print('sign of star 1 minus star 2 against the orbit: all agree after the swap:',np.all(np.sign(np.where(sw,v2-v1,v1-v2))==np.sign(np.sin(2*np.pi*((T-T0)/P)))) or np.all(np.sign(np.where(sw,v2-v1,v1-v2))==-np.sign(np.sin(2*np.pi*((T-T0)/P)))))
