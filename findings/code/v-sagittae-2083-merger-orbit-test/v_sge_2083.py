"""Is V Sagittae still on course for its forecast 2083 merger? (python3 v_sge_2083.py; needs numpy, pandas, scipy)
Inputs beside this file: published_minima.csv (BAV Lichtenknecker Database + Smak 2022, Table 1), tess_s*.csv (from get_tess.py)."""
import os,glob,numpy as np,pandas as pd
from scipy.optimize import least_squares
H0=os.path.dirname(os.path.abspath(__file__)); T0,P0=2437889.9154,.514195; rng=np.random.default_rng(5)
q=lambda E:.0008+2.41e-6*E-1.270e-10*E*E                       # Smak (2022) parabola, only used to number and fold orbits
yr=lambda E:2000+(T0+P0*E-2451545)/365.25; y0=yr(0)
dt=lambda y:np.interp(y,[1947,1962,1972,1980,1990,2000,2006,2012,2017,2030],[28,34,42.2,51.2,57.2,64.2,65.2,67.2,69.2,69.2])/86400  # UTC to TDB, days
# --- 1. eclipse centres from TESS: smooth waves (free tilt) + one dip with a free centre, so a lopsided orbit cannot pose as a shift
def model(p,x): a=2*np.pi*x; return p[0]+p[1]*np.cos(a)+p[2]*np.sin(a)+p[3]*np.cos(2*a)+p[4]*np.sin(2*a)-p[5]*np.exp(-.5*((x-p[6])/p[7])**2)
def centre(ph,r):
    b=np.linspace(-.5,.5,81); j=np.digitize(ph,b)-1; x=(b[1:]+b[:-1])/2; y=np.array([np.median(r[j==k]) if (j==k).sum()>1 else np.nan for k in range(80)]); k=np.isfinite(y)
    F=[least_squares(lambda p:model(p,x[k])-y[k],[1,0,0,-.03,0,.12,0,w],bounds=([.5,-.3,-.3,-.3,-.3,.01,-.08,.015],[1.5,.3,.3,.3,.3,.6,.08,.14])) for w in (.03,.06,.09)]
    return min(F,key=lambda f:f.cost).x
T=[]
for fn in sorted(glob.glob(H0+'/tess_s*.csv')):
    g=pd.read_csv(fn); s=int(fn.split('_s')[-1][:-4]); t,f=g.t.values+2457000,g.f.values; e=(np.median(t)-T0)/P0; E=round(e-q(e)/P0); tp=T0+P0*E+q(E); P=P0+2.41e-6-2.54e-10*E
    n=np.array([np.median(f[np.abs(t-x)<.75*P]) for x in t]); r=f/n; ph=((t-tp)/P+.5)%1-.5; c=np.round((t-tp)/P); cy=np.unique(c); p=centre(ph,r)
    B=[centre(ph[i],r[i])[6] for i in (np.concatenate([np.flatnonzero(c==k) for k in rng.choice(cy,len(cy))]) for _ in range(40))]
    T.append((s,E,tp+p[6]*P,np.std(B)*P,len(cy),p[2],np.percentile(f,1),np.percentile(f,99.5)))
T=pd.DataFrame(T,columns='sector E bjd err orbits tilt low high'.split()); print(T.round(4).to_string(index=False)); T.round(5).to_csv(H0+'/tess_eclipses.csv',index=False)
# --- 2. yearly averages, everything on one clock
d=pd.read_csv(H0+'/published_minima.csv'); d['oc']=d.t+dt(d.yr)-T0-P0*d.E
def data(fl=.003,tess=True,early=False,maxt=3000,mint=0):
    z=d if early else d[d.ph.isin(['E','C'])]; R=[]
    for y,g in z.groupby(np.floor(z.yr)):
        a=g.oc-q(g.E); a=a[np.abs(a-a.median())<.02]; R.append((g.E.mean(),a.median(),np.hypot(.0055*1.25/len(a)**.5,.008 if y<1962 else fl)))
    if tess: R+=[(r.E,r.bjd-T0-P0*r.E-q(r.E),np.hypot(r.err,fl)) for r in T.itertuples()]
    b=pd.DataFrame(R,columns='E r s'.split()); b['yr']=yr(b.E); b['r']+=q(b.E); return b[(b.yr<maxt)&(b.yr>mint)]
# --- 3. steady shrinking, or shrinking that grows as 1/(D-t) and runs away at date D
def G(E,u):
    if abs(u)<1e-7: return E**2/2*1e-10
    a=365.25/P0/u; w=a-E; return 1e-10*a*(w*np.log(w/a)-w+a)
def fit(b,u): A=np.c_[np.ones(len(b)),b.E*1e-6,G(b.E.values,u)]; s=b.s.values; p,*_=np.linalg.lstsq(A/s[:,None],b.r/s,rcond=None); return (((b.r-A@p)/s)**2).sum(),p,A@p
u83=1/(2083.3-y0); U=np.linspace(-.02,.0155,143); D=lambda u:'none' if u<=0 else '%.0f'%(y0+1/u)
for nm,k in {'main':{},'bigger errors':dict(fl=.005),'smaller errors':dict(fl=.002),'no TESS':dict(tess=False),'add eye, photo':dict(early=True),'after 1970':dict(mint=1970),'after 1985':dict(mint=1985),'before 2010':dict(maxt=2010)}.items():
    b=data(**k); X=np.array([fit(b,u)[0] for u in U]); i=X.argmin(); ok=lambda z:U[X<X[i]+z*max(1,X[i]/(len(b)-4))]; print('%-14s points %2d | runaway date best %s, 1 sigma %s-%s, 2 sigma %s-%s | chi2 steady %.1f, 2083 %.1f, best %.1f'%(nm,len(b),D(U[i]),D(ok(1).max()),D(ok(1).min()),D(ok(4).max()),D(ok(4).min()),fit(b,0)[0],fit(b,u83)[0],X[i]))
b=data(); real=fit(b,0)[0]-fit(b,u83)[0]; t=b.yr.values
for amp in (0,.003,.005):
    L=np.linalg.cholesky(amp**2*np.exp(-np.abs(t[:,None]-t[None])/5)+np.diag(b.s**2)); O=[]
    for u in (0,u83):
        mu=fit(b,u)[2]; O.append(np.array([(lambda c:fit(c,0)[0]-fit(c,u83)[0])(b.assign(r=mu+L@rng.standard_normal(len(b)))) for _ in range(1000)]))
    print('slow wobble %.0f min: 2083 fits better by %.1f; a steady orbit does this %.1f%% of the time, a 2083 orbit %.0f%%'%(amp*1440,real,(O[0]>=real).mean()*100,(O[1]>=real).mean()*100))
p0,p8=fit(b,0)[1],fit(b,u83)[1]; ms=8.64e7*365.25/P0*1e-10; print('shrinking, milliseconds a year: steady %.1f; 2083 model %.1f in 1962, %.1f in 2024'%(p0[2]*ms,p8[2]*ms,p8[2]*ms*(2083.3-y0)/(2083.3-2024.6)))
for y in (2028,2030,2035,2040): e=((y-2000)*365.25+2451545-T0)/P0; h=lambda u,p:p[0]+p[1]*e*1e-6+p[2]*G(e,u); print(y,'eclipses come %.1f minutes earlier under 2083 than under a steady orbit'%((h(0,p0)-h(u83,p8))*1440))
b.round(5).to_csv(H0+'/yearly.csv',index=False)
