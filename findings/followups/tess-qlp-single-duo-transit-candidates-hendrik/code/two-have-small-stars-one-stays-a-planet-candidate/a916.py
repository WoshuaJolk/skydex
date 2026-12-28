"""TIC 91638966: the predicted dip in the new TESS sector 107, controls, new clock, and limit on the companion"""
import numpy as np,glob
from scipy.optimize import least_squares
from rvfit import rv
from kep import best,mass
T0,P=1384.7937,32.22733
def lc(f,dj=0,di=0,n=1):
    z=np.load(f);t=z['t']-56999.5;x=z['x'].astype(float);med=np.median(x,0);b=med<np.percentile(med,40);j,i=int(round(float(z['py'])))+dj,int(round(float(z['px'])))+di;return t,x[:,j-n:j+n+1,i-n:i+n+1].sum((1,2))-(2*n+1)**2*np.median(x[:,b],1)
def dep(t,y,a,A):
    h=(t-a)*24;w=(abs(h)>3)&(abs(h)<14);q=abs(h)<1.8
    if q.sum()<6 or (h[w]<0).sum()<9 or (h[w]>0).sum()<9:return None
    c=np.polyfit(h[w],y[w],2);return -(y[q]-np.polyval(c,h[q])).mean()/A
if __name__=='__main__':
    TT=[]
    for s in(3,30,104,107):
        t,y=lc(f't9/{s}.npz');A=np.median(y);m=round((t.mean()-T0)/P);m=[k for k in range(140) if t[0]<T0+k*P<t[-1]][0];a=T0+m*P;d=dep(t,y,a,A);r=np.array([q for q in(dep(t,y,b,A) for b in np.arange(t[0],t[-1],.11) if abs(b-a)>.45) if q is not None]);print('sector %d cycle %d expected %.3f: depth %.3f%%; other times: middle %.3f%%, scatter %.3f%%, this deep in %d of %d'%(s,m,a,100*d,100*np.median(r),148*np.median(abs(r-np.median(r))),(r>=d).sum(),len(r)))
        h=(t-a)*24;k=abs(h)<14;hh,yy=h[k],y[k]/A
        f=lambda p:p[3]+p[4]*hh/10+p[5]*hh**2/100-p[1]*np.clip((p[2]-abs(hh-p[0]))/.6,0,1)
        q=min((least_squares(lambda p:(f(p)-yy)/.002,[o,.004,2.2,1,0,0],bounds=([-4,0,1,.9,-1,-1],[4,.02,4.5,1.1,1,1])) for o in(-1.5,0,1.5)),key=lambda q:q.cost);C=np.linalg.pinv(q.jac.T@q.jac)*2*q.cost/(len(hh)-6);TT.append((m,a+q.x[0]/24,C[0,0]**.5/24));print('    middle %.4f +- %.4f, %.2f h from the clock, depth %.2f +- %.2f%%, length %.1f h'%(TT[-1][1],TT[-1][2],q.x[0],100*q.x[1],100*C[1,1]**.5,2*q.x[2]))
        for dj,di in((-4,0),(4,0),(0,4),(0,-4)):
            t2,y2=lc(f't9/{s}.npz',dj,di);dd=dep(t2,y2,a,A);print('      sky place %d,%d: %.3f%%'%(dj,di,100*dd),end='')
        print()
    d=rv('4953642797616088192');d=d[d.rv_validity_flag.astype(bool)];t,v,e=d.t.values,d.v.values,d.e.values;w=e**-2.;x=-np.sin(2*np.pi*(t-T0)/P);A=np.c_[np.ones(len(t)),x];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*v));u=max(c[1],0)+3*C[1,1]**.5;print('velocities %d, scatter %.1f; circular K %.2f +- %.2f km/s; 3 sigma limit %.1f km/s = %.3f Suns'%(len(t),v.std(ddof=1),c[1],C[1,1]**.5,u,mass(u,P,0,1.12)))
    from kep import basis,lin
    U=[(max(lin(basis(t,T0,P,ec,om),v,w)[0][1],0)+3*lin(basis(t,T0,P,ec,om),v,w)[1],ec) for ec in(.2,.4,.6) for om in np.radians(np.arange(0,360,15))];print('   e up to 0.4: worst %.1f km/s = %.3f Suns; e 0.6: %.1f = %.3f'%(*(lambda z:(z[0],mass(z[0],P,z[1],1.12)))(max(u for u in U if u[1]<.5)),*(lambda z:(z[0],mass(z[0],P,z[1],1.12)))(max(U))))
