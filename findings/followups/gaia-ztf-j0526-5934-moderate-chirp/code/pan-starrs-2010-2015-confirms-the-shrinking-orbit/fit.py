"""ZTF J0526+5934: clock (T0, P, rate) from Gaia + ZTF, then the forecast for Pan-STARRS 2010-2015. Brightness = level x (1 + first harmonic + second harmonic); second harmonic of all bands has one phase (ellipsoidal light)"""
from data import *
from scipy.optimize import least_squares
C=SkyCoord(81.543403,59.579252,unit='deg');P0=1230.3746/86400
def sets():
    S={'G':gaia()};S.update(ztf('ztf.csv',C));return S,ps1('ps1.csv',C)
def clean(S,fl=.004):
    o={}
    for n,(t,y,e) in S.items():
        m=np.median(y);y,e=y/m,e/m;k=abs(y-1)<.3;o[n]=(t[k],y[k],np.hypot(e[k],fl))
    return o
TR=3000.
def cyc(t,q):x=t-TR-q[0]/86400;P=P0+q[1]*1e-9;return x/P-.5*q[2]*1e-12*x*x/P/P     # cycles; q: s, 1e-9 d, 1e-12
def lin(t,y,e,ph,h1=True):     # best level and amplitudes at given phase; returns chi2, amplitudes
    a=2*np.pi*ph;A=[np.ones(len(t)),np.cos(2*a)]+([np.sin(a),np.cos(a)] if h1 else []);A=np.array(A).T/e[:,None];c,*_=np.linalg.lstsq(A,y/e,rcond=None);r=y/e-A@c;return r,c
def chi(q,S,h1=True):return sum((lin(*S[n],cyc(S[n][0],q),h1)[0]**2).sum() for n in S)
def scale(S,q):
    o={}
    for n,(t,y,e) in S.items():r=lin(t,y,e,cyc(t,q))[0];o[n]=(t,y,e*max(1,1.48*np.median(abs(r))*np.sqrt(len(t)/(len(t)-4))))
    return o
def solve(S,D=None,h1=True,start=None):
    f=(lambda x:np.concatenate([lin(*S[n],cyc(S[n][0],[x[0],x[1],x[2] if D is None else D]),h1)[0] for n in S]));best=None
    for q in start:
        z=least_squares(f,q[:3] if D is None else q[:2],x_scale=[5,.005,1][:3 if D is None else 2])
        if best is None or z.cost<best.cost:best=z
    return best
