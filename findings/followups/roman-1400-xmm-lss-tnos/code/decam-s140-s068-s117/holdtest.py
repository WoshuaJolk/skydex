"""Score unused images at the frozen forecast, against the same track shifted across the sky."""
import sys,collections; from search import *
i=sys.argv[1]; o=objs([i])[i]; p,ch=pickle.load(open(f'orbit_{i}.pkl','rb')); fs=sorted(glob.glob(f'hold/{i}_*.npz')); M=load(o,fs,static=False)
def track(p,T): return o.proj(o.sky(p,utc2tdb(T),obs_ctio(T))[0])
T=np.array([m['mjd'] for m in M]); P=track(p,T); s=np.array([m['s'] for m in M])
def val(dx,dy):
    v=np.zeros(len(M))
    for k,m in enumerate(M):
        a=int(round((P[k,0]+dx)/PX))-m['lo'][0]; b=int(round((P[k,1]+dy)/PX))-m['lo'][1]
        if 0<=a<m['im'].shape[1] and 0<=b<m['im'].shape[0]: v[k]=m['im'][b,a]
    return v
g=np.arange(-60,60.1,2.5); C=[(x,y) for x in g for y in g if 8<np.hypot(x,y)<=60]; V0=val(0,0); VC=np.array([val(*c) for c in C])
sets={'g band 2025-26':[m['band']=='g' and m['mjd']>60750 for m in M],'2024 r+i':[m['band'] in 'ri' and 60400<m['mjd']<60750 for m in M],'2024 g':[m['band']=='g' and 60400<m['mjd']<60750 for m in M],'all unused':[True]*len(M)}
sc=lambda v,k:(v[...,k]*s[k]).sum(-1)/np.sqrt(((v[...,k]!=0)*s[k]**2).sum(-1).clip(1e-9))
for n,k in sets.items():
    k=np.array(k)
    if not k.any(): continue
    a=sc(V0,k); c=sc(VC,k); N=collections.defaultdict(float)
    for q in np.where(k)[0]: N[M[q]['night']]+=V0[q]*s[q]
    big=[(sc(np.array(val(x,y)),k),x,y) for x in np.arange(-2.16,2.2,.27) for y in np.arange(-2.16,2.2,.27)]; b=max(big)
    print(f"{n}: images {k.sum()} nights {len(N)} positive {sum(v>0 for v in N.values())} score {a:.2f} | shifted: mean {c.mean():.2f} sd {c.std():.2f} max {c.max():.2f} of {len(c)}, at or above {int((c>=a).sum())} | best within 2.2\" {b[0]:.2f} at ({b[1]:.2f},{b[2]:.2f})")
