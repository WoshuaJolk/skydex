"""Keplerian orbits with the dip time fixed: all allowed periods of TIC 435235950, and TIC 60649942; made-up tests"""
import numpy as np,sys
from multiprocessing import Pool
from scipy.optimize import least_squares,brentq
from rvfit import rv
def basis(t,T0,P,ec,om):
    f=np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f/2));m0=E-ec*np.sin(E);m=((2*np.pi*(t-T0)/P+m0+np.pi)%(2*np.pi))-np.pi;E=m+ec*np.sin(m)
    for _ in range(40):E=E-(E-ec*np.sin(E)-m)/(1-ec*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2));return np.cos(nu+om)+ec*np.cos(om)
def lin(x,v,w):
    A=np.c_[np.ones(len(v)),x];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*v))
    if c[1]<0:c=np.array([np.average(v,weights=w),0.])
    return c,C[1,1]**.5,(w*(v-A@c)**2).sum()
Es=(0,.1,.2,.3,.4,.5,.6,.7);Os=np.radians(np.arange(0,360,20))
def best(t,v,e,T0,P,full=True):
    w=e**-2.;c,s,q=lin(basis(t,T0,P,0,0),v,w);r0=(q,0,0,c[0],c[1],s)
    if not full:return r0,r0
    b=min(((lambda r:(r[2],ec,om,r[0][0],r[0][1],r[1]))(lin(basis(t,T0,P,ec,om),v,w)) for ec in Es[1:] for om in Os),key=lambda r:r[0])
    def f(p):
        ec=min(np.hypot(p[0],p[1]),.9);om=np.arctan2(p[1],p[0]);x=basis(t,T0,P,ec,om);c,_,_=lin(x,v,w);return (v-c[0]-c[1]*x)/e
    g=least_squares(f,[b[1]*np.cos(b[2]),b[1]*np.sin(b[2])],bounds=(-.9,.9),diff_step=1e-3);ec=min(np.hypot(*g.x),.9);om=np.arctan2(g.x[1],g.x[0]);c,s,q=lin(basis(t,T0,P,ec,om),v,w)
    return r0,((q,ec,om,c[0],c[1],s) if q<b[0] else b)
def mass(K,P,ec,M):return brentq(lambda m:212.9*m/(M+m)**(2/3)*P**(-1/3)/(1-ec*ec)**.5-K,1e-5,20)
def job(a):return best(*a)
if __name__=='__main__':
    d=rv('2813440493572665088');d=d[d.rv_validity_flag];t,v,e=d.t.values,d.v.values,d.e.values;w=e**-2.;print('TIC 435235950: %d velocities, constant chi2 %.1f'%(len(t),(w*(v-np.average(v,weights=w))**2).sum()))
    S=3576.0582-2850.5608;N=range(1,60)
    with Pool(8) as p:R=p.map(job,[(t,v,e,2850.5608,S/n) for n in N])
    o=sorted(zip(N,R),key=lambda r:r[1][1][0])
    for n,(c,k) in o[:8]:print('  1/%d P %.4f circular chi2 %.1f K %.1f | long chi2 %.1f e %.2f om %.0f K %.1f+-%.1f gamma %.1f'%(n,S/n,c[0],c[4],k[0],k[1],np.degrees(k[2]),k[4],k[5],k[3]))
    print('  best circular:',[(n,round(S/n,3),round(r[0][0],1)) for n,r in sorted(zip(N,R),key=lambda r:r[1][0][0])[:6]])
    d=rv('1768638601593132032');t,v,e=d.t.values,d.v.values,d.e.values;c,k=best(t,v,e,2799.6257,20.37054);print('TIC 60649942 circular chi2 %.1f K %.2f+-%.2f; long chi2 %.1f e %.2f om %.0f K %.2f+-%.2f'%(c[0],c[4],c[5],k[0],k[1],np.degrees(k[2]),k[4],k[5]));print('  masses for 1.0 / 1.1 / 1.2 Suns',[(round(mass(c[4],20.37054,0,M),3),round(mass(k[4],20.37054,k[1],M),3)) for M in(1.,1.1,1.2)])
