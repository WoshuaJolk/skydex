"""Run with Python, NumPy and pandas. Plotting also needs Matplotlib and Pillow."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
root = Path(__file__).resolve().parent
a = pd.read_csv(root/"photometry.csv")
t = np.sort(a.t[a.dm>.6].values)
assert len(t)==7
base = t[-1]-t[0]
freq = np.arange(int(base/10)+1,int(base*36)+1)/base
phase = (np.outer(freq,t-t[0])+.5)%1-.5
solutions=[]
for f in freq[np.ptp(phase,axis=1)/freq*1440<12]:
    n = np.rint((t-t[0])*f)
    slope, t0 = np.polyfit(n,t,1)
    p = 1440*slope
    off = ((a.t-t0)*1440+p/2)%p-p/2
    sel = off[a.dm>.6]
    reject = (a.dm<.18)&(off>=sel.min())&(off<=sel.max())
    if not reject.any():
        solutions.append((np.ptp(sel),p,t0))
width,p,t0=min(solutions)
print("Number of passing cycle counts, span (min), period (min), reference MJD",len(solutions),width,p,t0)
assert abs(p-97.576317752)<1e-6
def offset(t):
    return ((t-t0)*1440+p/2)%p-p/2
a["dt"]=offset(a.t)
ps=pd.read_csv(root/"ps1.csv")
ps["dt"]=offset(ps.t)
flag=(ps.dm>.4)&(ps.dm>4*ps.err)
print("PS1 fades",ps[flag].sort_values("dt"))
days,grp=np.unique(np.floor(ps.t),return_inverse=True)
rng=np.random.default_rng(415)
shift=(rng.uniform(0,p,(50000,len(days)))[:,grp]+ps.dt.values+p/2)%p-p/2
actual=sum(flag&(ps.dt.abs()<3))
print("PS1 in window, number as large in 50000 day shifts",actual,sum(((abs(shift)<3)&flag.values).sum(axis=1)>=actual))
def depth(y,mask):
    inside,outside=y[mask],y[~mask]
    d=outside.mean()-inside.mean()
    se=np.sqrt(inside.var()/len(inside)+outside.var()/len(outside))
    return d,se,d/se
for sector,halfwidth in [(51,5),(91,3)]:
    z=pd.read_csv(root/f"s{sector}.csv")
    x=offset(z.t.values)
    y=z.flux.values
    q=abs(x)<halfwidth
    print("TESS",sector,len(x),sum(q),depth(y,q))
    for m in [z.t.values<z.t.median(),z.t.values>=z.t.median()]:
        print("half",depth(y[m],q[m]))
rng=np.random.default_rng(414)
idx=np.floor(z.t-z.t.min()).astype(int).values
observed=depth(y,q)[2]
count=0
for _ in range(3000):
    shuffled=(x+rng.uniform(0,p,idx.max()+1)[idx]+p/2)%p-p/2
    count+=depth(y,abs(shuffled)<3)[2]>=observed
print("TESS S91 as large in 3000 day shifts",count)
if "--plot" in sys.argv:
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(3,1,figsize=(8,7.7),sharex=True,layout="constrained")
    fig.suptitle("J1433−0655   |   A possible eclipse every 97.58 minutes",size=15,weight="bold")
    for b,data,bands in [(axes[0],a,["G","zg","zr","zi"]),(axes[1],ps,["ps3","ps4","ps5"])]:
        for col,k in zip(["#174064","#078575","#b04925","#7e5aaa"],bands):
            w=data[(data.band==k)&(data.dt.abs()<19)]
            labels={"G":"Gaia G","zg":"ZTF g","zr":"ZTF r","zi":"ZTF i","ps3":"PS1 i","ps4":"PS1 z","ps5":"PS1 y"}
            b.errorbar(w.dt,w.dm,w.err,fmt="o",ms=4,lw=1,label=labels[k],color=col)
        b.set(ylabel="Δ magnitude",ylim=(2.15,-.7))
        b.legend(loc="lower right",ncol=len(bands),fontsize=9,frameon=False)
    mid=np.arange(-18,19,2)
    bins=[y[abs(x-j)<1] for j in mid]
    b=axes[-1]
    b.errorbar(mid,[v.mean() for v in bins],[v.std()/np.sqrt(len(v)) for v in bins],
               fmt="o-",lw=1.5,capsize=2,color="#087d77",label="TESS sector 91")
    b.set(ylabel="Residual flux (e−/s)",xlabel="Minutes from the fitted reference phase",xlim=(-19,19))
    b.legend(frameon=False,loc="lower right")
    for b in axes:
        b.spines[["top","right"]].set_visible(False)
        b.axvspan(-3,3,color="#087d77",alpha=.1)
    fig.savefig(root.parents[1]/"assets"/root.name/"evidence.webp",dpi=165,pil_kwargs={"quality":88})
