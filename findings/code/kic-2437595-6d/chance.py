"""Own-star chance test: shuffle each quarter in time many times, run the full 0.8-30 d search each time. fa70.py KIC n"""
import sys,time,numpy as np
from fastbox import scan,best
import vetmany
from vetmany import lc
k,n=int(sys.argv[1]),int(sys.argv[2]); t,y,e,q=lc(k); T0=time.time(); g,P,ph,w=best(scan(t,y,e)); r=best(scan(t,y,e),1); rng=np.random.default_rng(3); keep=np.abs((t/P-ph+.5)%1-.5)*P>w*.75; t2,y2,e2,q2=(v[keep] for v in (t,y,e,q)); A=[];B=[]
for i in range(n):
    z=y2.copy(); o=e2.copy()
    for u in np.unique(q2):
        j=np.where(q2==u)[0]; s=rng.integers(1,len(j)); z[j]=np.roll(z[j],s); o[j]=np.roll(o[j],s)
        if rng.random()<.5: z[j]=z[j][::-1]; o[j]=o[j][::-1]
    c=scan(t2,z,o); A.append(best(c)[0]); B.append(best(c,1)[0])
A=np.sort(np.array(A+B)); print(f"KIC {k}: dip strength {g:.1f} (S/N {g**.5:.2f}) at {P:.4f} d; strongest brightening {r[0]:.1f} ({r[0]**.5:.2f})"); print(f"{len(A)} shuffled searches: median S/N {np.median(A)**.5:.2f}, 95% {np.quantile(A,.95)**.5:.2f}, highest {A[-1]**.5:.2f} | as strong as the signal: {(A>=g).sum()}"); b=np.diff(np.r_[0,A])[1:]; m=len(A)//5; s=(A[-m:]-A[-m-1]).mean(); print("extrapolated chance per star: %.1e (tail slope %.2f)"%(m/len(A)*np.exp(-(g-A[-m-1])/s),s),round(time.time()-T0),"s")
