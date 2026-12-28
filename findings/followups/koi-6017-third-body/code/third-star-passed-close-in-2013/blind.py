"""1. Eclipse times alone predict the APOGEE trend. 2. Timing+speeds alone predict the sky motion."""
import joint as J,numpy as np
from joint import *
from multiprocessing import Pool
def best(a):
    use,P=a;return J.scan(use,0,[P])[0]
def pred(b):
    c,P,e,Tp=b;q,_=TR(P,e,Tp,'kt');X,Q,E=XY(ta,P,e,Tp);dx,dy=dXY(E,P,e);return (q[0]*dx+q[1]*dy)*KMS/1440,q
if __name__=='__main__':
    PP=np.exp(np.linspace(np.log(2000),np.log(14000),27));ph=2*np.pi*(ta-T00)/P0;B=np.c_[np.ones(len(ta)),np.sin(ph),np.cos(ph),np.sin(2*ph),np.cos(2*ph)]
    with Pool(9) as p:R=p.map(best,[('kt',P) for P in PP],1);RV=p.map(best,[('ktv',P) for P in PP],1)
    _,c0=lin(B,va,1/ea);A=np.c_[B,(ta-ta.mean())/365.25];q,c1=lin(A,va,1/ea);C=np.linalg.inv((A/ea[:,None]).T@(A/ea[:,None]));print('APOGEE: steady pair %.0f, with free trend %.0f, trend %.2f +- %.2f km/s/yr'%(c0,c1,q[-1],C[-1,-1]**.5))
    m=min(r[0] for r in R);sl=[]
    for r in R:
        if r[0]-m>9:continue
        z,qq=pred(r);_,c=lin(B,va-z,1/ea);s=np.polyfit(ta/365.25,z,1)[0];sl.append(s);print('P %.0f e %.2f dchi2 %.1f | predicted trend %.2f, APOGEE chi2 with it %.0f (no free trend)'%(r[1],r[2],r[0]-m,s,c))
    k=np.polyfit((tk-tk.mean())/1000,ok,2,w=1/ek);print('Kepler parabola -> %.2f km/s/yr, at APOGEE chi2 %.0f'%(2*k[0]*365.25/1e6*KMS/1440,lin(B,va-2*k[0]*(ta-ta.mean())/1e6*KMS/1440,1/ea)[1]))
    print('\nsky from timing+speeds: P, shape fixed, only the size and tilt free')
    m=min(r[0] for r in RV)
    for r in RV:
        if r[0]-m>9:continue
        q=TR(*r[1:],'ktv')[0];w=np.degrees(np.arctan2(q[0],q[1]))%360;a=np.hypot(q[0],q[1])*60*299792.458/149597870.7;t,c=AS(*r[1:]);X=t[5:];u=orbit.campbell(*[X[i] for i in(0,1,2,3)]);print('P %.0f e %.2f Tp %.0f d %.1f | w %.0f a sin i %.2f au K %.1f f(m) %.3f | sky chi2 %.1f plx %.3f a %.3f mas = %.2f au inc %.0f'%(r[1],r[2],r[3],r[0]-m,w,a,a*29.785/(r[1]/365.25)/np.sqrt(1-r[2]**2),a**3/(r[1]/365.25)**2,c,t[2],u[0],u[0]/t[2],u[1]))
