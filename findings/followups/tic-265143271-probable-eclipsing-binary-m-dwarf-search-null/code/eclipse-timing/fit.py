"""Tests the eclipse times in times.csv against Gaia DR4's wide orbit, and fits them together with Gaia's velocities (speeds.csv).
No download is needed. usage: python fit.py"""
import os,csv,numpy as np
from scipy.optimize import least_squares; from scipy.stats import chi2 as X2
H=os.path.dirname(os.path.abspath(__file__)); REF=936.87477              # J2017.5 (TCB) as BTJD (TDB)
AU=499.004784/60; YR=365.25; CKM=299792.458; GMS=1.32712440018e11; RAD=np.pi/180
# Gaia DR4 6359847628999190144, value and error: position orbit (NssTwoBodyOrbit), velocity orbit (NssMultipleOrbits), masses (NssMasses)
AST=dict(P=(779.9315003,2.3460388),e=(0.4275036,0.0246032),w=(229.6400884,3.3977785),tp=(176.4055267,7.2127414),inc=(96.5623303,0.7212988))
SPE=dict(P=766.5356797,e=0.4071896,w=228.7262509,tp=168.840133); KSPE=20.0353263
M1,S1,M2,S2,R12=2.5682576,0.0840275,2.2568617,0.1460454,0.2759188
# Gaia DR4 position orbits of three comparison binaries: period, eccentricity, argument and time of periastron
OTHER={'J2040-7925': [(155.5973, 0.1591), (0.6033, 0.0603), (23.8819, 5.1439), (-22.1607, 1.8348)], 'J1915-7623': [(133.8589, 0.1636), (0.1991, 0.0585), (125.8578, 18.2012), (-21.5874, 6.7176)], 'J1913-7645': [(1855.8276, 96.2877), (0.2093, 0.0543), (190.3521, 14.5841), (-149.8532, 61.9151)]}

def kep(t,P,e,tp):
    M=2*np.pi*(np.asarray(t)-REF-tp)/P; E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def tau(t,P,e,w,tp,amp):
    """Light travel time (min, late = positive) of the companion on the wide orbit. amp = radius of its orbit, a sin i / c."""
    E=kep(t,P,e,tp); return -amp*(np.sin(w*RAD)*(np.cos(E)-e)+np.cos(w*RAD)*np.sqrt(1-e*e)*np.sin(E))
def size(m1,m2,P,inc): return ((m1+m2)*(P/YR)**2)**(1/3)*m1/(m1+m2)*np.sin(inc*RAD)*AU
def vel(t,P,K,e,w,tp):
    E=kep(t,P,e,tp); f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return K*(np.cos(f+w*RAD)+e*np.cos(w*RAD))
def lin(t,e,deep,n,corr=0,extra=None):
    """Epoch of each kind of eclipse and one period, fitted to t - corr. Gives chi2, parameters, residuals (min), errors."""
    A=np.column_stack([deep*1.,~deep*1.,n]+([] if extra is None else [extra/1440])); y=t-corr/1440; w=1440/e; p,*_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None); r=(y-A@p)*1440; C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); return ((r/e)**2).sum(),p,r,np.sqrt(np.diag(C))
def count(t,e,deep,corr,lo,hi,step,half=False):
    """Every cycle count that a trial period between lo and hi gives, best first."""
    k=np.where(deep)[0]; i=k[np.argmin(abs(t[k]-3110))]; k=np.where(~deep)[0]; j=k[np.argmin(abs(t[k]-t[i]))]; y=t-corr/1440; out=[]; last=None
    for P in np.arange(lo,hi,step):
        n=np.round((y-y[i])/(P/2))/2 if half else np.where(deep,np.round((y-y[i])/P),np.round((y-y[j])/P))
        if last is not None and np.array_equal(n,last): continue
        last=n
        if half: A=np.column_stack([np.ones(len(t)),n])*(1440/e)[:,None]; b=y*1440/e; p,*_=np.linalg.lstsq(A,b,rcond=None); out.append((((b-A@p)**2).sum(),p[1],n))
        else: q=lin(t,e,deep,n,corr); out.append((q[0],q[1][2],n))
    return sorted(out,key=lambda x:x[0])
rows=list(csv.DictReader(open(H+"/times.csv")))
def star(nm,top=99.):
    r=[x for x in rows if x["star"]==nm and float(x["error_min"])<top]; return np.array([float(x["btjd_tdb"]) for x in r]),np.array([float(x["error_min"]) for x in r]),np.array([x["eclipse"]=="deep" for x in r]),np.array([int(x["sector"]) for x in r]),np.array([float(x["depth"]) for x in r])
t,e,deep,sec,dep=star("TIC 265143271"); A0={k:x[0] for k,x in AST.items() if k!="inc"}; amp=size(M1,M2,AST["P"][0],AST["inc"][0]); Z=np.zeros(len(t))
ampS=KSPE*SPE["P"]*86400*np.sqrt(1-SPE["e"]**2)/(2*np.pi)/CKM/60*M1/M2
print(f"1. TIC 265143271: {len(t)} times, {len(t)-3} degrees of freedom")
for nm,c in (("constant period",Z),("Gaia's position orbit and masses, nothing tuned",tau(t,**A0,amp=amp)),("Gaia's velocity orbit and masses, nothing tuned",tau(t,**SPE,amp=ampS))):
    b=count(t,e,deep,c,1.570,1.588,5e-7); h=count(t,e,deep,c,1.570,1.588,5e-7,True); print(f"   {nm}: chi2 {b[0][0]:.1f}, period {b[0][1]:.7f} d; next cycle count {b[1][0]:.0f}; next with half cycles {h[1][0]:.0f}")
    if "position" in nm: n=b[0][2]
q=lin(t,e,deep,n,0,tau(t,**A0,amp=amp)); print(f"   size of the effect, 1 = Gaia's prediction: {q[1][3]:.3f} +- {q[3][3]:.3f}")
x0=np.array([AST[k][0] for k in ("P","e","w","tp","inc")]+[M1,M2]); sg=np.array([AST[k][1] for k in ("P","e","w","tp","inc")]); L=np.linalg.cholesky(np.linalg.inv([[S1*S1,R12*S1*S2],[R12*S1*S2,S2*S2]])).T
r=least_squares(lambda x:np.concatenate([lin(t,e,deep,n,tau(t,*x[:4],size(x[5],x[6],x[0],x[4])))[2]/e,(x[:5]-x0[:5])/sg,L@(x[5:]-x0[5:])]),x0,x_scale=np.r_[sg,S1,S2]); print(f"   orbit and masses free inside Gaia's errors: chi2 {2*r.cost:.1f} (probability {X2.sf(2*r.cost,len(t)-3):.3f})")

print("2. Joint fit of the times, Gaia's velocities and Gaia's position orbit")
V=list(csv.DictReader(open(H+"/speeds.csv"))); V=[x for x in V if x["used"]=="1"]; tv,rv,er=[np.array([float(x[k]) for x in V]) for k in ("bjd_tdb","rv_km_s","rv_error_km_s")]; tv=tv-2457000
def res(x): return np.concatenate([lin(t,e,deep,n,tau(t,x[5],x[6],x[7],x[8],x[10]))[2]/e,(rv-x[11]-vel(tv,*x[:5])-vel(tv,x[5],x[9],*x[6:9]))/er,[(x[5+i]-AST[k][0])/AST[k][1] for i,k in enumerate(("P","e","w","tp"))]])
s=least_squares(res,[8.879,46.7,.281,186.3,1.123,780.,.42,229.,178.,20.,13.,32.],x_scale=[.0003,1,.015,4,.1,2,.02,3,6,1,.4,.5]); C=np.linalg.inv(s.jac.T@s.jac); x=s.x; er_=np.sqrt(np.diag(C)); D=np.random.default_rng(3).multivariate_normal(x,C,20000); inc=np.random.default_rng(4).normal(*AST["inc"],20000)
def mass(x,i):
    P=x[...,5]*86400; c=np.sqrt(1-x[...,6]**2); KB=2*np.pi*x[...,10]*60*CKM/P/c; g=P/(2*np.pi*GMS)*c**3*(x[...,9]+KB)**2/np.sin(i*RAD)**3; mA=g*KB; f1=x[...,0]*86400*x[...,1]**3*(1-x[...,2]**2)**1.5/(2*np.pi*GMS); return mA,g*x[...,9],(f1*mA**2)**(1/3)
m0=mass(x,AST["inc"][0]); md=mass(D,inc); p=lin(t,e,deep,n,tau(t,x[5],x[6],x[7],x[8],x[10])); g=np.linspace(1560,4260,40000); y=tau(g,x[5],x[6],x[7],x[8],x[10])
print(f"   chi2 {2*s.cost:.1f} for {len(s.fun)-15} degrees of freedom, {len(tv)} of 38 velocities used")
for nm,i in (("inner orbit, d",0),("speed of the bright star on it, km/s",1),("wide orbit, d",5),("its eccentricity",6),("radius of the eclipsing pair's wide orbit, light-minutes",10)): print(f"   {nm}: {x[i]:.4f} +- {er_[i]:.4f}")
print(f"   masses (Sun = 1): bright pair {m0[0]:.2f} +- {md[0].std():.2f}, unseen star at least {m0[2]:.2f} +- {md[2].std():.2f}, eclipsing pair {m0[1]:.2f} +- {md[1].std():.2f}")
print(f"   eclipsing pair's own period {p[1][2]:.7f} d; its eclipses move by {y.max()-y.min():.1f} min in all, {np.ptp(p[2]+tau(t,x[5],x[6],x[7],x[8],x[10])):.1f} min between the earliest and the latest of the {len(t)} times")

print("3. Other causes")
r=lin(t,e,deep,n)[2]; S=np.unique(sec); a=np.array([[r[(sec==k)&(deep==d)][0] for k in S] for d in (True,False)]); w=1440/e
ch=lambda c:(lambda A:((t*w-A@np.linalg.lstsq(A,t*w,rcond=None)[0])**2).sum())(np.column_stack(c)*w[:,None]); one=[deep*1.,~deep*1.,n]; sign=np.where(deep,1,-1)
print(f"   deep and shallow eclipses move together: correlation {np.corrcoef(a)[0,1]:.3f}"); print(f"   steady change of the period (parabola): chi2 {ch(one+[(n-n.mean())**2/1e5]):.0f}")
print(f"   slowly turning orbit (deep and shallow in opposite directions), best of all periods 100 to 6000 d: chi2 {min(ch(one+[sign*np.sin(2*np.pi*t/k),sign*np.cos(2*np.pi*t/k)]) for k in np.exp(np.linspace(np.log(100),np.log(6000),6000))):.0f}")
d=np.array([dep[(sec==k)&deep][0] for k in S]); print(f"   correlation of the shift with the eclipse depth: {np.corrcoef(a.mean(0),d)[0,1]:.2f}")
rng=np.random.default_rng(1); c=[]
for _ in range(4000):
    P2,ec,w2,tp=np.exp(rng.uniform(np.log(200),np.log(3000))),rng.uniform(0,.7),rng.uniform(0,360),rng.uniform(0,1); u=lin(t,e,deep,n,0,tau(t,P2,ec,w2,tp*P2,10.)); c.append(u[0] if u[1][3]>0 else 1e9)
print(f"   4000 random orbits with free size: lowest chi2 {min(c):.0f}")

print("4. Comparison binaries, same sectors and code (0.15 min added to each error)")
for nm in sorted({x["star"] for x in rows}-{"TIC 265143271"}):
    t,e,deep,sec,dep=star(nm,2.); e=np.hypot(e,.15); P0={"J1913-7645":1.1074274,"J1915-7623":.6121994,"J1918-7932":1.1537245,"J1919-8158":2.0734844,"J2008-8411":2.0855554,"J2040-7925":2.3194728,"J2110-8225":1.1674679}[nm]; b=count(t,e,deep,np.zeros(len(t)),P0*(1-1e-4),P0*(1+1e-4),P0*2e-7); n=b[0][2]; r=lin(t,e,deep,n)[2]; o=f"   {nm}: {len(t)} times in {len(set(sec))} sectors, scatter {r.std():.2f} min, largest {abs(r).max():.1f} min, chi2 of a constant period {b[0][0]:.0f} for {len(t)-3} dof"
    if nm in OTHER:
        g=np.array(OTHER[nm]); best=None
        for turn in (0,180):
            g1=g[:,0]+[0,0,turn,0]
            for a0 in (1.,5.,10.):
                k=least_squares(lambda x:np.concatenate([lin(t,e,deep,n,tau(t,x[0],np.clip(x[1],0,.95),x[2],x[3],x[4]))[2]/e,(x[:4]-g1)/g[:,1]]),np.r_[g1,a0],x_scale=np.r_[g[:,1],1]); best=k if best is None or k.cost<best.cost else best
        o+=f"; on Gaia's own {g[0,0]:.0f} d orbit, inside its errors: {2*best.cost:.0f} for {len(t)-4} dof"
    print(o)
