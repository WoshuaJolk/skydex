#!/usr/bin/env python3
"""Second program, sharing no code with spectra.py. Needs numpy and the spectra.npz that "spectra.py all" writes in the current folder.
Cross-correlates each spectrum of the second half with medians of inactive stars from the FIRST half, so no star meets its own light.
Prints the calcium cut, the same cut moved 2 nm away as a placebo, and no cut. About 5 minutes."""
import csv,pathlib,numpy as np
c=299792.458; lam=846+0.025*np.arange(961); CA=np.array([850.0352,854.4438,866.4520]); n=4096; L=np.linspace(np.log(847.2),np.log(868.8),n); dv=(L[1]-L[0])*c; lamL=np.exp(L)
R=list(csv.DictReader(open(pathlib.Path(__file__).resolve().parent/"stars.csv"))); z=np.load("spectra.npz"); F=dict(zip(z["ids"].astype(str),z["flux"].astype(float)))
fl=lambda x:float(x) if x else np.nan
def smooth(y,s): k=int(4*s/dv); x=np.arange(-k,k+1)*dv; g=np.exp(-.5*(x/s)**2); return np.convolve(y,g/g.sum(),"same")
def prep(f,m):
    ok=np.isfinite(f); y=np.interp(lamL,lam[ok],f[ok]); k=m.astype(float); return y/(smooth(y*k,900)/np.maximum(smooth(k,900),1e-3))-1
LAG=np.arange(-int(45/dv),int(45/dv)+1); BR=(0,8,15,22,30,40,55); TC=np.arange(3900,5501,200)
def peak(y,t,i):
    a=y[i]-y[i].mean(); cc=[]
    for l in LAG: b=t[i-l]; b=b-b.mean(); cc.append((a@b)/np.sqrt((b@b)*(a@a)))
    j=int(np.argmax(cc))
    if j in(0,len(LAG)-1): return cc[j],np.nan
    u,v,w=cc[j-1:j+2]; return v,(LAG[j]+.5*(u-w)/(u-2*v+w))*dv
def boot(x): g=np.random.default_rng(4); return np.std([np.median(g.choice(x,len(x))) for _ in range(1000)])
Q=[r for r in R if r["half"]=="confirm" and r["source_id"] in F and r["teff_survey"]]; I=[r for r in R if r["half"]=="explore" and r["group"]=="inactive" and r["source_id"] in F and r["teff_survey"]]
act=np.array([r["group"]=="active" for r in Q]); off=np.array([fl(r["rv_gaia"])-fl(r["rv_survey"]) for r in Q]); sv=np.array([r["survey"] for r in Q])
for s in("apogee","galah"): off[sv==s]-=np.median(off[(sv==s)&~act])
for name,cen,w in(("calcium cut, 0.8 nm",CA,.8),("calcium cut, 0.3 nm",CA,.3),("placebo +2 nm, 0.8 nm",CA+2,.8),("placebo -2 nm, 0.8 nm",CA-2,.8),("placebo +2 nm, 0.3 nm",CA+2,.3),("placebo -2 nm, 0.3 nm",CA-2,.3),("nothing cut",CA,-1)):
    m=np.min(abs(lamL[:,None]-cen),1)>w; i=np.where(m)[0]; i=i[(i>LAG[-1])&(i<n-LAG[-1]-1)]; T={}
    for t in TC: a=np.median([prep(F[r["source_id"]],m) for r in I if abs(fl(r["teff_survey"])-t)<=150],0); T[t]=[smooth(a,b) if b else a for b in BR]
    v=np.array([max(peak(prep(F[r["source_id"]],m),x,i) for x in T[TC[np.argmin(abs(TC-fl(r["teff_survey"])))]])[1] for r in Q]); ok=np.isfinite(v)&(abs(v)<12); v0=np.median(v[~act&ok]); k=act&ok
    print("%-22s shift %+.2f | offset before %+.2f ± %.2f, after %+.2f ± %.2f | %d active stars"%(name,np.median(v[k])-v0,np.median(off[k]),boot(off[k]),np.median((off+v-v0)[k]),boot((off+v)[k]),k.sum()),flush=True)
