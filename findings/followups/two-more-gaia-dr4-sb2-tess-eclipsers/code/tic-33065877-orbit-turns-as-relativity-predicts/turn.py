"""TIC 33065877: turn of the orbit from all complete eclipses; every eclipse time computed from the turning orbit itself"""
import numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from grv import conj,gap,P,T0,PH
from scipy.optimize import least_squares,brentq
E0,SE,M,INC,R1,R2,M1,M2=.5435,.0033,2.157,np.radians(89.9),1.66,1.08,1.143,1.014
yr=lambda t:2014+(t+341.5)/365.25
def fit(d,e=E0,floor=.03):
    w0=brentq(lambda w:gap(e,w,True,INC)-PH,1.6,1.95);t=d.t.values;n=d.n.values;s2=d.which.values==2;er=np.hypot(d.err_min.values,floor)/1440
    # C(w) tables: phase of the two eclipses from closest approach
    W=np.linspace(w0-.004,w0+.004,81);A=np.polyfit(W-w0,[conj(e,w,INC,True) for w in W],2);B=np.polyfit(W-w0,np.unwrap([2*np.pi*conj(e,w,INC,False) for w in W])/2/np.pi,2);k=np.round(PH-(B[2]-A[2]))
    def f(p):   # p: clock (min), sidereal-type period change (min per orbit), w offset (mrad), turn (deg/yr)
        dw=p[2]*1e-3+np.radians(p[3])*(t-2900)/365.25;ph=np.where(s2,np.polyval(B,dw)+k,np.polyval(A,dw))-A[2];return (T0+p[0]/1440+(P+p[1]/1440)*(n+ph)-t)/er
    r=least_squares(f,[0,0,0,.0016],x_scale=[1,.01,1,1e-3]);C=np.linalg.inv(r.jac.T@r.jac);return r.x,np.sqrt(np.diag(C)),2*r.cost,len(t)-4
def einstein(e=E0,M=M):a=(M*(P/365.25)**2)**(1/3);return np.degrees(6*np.pi*M*9.8706e-9/(a*(1-e*e)))*365.25/P
def tides(k1,k2,spin=1.,e=E0):   # spin in units of the rate at closest approach
    a=52.61;f2=(1-e*e)**-5*(1+1.5*e*e+e**4/8);g2=(1-e*e)**-2;O=spin**2*(1+e)/(1-e)**3;return sum(k*(R/a)**5*(15*q*f2+O*(1+q)*g2) for k,R,q in((k1,R1,M2/M1),(k2,R2,M1/M2)))*360*365.25/P
if __name__=='__main__':
    g=einstein();print('Einstein %.6f deg/yr; error from e %.6f, from masses 2%%: %.6f'%(g,abs(einstein(E0+SE)-g),abs(einstein(E0,M*1.02)-g)))
    for k1,k2,s in((.002,.01,.8),(.004,.01,.8),(.004,.01,1.),(.008,.012,1.)):print('  tides and spin for k2 = %.3f, %.3f, spin %.1f: %.6f deg/yr = %.1f%% of Einstein'%(k1,k2,s,tides(k1,k2,s),100*tides(k1,k2,s)/g))
    for nm in('_raw',''):
        D=pd.read_csv(f'times_g{nm}.csv')
        for ap in(1.6,2.6):
            d=D[D.aperture==ap];p,s,c,n=fit(d);print('%-10s aperture %.1f turn %.6f+-%.6f deg/yr chi2 %.1f of %d -> over Einstein %.3f+-%.3f'%(nm or 'corrected',ap,p[3],s[3],c,n,p[3]/g,s[3]/g))
    d=D[D.aperture==2.6].reset_index(drop=True);p,s,c,n=fit(d)
    for e in(E0-SE,E0+SE):q=fit(d,e);print('  eccentricity %.4f: turn %.6f over Einstein %.3f'%(e,q[0][3],q[0][3]/einstein(e)))
    for i in range(len(d)):q=fit(d.drop(i));print('  without S%d %s: %.3f+-%.3f'%(d.sector[i],'main' if d.which[i]==1 else 'second',q[0][3]/g,q[1][3]/g))
    print('  without sector 6: ',[round(x/g,3) for x in(lambda q:(q[0][3],q[1][3]))(fit(d[d.sector!=6]))],' only from sector 98 on back to 6 (no 32,33):',[round(x/g,3) for x in(lambda q:(q[0][3],q[1][3]))(fit(d[~d.sector.isin([32,33])]))])
    # no turn at all
    def nt(d):
        s2=(d.which==2).values*1.;e=np.hypot(d.err_min,.03).values;M_=np.c_[np.ones(len(d)),d.n+s2*PH,s2]/e[:,None];y=d.late_min.values/e;c=np.linalg.lstsq(M_,y,rcond=None)[0];return ((y-M_@c)**2).sum(),len(d)-3
    print('no turn: chi2 %.0f of %d'%nt(d));N=[];rng=np.random.default_rng(1);i2=np.where(d.which==2)[0]
