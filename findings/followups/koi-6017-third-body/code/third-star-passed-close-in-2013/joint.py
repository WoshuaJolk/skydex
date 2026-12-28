"""One outer orbit for everything: Kepler and TESS eclipse times (light-travel delay), APOGEE speeds, Gaia DR4 star tracking.
Outer orbit of the PAIR: P,e,w,Tp, a sin i (light-days), inclination, node. The third star's light can shrink the sky orbit (factor beta<=1)."""
import csv,sys,numpy as np,pandas as pd
sys.path.insert(0,'../r109');csv.field_size_limit(10**9)
import orbit
from scipy.optimize import least_squares
P0,T00=5.262654246,135.626897-2167.     # BTJD clock
k=pd.read_csv('ecl.csv');k=k[k.source=='kepler_primary'];tk=k.bkjd.values-2167.;ok=k.oc_min.values;ek=k.err_min.values
ek=np.hypot(ek,.0)
ks=pd.read_csv('tess_times.csv') if len(sys.argv)>1 or __import__('os').path.exists('tess_times.csv') else None
tt,ot,et=(ks[c].values for c in('mid','oc','err'))
a=np.array([[float(x) for x in l.split('\t')] for l in open('apo.txt')]);a=a[a[:,3]==1];ta=a[:,0]-2457000;va=a[:,1];ea=np.hypot(a[:,2],.15)
g=orbit.reduce_epochs(list(csv.DictReader(open('EPOCH_ASTROMETRY.dat'))))
KMS=299792.458;tg=(orbit.T_REF+g['t']-2010)*365.25+2455197.5-2457000 if hasattr(orbit,'T_REF') else None
G0=orbit.base(g);wg=1/np.hypot(g['s'],FL:=.0)
def XY(t,P,e,Tp):
    E=orbit.kepler(2*np.pi*(((t-Tp)/P)%1),e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
def dXY(E,P,e):  # per day
    n=2*np.pi/P/(1-e*np.cos(E));return -np.sin(E)*n,np.sqrt(1-e*e)*np.cos(E)*n
def lin(A,y,w):
    q=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return q,(((y-A@q)*w)**2).sum()
def TR(P,e,Tp,use='ktv',full=0):   # timing + speeds: a sin w, a cos w in light-minutes
    R=[];Y=[];W=[];z0=lambda n:np.zeros(n)
    for c,t,o,s in(('k',tk,ok,ek),('t',tt,ot,et)):
        if c in use:
            X,Q,_=XY(t,P,e,Tp);R.append(np.c_[X,Q,np.ones(len(t)),(t+1000)/1000,np.zeros((len(t),5))]);Y.append(o);W.append(1/s)
    if 'v' in use:
        X,Q,E=XY(ta,P,e,Tp);dx,dy=dXY(E,P,e);f=KMS/1440;ph=2*np.pi*(ta-T00)/P0;R.append(np.c_[dx*f,dy*f,np.zeros((len(ta),2)),np.ones(len(ta)),np.sin(ph),np.cos(ph),np.sin(2*ph),np.cos(2*ph)]);Y.append(va);W.append(1/ea)
    A=np.vstack(R);y=np.concatenate(Y);w=np.concatenate(W);q,c=lin(A,y,w);return (q,c,A,y,w) if full else (q,c)
def AS(P,e,Tp):
    X,Q,_=XY(tg,P,e,Tp);S,C=np.sin(g['psi']),np.cos(g['psi']);return lin(np.c_[G0,S*X,S*Q,C*X,C*Q],g['y'],wg)
def scan(use,astro,Ps):
    o=[]
    for P in Ps:
        b=None
        for e in(.1,.3,.5,.7):
            for u in np.arange(0,1,.125):
                f=lambda z:TR(P,np.clip(z[0],0,.95),z[1]*P,use)[1]+(AS(P,np.clip(z[0],0,.95),z[1]*P)[1] if astro else 0)
                c=f((e,u))
                if b is None or c<b[0]+400:
                    from scipy.optimize import minimize
                    r=minimize(f,(e,u),method='Nelder-Mead',options=dict(maxiter=70,xatol=1e-3,fatol=.05,initial_simplex=[(e,u),(e+.1,u),(e,u+.06)]))
                    if b is None or r.fun<b[0]:b=(r.fun,P,np.clip(r.x[0],0,.95),r.x[1]*P)
        o.append(b)
    return o
def one(a):
    use,astro,P=a;return use,astro,*scan(use,astro,[P])[0]
if __name__=='__main__':
    from multiprocessing import Pool
    print(len(tk),len(tt),len(ta),'gaia passes',len(tg),tg.min(),tg.max());L=[orbit.lsq(orbit.base(g,k),g['y'],wg)[1] for k in(1,2,3)];print('sky: straight, accel, jerk',np.round(L,1))
    Ps=np.exp(np.linspace(np.log(1200),np.log(14000),30))
    with Pool(9) as p:R=pd.DataFrame(p.map(one,[(u,s,P) for u,s in(('ktv',0),('ktv',1),('kt',0),('kv',0)) for P in Ps],1),columns='use sky chi2 P e Tp'.split())
    R.to_csv('scan.csv',index=False)
    for (u,s),z in R.groupby(['use','sky']):print(u,s);print(z.sort_values('chi2').head(6).round(3).to_string(index=False))
    print(R.pivot_table(index='P',columns=['use','sky'],values='chi2').round(0))
