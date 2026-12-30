"""Joint orbit from raw Gaia passes and Gaia speeds, with a companion that may give light.
Kinds: dark; pair (two equal normal stars); wdms (a white dwarf of W suns + one normal star); free (sky orbit = beta x speed orbit).
Light of a normal star of a given mass: Pecaut & Mamajek table (mam.txt). Visible star: absolute G from its parallax and extinction."""
import csv,sys,re,numpy as np
from scipy.optimize import least_squares
import jf
from jf import model
ID={'one':'4523288483311597056','two':'4248854126236360448','three':'6557083934663290752'}
AG={'one':.436,'two':.178,'three':.063};G={'one':12.999,'two':12.927,'three':12.111};P0={'one':3.69,'two':6.06,'three':5.20}
# host mass and error: Gaia photometric (ap_xp FLAME), entry's value
MH={'one':(1.37,.11),'two':(1.32,.19),'three':(1.16,.06)};ME={'one':(1.63,.11),'two':(1.39,.11),'three':(1.07,.11)}
T=sorted((float(l.split()[-2]),float(l.split()[13])) for l in open('mam.txt') if len(l.split())>25 and re.match(r'^[FGKM][\d.]+V ',l) and '...' not in (l.split()[-2],l.split()[13]) and float(l.split()[-2])>=.078)
MM,GG=np.array(T).T
def light(m):return 10**(-.4*np.interp(m,MM,GG))
jf.S.update({k:(ID[k],1.,.1,P0[k]) for k in ID})
def load(k):
    d=jf.load(k);d['k']=k;v,s,t=d['v'],d['sv'],d['tv'];return d
def beta(d,plx,M1,M2,kind,W=.6):
    if kind=='dark':return 1.
    L1=10**(-.4*(G[d['k']]-AG[d['k']]+5*np.log10((plx+d['zp'])/100)))
    L2=2*light(M2/2) if kind=='pair' else 3*light(M2/3) if kind=='three' else light(max(M2-W,.078)) if kind=='wdms' else light(M2) if kind=='single' else 0
    F=L2/(L1+L2);return 1-F*(M1+M2)/M2
def res(x,d,kind,pr,W=.6,b=None,full=False):
    q,M1=x[:7],x[7];plx=d.get('plx',1.);be=b if b is not None else beta(d,plx,M1,q[6],kind,W)
    o,rv,K=model(q,d,M1,be);w=1/np.hypot(d['s'],d['ja']);S,C=np.sin(d['psi']),np.cos(d['psi'])
    A=np.array([S,C,S*d['t'],C*d['t'],d['f']+o]).T*w[:,None];y=(d['y']-o*d['zp'])*w;p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p
    wv=1/np.hypot(d['sv'],d['jv']);g=np.sum(wv*wv*(d['v']-rv))/np.sum(wv*wv);r2=(d['v']-rv-g)*wv
    if full:return r1,r2,p,g,K,be
    return np.r_[r1,r2,[(M1-pr[0])/pr[1]]]
LO=np.array([np.log(.5),0,-99,-99,-99,-.9999,.1,.5]);HI=np.array([np.log(60),.97,99,99,99,.9999,8,3.])
def fit(d,X,kind,pr,W=.6,b=None,nf=100):
    best=None
    for x in X:
        x=np.clip(x,LO+1e-6,HI-1e-6);r=least_squares(res,x,bounds=(LO,HI),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(d,kind,pr,W,b),max_nfev=nf)
        if best is None or 2*r.cost<best[0]:best=(2*r.cost,r.x)
    return best
def starts(k,n,seed=1):
    r=np.random.default_rng(seed);P=P0[k];return [[np.log(P),r.uniform(.1,.6),r.uniform(-.5,.5)*P,r.uniform(0,6.28),r.uniform(0,6.28),r.uniform(-.8,.8),1.5,MH[k][0]] for _ in range(n)]
def clean(d,x,kind,pr,clip=4):
    """set the plain-noise terms so each data set has chi2 = its degrees of freedom; drop speeds more than clip sigma off"""
    r=res(x,d,kind,pr,full=True);k=abs(r[1])<clip;d['drop']=d.get('drop',0)+int((~k).sum())
    for a in('tv','v','sv'):d[a]=d[a][k]
    for key,i,n in(('ja',0,len(d['y'])-9),('jv',1,len(d['v'])-3)):
        for j in np.r_[0,np.geomspace(.003,3,200)]:
            d[key]=j
            if np.sum(res(x,d,kind,pr,full=True)[i]**2)<=n:break
def prep(k,pr=None,n=30):
    pr=pr or MH[k];d=load(k);d['jv']=1.;d['ja']=.02;c,x=fit(d,starts(k,n),'dark',pr,nf=40);clean(d,x,'dark',pr);c,x=fit(d,[x],'dark',pr);d['plx']=res(x,d,'dark',pr,full=True)[2][4];c,x=fit(d,[x],'dark',pr);return d,c,x
def alts(d,x,kind,pr,W=.6):
    return fit(d,[np.r_[x[:6],m,x[7]] for m in(x[6],x[6]*1.15,x[6]*1.4)],kind,pr,W)
def job(a):
    k,lab,pr=a;d,c0,x0=prep(k,pr);r=res(x0,d,'dark',pr,full=True);o=f"== {k} {ID[k]} host prior {pr} ({lab}) passes {len(d['y'])} speeds {len(d['v'])} dropped {d['drop']} noise {d['ja']:.3f} mas {d['jv']:.2f} km/s parallax {d['plx']:.3f}+{d['zp']:.3f} M_G {G[k]-AG[k]+5*np.log10((d['plx']+d['zp'])/100):.2f}\n  dark: chi2 {c0:.1f} P {np.exp(x0[0])*365.25:.1f} d e {x0[1]:.3f} tilt {np.degrees(np.arccos(x0[5])):.1f} K {r[4]:.2f} host {x0[7]:.2f} companion {x0[6]:.2f}"
    B=np.arange(.6,1.31,.02);Z=[];x=x0
    for b in B:c,x=fit(d,[x],'free',pr,b=b);Z.append(c)
    Z=np.array(Z);j=Z.argmin();ok=B[Z<Z.min()+1];ok2=B[Z<Z.min()+4];o+=f"\n  sky/speed ratio {B[j]:.2f} ({ok.min():.2f}..{ok.max():.2f}; 2 sigma {ok2.min():.2f}..{ok2.max():.2f}); dark costs {c0-Z.min():+.1f}"
    for lab,kind,W in(('two equal normal stars','pair',0),('three equal normal stars','three',0),('one normal star','single',0),('normal star + .6 white dwarf','wdms',.6),('normal star + .8 white dwarf','wdms',.8),('normal star + 1.0 white dwarf','wdms',1.),('normal star + 1.2 white dwarf','wdms',1.2)):
        c,x=alts(d,x0,kind,pr,W);r=res(x,d,kind,pr,W,full=True);o+=f"\n  {lab:30s} chi2 against dark {c-c0:+6.1f}  host {x[7]:.2f} companion {x[6]:.2f} ratio {r[5]:.3f} K {r[4]:.2f}"
    return o
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:
        for o in p.imap(job,[(k,l,q[k]) for k in ID for l,q in(('Gaia colours',MH),('entry',ME))]):print(o,flush=True)
