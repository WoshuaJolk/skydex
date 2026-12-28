"""How far the orbit has tipped, and when the eclipse ends, for two round stars"""
import numpy as np
N=80;_r=(np.arange(N)+.5)/N
def hid(d,k,u=.55):
    c=np.clip((d**2+_r**2-k*k)/(2*max(d,1e-9)*_r),-1,1);w=_r*(1-u*(1-np.sqrt(1-_r**2)));return (np.arccos(c)/np.pi*w).sum()/w.sum()
def dep(d,k,L):return hid(d,k)/(1+L)
def inv(D,k,L):
    g=np.linspace(0,1+k,600);h=np.array([dep(x,k,L) for x in g])
    return np.nan if D>h.max() else g[np.flatnonzero(h>=D)[-1]]
for k in(.6,.8,1.,1.3):
    for L in(.05,.2):
        for nm,D in(('lower fall',(.105,.078)),('upper fall',(.105,.062))):
            a,b=[inv(x,k,L)/(1+k) for x in D];r=(b-a)/6.;old=inv(.33,k,L)/(1+k);print('k %.1f light of 2nd %.2f %s: path 2020 %.3f, 2026 %.3f (1 = no eclipse), end about %.0f; path in 1945 %.3f, mean speed 1945-2020 %.4f per year, now %.4f'%(k,L,nm,a,b,2026.1+(1-b)/r,old,(a-old)/75,r))
