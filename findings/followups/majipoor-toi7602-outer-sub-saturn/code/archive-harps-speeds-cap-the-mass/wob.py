# wobble of both planets with phases fixed by the transits; white jitter or correlated noise. run: wob.py
import numpy as np
from scipy.optimize import minimize
d=np.genfromtxt('spd.csv',delimiter=',',names=True); d=d[d['snr50']>15]; t,v,e=d['bjd']-2457000,d['rv'],d['err']; MS=1.16; n=len(t)
PI,TI=10.29785,1476.080; T0,PS=1485.40115,739.12290
def tr(P,T,x=None): x=t if x is None else x; return -np.sin(2*np.pi*(x-T)/P)      # speed curve of a round orbit, K>0 for a planet
def me(K,P,ec=0): return K/28.4329*(P/365.25)**(1/3)*MS**(2/3)*np.sqrt(1-ec*ec)*317.83
dt=abs(t[:,None]-t[None])
def cov(q,kind):
    j=np.exp(q[0]); C=np.diag(e*e+j*j)
    if kind=='corr': C=C+np.exp(2*q[1])*np.exp(-.5*(dt/np.exp(q[2]))**2)*(np.exp(-np.sin(np.pi*dt/np.exp(q[3]))**2/.5) if len(q)>3 else 1)
    return C
def like(q,M,kind,y=None):
    y=v if y is None else y; C=cov(q,kind); L=np.linalg.cholesky(C); A=np.linalg.solve(L,M); b=np.linalg.solve(L,y); H=A.T@A; p=np.linalg.solve(H,A.T@b); r=b-A@p; return .5*r@r+np.log(np.diag(L)).sum(),p,np.linalg.inv(H)
def fit(M,kind='white',y=None):
    pr=lambda q:.5*((q[0]-np.log(3))/1.)**2+(.5*((q[1]-np.log(5))/1)**2+.5*((q[2]-np.log(8))/1)**2 if kind=='corr' else 0)
    S=[[1.],[2.]] if kind=='white' else [[1.,1.6,1.],[1.,1.6,2.5]]
    b=min((minimize(lambda q:like(q,M,kind,y)[0]+pr(q),s,method='Nelder-Mead',options=dict(xatol=.02,fatol=.005,maxiter=300)) for s in S),key=lambda r:r.fun); f,p,C=like(b.x,M,kind,y); return b.fun,p,C,b.x
if __name__=='__main__':
    one=np.ones((n,1)); lin=np.c_[one,(t-t.mean())/365.25]
    for kind in('white','corr'):
        f0=fit(one,kind); fi=fit(np.c_[one,tr(PI,TI)],kind); fl=fit(np.c_[lin,tr(PI,TI)],kind); print(kind,'no planet -lnL %.2f noise %s | inner %.2f K %.2f+-%.2f m/s (%.1f Mearth) | inner+slope %.2f slope %.1f+-%.1f'%(f0[0],np.round(np.exp(f0[3]),1),fi[0],fi[1][1],fi[2][1,1]**.5,me(fi[1][1],PI),fl[0],fl[1][1],fl[2][1,1]**.5))
        for k in range(1,19):
            P=PS/k; r=fit(np.c_[one,tr(PI,TI),tr(P,T0)],kind); K,s=r[1][2],r[2][2,2]**.5; r2=fit(np.c_[lin,tr(PI,TI),tr(P,T0)],kind); K2,s2=r2[1][3],r2[2][3,3]**.5
            print('  k %2d P %7.2f K %6.2f+-%.2f (%5.1f sig) dlnL %5.2f jit %.1f mass %.0f limit3s %.0f Mearth | with slope K %6.2f+-%.2f dlnL %.2f | inner K %.2f+-%.2f'%(k,P,K,s,K/s,fi[0]-r[0],np.exp(r[3][0]),me(K,P),me(max(K,0)+3*s,P),K2,s2,fl[0]-r2[0],r[1][1],r[2][1,1]**.5))
