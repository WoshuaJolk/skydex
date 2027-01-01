"""Binned TESS fold (spin removed) for the Skydex chart. usage: make_fold.py NUMBER SECTOR PERIOD_H
Prints CSV rows hours,mag,err: 0.25 h bins over one cycle, zero at the deeper dip."""
import sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rep
num,sec,P=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])
t,r,_,_=rep.prep(os.path.join('data' if not os.path.exists('lc') else '.','lc',f'{num}_s{sec}.npz'),num)
h=(t*24)%P; nb=int(P/0.25); e=np.linspace(0,P,nb+1); c=(e[1:]+e[:-1])/2
m=np.array([np.nanmedian(r[(h>=e[i])&(h<e[i+1])]) if ((h>=e[i])&(h<e[i+1])).sum()>3 else np.nan for i in range(nb)])
s=np.array([1.2533*np.nanstd(r[(h>=e[i])&(h<e[i+1])])/np.sqrt(max(1,((h>=e[i])&(h<e[i+1])).sum())) for i in range(nb)])
sm=np.convolve(np.nan_to_num(m),np.ones(5)/5,'same'); k=int(np.nanargmax(sm)); z=c[k]
x=((c-z+0.25*P)%P)-0.25*P
o=np.argsort(x)
for i in o:
    if np.isfinite(m[i]): print(f'{x[i]:.2f},{m[i]:.4f},{s[i]:.4f}')
