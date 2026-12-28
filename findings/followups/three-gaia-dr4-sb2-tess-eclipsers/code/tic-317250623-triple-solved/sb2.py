"""Pair orbit from Gaia's split velocities, stars put in the right order by the orbit itself. Options: a slow drift or outer orbit. usage: sb2.py dir"""
import numpy as np,pandas as pd,sys,glob,itertools
from scipy.optimize import least_squares
IN=dict(a=(19.6052115,2040.62808,.18,219.4),b=(13.86906,2774.469,.009,77.),c=(10.84126,3149.642,.093,19.3))
def kepv(t,P,e,w,tp):
    M=2*np.pi*(t-tp)/P;M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(60):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(n+w)+e*np.cos(w)
def load(d):
    b=pd.read_csv(d+'/RvsEpochParametersDouble.csv').sort_values('obs_time_rv');s=pd.read_csv(glob.glob(d+'/rv_*.csv')[0]);return b.obs_time_rv.values-1802.5,b.radial_velocity_primary.values,b.radial_velocity_primary_error.values,b.radial_velocity_secondary.values,b.radial_velocity_secondary_error.values,b.is_reordered.astype(float).values,s.obs_time_rv.values-1802.5,s.radial_velocity.values,s.radial_velocity_error.values
def model(p,t,P):
    e=min(np.hypot(p[2],p[3]),.9);o=kepv(t,P,e,np.arctan2(p[3],p[2]),p[5]);return p[4]+p[0]*o,p[4]-p[1]*o
def fit(d,s0=1.,order='flag',sel=None,ext=None,Pf=None):
    t,v1,e1,v2,e2,ro,*_=load(d);P=Pf or IN[d][0];k=np.ones(len(t),bool) if sel is None else sel;t,v1,e1,v2,e2,ro=[x[k] for x in(t,v1,e1,v2,e2,ro)];sw=(ro==0) if order=='flag' else np.zeros(len(t),bool);best=None
    for it in range(6 if order=='best' else 1):
        A,EA,B,EB=[np.where(sw,x,y) for x,y in((v2,v1),(e2,e1),(v1,v2),(e1,e2))]
        def f(p):a,b=model(p,t,P);x=0 if ext is None else ext(p[6:],t);return np.r_[(a+x-A)/np.hypot(EA,s0),(b+x-B)/np.hypot(EB,s0)]
        w0=np.radians(IN[d][3]);r=None     # starts: six phases, both orientations; keep the best
        for sg in(1,-1):
            for q in np.arange(0,1,1/6):
                z=least_squares(f,[sg*60,sg*60,.1*np.cos(w0),.1*np.sin(w0),np.median((v1+v2)/2),1000+P*q]+([] if ext is None else [0]*ext.n),x_scale=[1,1,.02,.02,1,.1]+([] if ext is None else [1]*ext.n),max_nfev=60)
                if r is None or z.cost<r.cost:r=z
        if order!='best':break
        a,b=model(r.x,t,P);x=0 if ext is None else ext(r.x[6:],t);n=((a+x-v2)/np.hypot(e2,s0))**2+((b+x-v1)/np.hypot(e1,s0))**2<((a+x-v1)/np.hypot(e1,s0))**2+((b+x-v2)/np.hypot(e2,s0))**2
        if (n==sw).all():break
        sw=n
    return r,sw,(t,A,EA,B,EB),P
def rep(n,q):
    r,sw,D,P=q;p=r.x;C=np.linalg.pinv(r.jac.T@r.jac);e=np.sqrt(np.diag(C));ec=np.hypot(p[2],p[3]);m=1.0361e-7*(1-ec**2)**1.5*(abs(p[0])+abs(p[1]))**2*P;print('%-30s chi2 %.0f of %d K %.1f+-%.1f %.1f+-%.1f e %.3f w %.0f g %.2f masses %.3f %.3f swapped %d'%(n,2*r.cost,2*len(D[0])-len(p),abs(p[0]),e[0],abs(p[1]),e[1],ec,np.degrees(np.arctan2(p[3],p[2])),p[4],m*abs(p[1]),m*abs(p[0]),sw.sum()),p[6:].round(2));return r
if __name__=='__main__':
    for d in sys.argv[1]:
        t,v1,e1,v2,e2,ro,ts,vs,es=load(d);print(d,len(t),'split',len(ts),'single; not reordered',t[ro==0].round(1));
        rep('flag order',fit(d));q=fit(d,order='best');rep('order chosen by orbit',q);print('  swapped by orbit',t[q[1]].round(1))
        lin=lambda p,t:p[0]*(t-1000)/1000;lin.n=1;q=fit(d,order='best',ext=lin);r=rep('plus steady drift',q);n=len(t);T,A,EA,B,EB=q[2];r0=fit(d,order='best');
        a,b=model(r0[0].x,T,q[3]);T,A,EA,B,EB=r0[2]
        for i in range(n):print('  %.1f v %.1f %.1f (%.1f %.1f) left %+.1f %+.1f'%(T[i],A[i],B[i],EA[i],EB[i],A[i]-a[i],B[i]-b[i]))
        print('  single:',[(round(x,1),round(y,1)) for x,y in zip(ts,vs)])
