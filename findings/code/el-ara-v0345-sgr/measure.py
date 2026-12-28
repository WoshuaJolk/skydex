"""Periods of EL Ara, V0345 Sgr and two steady Miras (DL Pav, QX Ara) from the attached tables. Takes a few minutes.
usage: uv run --with numpy,scipy,pandas python measure.py > measure_output.txt

A. Period in each time window. Light curve = mean + 2 harmonics; every period from 150 to 420 days is tried, no catalogue value is used. Years = first and last night on which the star was seen.
   Nights on which the star was not seen count as "fainter than the plate limit" and cost only if the curve is brighter than that.
B. One count of cycles through plates, ASAS-3 and Gaia: constant period, steadily changing period, and change with a bend.
C. Test of B: fitted without the plates of even years, how well does it predict them?
D. NEOWISE infrared visits (2014 to 2024), not used in A to C.
Writes periods.csv and models.csv; blind_test.py uses models.csv."""
import numpy as np,pandas as pd,sys
from scipy.optimize import minimize
K=2; YR=lambda y: 2451544.5+(y-2000)*365.25; YE=lambda t: 2000+(t-2451544.5)/365.25; rd=lambda f: pd.read_csv(f+'.csv'); PL,AS,GA,NE=map(rd,('plates','asas3','gaia','neowise')); RG=np.diag([1e-6,.04,.04,.5,.5])  # weak pull of the harmonics to zero
SIG=dict(plates=.45,asas3=.35,gaia=.3)          # scatter of a Mira about a strictly repeating curve, mag
def des(ph): return np.stack([np.ones_like(ph)]+[g(2*np.pi*j*ph) for j in range(1,K+1) for g in (np.cos,np.sin)],-1)
def solve(ph,m,s,pl=None,l=None):
    """best curve for given phases; returns capped chi2 and the curve"""
    A=des(ph)/s; y=m/s; N=A.T@A+RG; v=A.T@y; p=np.linalg.solve(N,v); q=0.
    if pl is not None and len(pl):
        B=des(pl)/.5; L=(l-.3)/.5
        for _ in range(6): k=L-B@p>0; p=np.linalg.solve(N+B[k].T@B[k],v+B[k].T@L[k])
        q=np.minimum(np.clip(L-B@p,0,None)**2,9).sum()
    return np.minimum((y-A@p)**2,16).sum()+q,p
def plates(n,a=1880,b=2000):
    z=PL[(PL.star==n)&PL.year.between(a,b)]; d=z[z.seen==1]; u=z[(z.seen==0)&(z.mag>PL[(PL.star==n)&(PL.seen==1)].mag.quantile(.05))]; return d.jd.values,d.mag.values,u.jd.values,u.mag.values
def window(n,src,a,b,lo=150,hi=420):
    if src=='plates': t,m,tl,l=plates(n,a,b)
    else: z={'asas3':AS,'gaia':GA}[src]; z=z[(z.star==n)&z.year.between(a,b)]; t,m,tl,l=z.jd.values,z.mag.values,np.array([]),np.array([])
    if len(t)<15: return None
    t0=t.mean(); T=t.max()-t.min(); f=np.arange(1/hi,1/lo,1/(T*12)); c=np.array([solve(q*(t-t0),m,SIG[src],q*(tl-t0),l)[0] for q in f]); i=c.argmin(); h=f[i]+np.linspace(-1,1,81)/(T*4); ch=np.array([solve(q*(t-t0),m,SIG[src],q*(tl-t0),l)[0] for q in h]); j=ch.argmin(); P=1/h[j]; s=max(ch[j]/max(len(t)-6,1),1); ok=h[(ch-ch[j])/s<1]; e=(1/ok.min()-1/ok.max())/2; w=.022*P/np.sqrt(max(T/P,1)); far=abs(np.log(f*P))>.05
    return dict(P=P,err=np.hypot(e,w),first=YE(t.min()),last=YE(t.max()),nights=len(t),limits=len(tl),rival=1/f[far][c[far].argmin()],margin=(c[far].min()-ch[j])/s)
W=[('plates',1889,1912),('plates',1912,1930),('plates',1930,1940),('plates',1940,1955),('plates',1965,1991),('asas3',2000,2010),('gaia',2014,2021)]
print('A. Period by window (days; the error adds 2.2% random wander per cycle to the fit error)'); O=[]
for n in ('EL Ara','V0345 Sgr','DL Pav','QX Ara'):
    for s,a,b in W:
        r=window(n,s,a,b)
        if r: print(f"{n:10s} {s:7s} {r['first']:.1f}-{r['last']:.1f}: {r['P']:.1f} +- {r['err']:.1f}   ({r['nights']} nights seen, {r['limits']} limits; next best period more than 5% away {r['rival']:.0f}, worse by {r['margin']:.0f})",flush=True); O.append(dict(star=n,source=s,start=a,end=b,**{k:round(float(v),2) for k,v in r.items()}))
pd.DataFrame(O).to_csv('periods.csv',index=False)
X=lambda t: (np.asarray(t)-YR(1960))/36525; F=lambda g,t: g[0]*X(t)+g[1]*X(t)**2/2+g[2]*X(t)**3/6; PER=lambda g,y: 36525/(g[0]+g[1]*X(YR(y))+g[2]*X(YR(y))**2/2)
def chi(g,D,L): return sum(solve(F(g,t),m,s,*((F(g,L[0]),L[1]) if i==0 else ()))[0] for i,(t,m,s) in enumerate(D))
def quick(ga,gb,D):          # many models at once, detections only
    o=np.zeros(len(ga))
    for t,m,s in D: A=des(np.outer(ga,X(t))+np.outer(gb,X(t)**2/2))/s; y=m/s; N=np.einsum('fni,fnj->fij',A,A,optimize=True)+RG; v=np.einsum('fni,n->fi',A,y); p=np.linalg.solve(N,v[...,None])[...,0]; o+=np.minimum((y-np.einsum('fni,fi->fn',A,p))**2,16).sum(1)
    return o
def nm(f,x,d): return minimize(f,x,method='Nelder-Mead',options=dict(initial_simplex=[x]+[list(np.add(x,[d[j] if j==i else 0 for j in range(len(x))])) for i in range(len(x))],maxiter=500,xatol=1e-4,fatol=.05))
def models(D,L):
    f=np.arange(36525/360,36525/200,.05); c=np.concatenate([quick(q,q*0,D) for q in np.array_split(f,20)]); k=min((nm(lambda v: chi((v[0],0,0),D,L),[f[i]],[.03]) for i in np.argsort(c)[:4]),key=lambda r:r.fun)
    e=np.arange(36525/360,36525/200,.3); a,b=[v.ravel() for v in np.meshgrid(e,e)]; g2=(b-a)/1.25; g1=a+.7*g2; c=np.concatenate([quick(q,r,D) for q,r in zip(np.array_split(g1,len(g1)//400+1),np.array_split(g2,len(g1)//400+1))]); S=[nm(lambda v: chi((v[0],v[1],0),D,L),[g1[i],g2[i]],[.05,.1]) for i in np.argsort(c)[:12]]; S.sort(key=lambda r:r.fun); l=S[0]
    C=[nm(lambda v: chi(v,D,L),[r.x[0],r.x[1],z],[.05,.1,1.5]) for r in S[:4] for z in (-8,0,8)]; c=min(C,key=lambda r:r.fun); return (k.x[0],0,0),(*l.x,0),tuple(c.x),(k.fun,l.fun,c.fun)
def sets(n,even=None):
    t,m,tl,l=plates(n); a,b=[x[x.star==n] for x in (AS,GA)]; y=lambda t: np.floor(2000+(t-YR(2000))/365.25).astype(int)%2==0; k,kl=(np.ones(len(t),bool),np.ones(len(tl),bool)) if even is None else (y(t)==even,y(tl)==even); return [(t[k],m[k],SIG['plates']),(a.jd.values,a.mag.values,SIG['asas3']),(b.jd.values,b.mag.values,SIG['gaia'])],(tl[kl],l[kl])
MOD=[]; print('\nB. One count of cycles, 1890s to 2020; C. prediction of the even years')
for n in ('EL Ara','V0345 Sgr','DL Pav','QX Ara'):
    D,L=sets(n); k,l,c,q=models(D,L); MOD+=[dict(star=n,model=lab,g0=g[0],g1=g[1],g2=g[2],peak_phase=np.argmin(des(np.linspace(0,1,1000,endpoint=False))@solve(F(g,D[2][0]),D[2][1],D[2][2])[1])/1000) for lab,g in (('constant',k),('steady',l),('bend',c))]; print(f"{n}: misfit constant {q[0]:.0f} (best {36525/k[0]:.1f} d), steady change {q[1]:.0f}, with a bend {q[2]:.0f}, for {sum(len(d[0]) for d in D)} nights"); 
    for lab,g in (('steady',l),('bend',c)): print(f"   {lab:7s}",'  '.join(f'{y}: {PER(g,y):.1f}' for y in (1900,1920,1940,1960,1980,2005,2017)),f' change 1900 to 2017 {100*(PER(g,2017)/PER(g,1900)-1):+.1f}%')
    D1,L1=sets(n,False); D2,L2=sets(n,True); k,l,c,_=models(D1,L1)
    for lab,g in (('constant',k),('steady',l),('bend',c)):
        p=solve(F(g,D1[0][0]),D1[0][1],SIG['plates'],F(g,L1[0]),L1[1])[1]; r=abs(D2[0][1]-des(F(g,D2[0][0]))@p); print(f"   even years, {lab:8s}: median miss {np.median(r):.2f} mag on {len(r)} nights; brighter than the plate limit by over 0.3 mag on {(des(F(g,L2[0]))@p<L2[1]-.3).sum()} of {len(L2[0])} nights without the star",flush=True)
pd.DataFrame(MOD).to_csv('models.csv',index=False)   # cycle count = g0 X + g1 X^2/2 + g2 X^3/6 with X in centuries from 1960; peak_phase = maximum in Gaia light
print('\nD. NEOWISE')
for n in ('EL Ara','V0345 Sgr'):
    z=NE[NE.star==n]; t=z.jd.values; f=np.arange(1/400,1/180,1/(3700*40)); r=[]
    for q in f:
        A=des(q*(t-t[0]))[:,:3]; r.append(sum(len(t)*np.log(((y-A@np.linalg.lstsq(A,y,rcond=None)[0])**2).sum()) for y in (z.w1.values,z.w2.values)))
    r=np.array(r); i=r.argmin(); near=abs(np.log(f/f[i]))<.05; ok=1/f[near&(r-r[i]<4)]; print(f"{n}: {len(t)} visits {z.year.min():.1f} to {z.year.max():.1f}, best {1/f[i]:.1f} d (about 2 sigma: {ok.min():.0f} to {ok.max():.0f}); next best {1/f[~near][r[~near].argmin()]:.0f} d, worse by {r[~near].min()-r[i]:.0f}")
