"""Shows that search.py runs, and what its answers are worth, on three invented skies (no data needed; about a minute).
Each sky: 40 pieces, about 25 degrees across, some 116,000 stars with random places, motions, colors and brightness (the real sky holds about 8 times as many).
1. nothing else: no track expected   2. plus a thin stream (it can come out as two pieces)   3. plus a wide cloud of old stars, about 5 degrees across
The search reports the cloud, too, and shuffling the motions makes both vanish. Only the shape test tells them apart.
usage: python demo.py     (needs numpy, scipy, astropy, astropy_healpix; ends with an error if an answer isn't the expected one)"""
import sys
import numpy as np
from search import *
RA,DEC,DM=200.,45.,15.5
rng=np.random.default_rng(5); mid=vec(RA,DEC); e0,n0=basis(mid)
def pack(v,pm,g,c):
    p=np.asarray(H.lonlat_to_healpix(*(z*u.deg for z in lonlat(v)))); er=.02*10**(.2*np.maximum(g-16,0)); m=np.array(turn(v,*pm,PF))+er*rng.normal(0,1,(2,len(g))); c=c+rng.normal(0,1,len(g))*np.where(g>18,.02*10**(.32*(g-18)),.02)
    k=np.isin(p,TILES)&(er<.35)&(abs(m)<9.5).all(0)&(g<20.9)&(g>13); return dict(v=v[:,k].astype('f4'),T=p[k].astype('i4'),m=m[:,k].astype('f4'),G=g[k].astype('f4'),c=c[k].astype('f4'),g=g[k].astype('f4'),e=er[k].astype('f4'))
a,d=H.healpix_to_lonlat(np.arange(3072)); TILES=np.flatnonzero(mid@vec(a.deg,d.deg)>np.cos(12.8*D2R))
def field(n=200000):
    z=rng.uniform(np.cos(17*D2R),1,n); f=rng.uniform(0,2*np.pi,n); q=np.sqrt(1-z*z); v=z*mid[:,None]+q*np.cos(f)*e0[:,None]+q*np.sin(f)*n0[:,None]; g=13+7.9*rng.power(2.2,n); near=rng.random(n)<.6
    return pack(v,np.where(near,rng.normal(0,[[3.5],[3.]],(2,n))+[[-3.],[-3.]],rng.normal(0,1.6,(2,n))+[[-.6],[-1.2]]),g,np.where(rng.random(n)<.5,rng.normal(.85,.14,n),rng.normal(1.6,.4,n)))
def group(n,length,thick,tilt=35.,pm=(-2.6,1.4)):
    """n stars of one old group at one distance, along a great circle through the middle"""
    t=tilt*D2R; ax=np.array([mid,np.cos(t)*e0+np.sin(t)*n0,-np.sin(t)*e0+np.cos(t)*n0]); x=rng.uniform(-length/2,length/2,n); v=ax.T@vec(x,rng.normal(0,thick,n)); M=np.log10(rng.uniform(1,10**(.3*7),n))/.3-1.8; k=M+DM<20.6; v,M=v[:,k],M[k]
    return pack(v,np.array(pm)[:,None]*np.ones((2,k.sum())),M+DM,np.interp(M,MB,CB)+rng.normal(0,.03,k.sum()))
add=lambda *S:{k:np.concatenate([s[k] for s in S],-1) for k in S[0]}
if __name__=='__main__':
    sky=field(); bad=0; print(len(sky['T']),'invented stars in',len(TILES),'pieces of sky')
    for name,x,want in (('nothing planted',None,None),('a thin stream',group(90,26,.3),'thin'),('a wide cloud',group(2000,40,2.5),'wide')):
        S=sky if x is None else add(sky,x); F,X=search(S); mix=[len(search(S,exchange(S,np.random.default_rng(i),8))[1]) for i in range(2)]
        print(f"\n{name}{'' if x is None else ' ('+str(len(x['T']))+' stars seen)'}: {len(X)} track(s), {sum(mix)} in two shuffled skies"); [show(S,F,t) for t in X]
        ok=(len(X)==0) if want is None else (len(X)>0 and form(S,F,X[0])[2]==want); bad+=(not ok) or sum(mix)>0
    sys.exit('\nnot as expected' if bad else 0)
