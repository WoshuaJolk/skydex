"""Delay of the eclipses predicted by the joint fit, 2026-2030, from resampled fits; delay counted from the mean clock"""
from joint import *
def f(a):
    k,i=a;s=Star(k);s.jr={'83624200':3.}.get(k,.1)
    s.sc=SC[k]
    if i:s.shift=np.random.default_rng(i).normal(size=len(s.res(s.x0)))
    p=s.fit().x;T=np.arange(3400,5000,20.);o=dict(P=p[0],e=p[1],w=p[2],T=p[3]);return p[7]*np.sqrt(1-p[4]**2)*8.3168*-z1(T,o)
SC={}
for k in S:
    s=Star(k);r=dict(s.parts(s.x0))['gaia clock'];SC[k]=max(.5,np.sqrt((r**2).sum()/(len(s.t)-2*NH[k]-3)))
if __name__=='__main__':
    from astropy.time import Time
    T=np.arange(3400,5000,20.)
    with Pool(5) as p:
        for k in S:
            d=np.array(p.map(f,[(k,i) for i in range(30)]));m=d[0];e=d[1:].std(0);w=T>3780;a=np.where(w)[0][m[w].argmax()];b=np.where(w)[0][m[w].argmin()];ds=lambda j:Time(T[j]+2457000,format='jd').iso[:7]
            print(k,'range %.1f min; latest %+.1f +- %.1f in %s; earliest %+.1f +- %.1f in %s'%(np.ptp(m),m[a],e[a],ds(a),m[b],e[b],ds(b)),'| %s %.1f'%('now',np.interp(4402,T,m)),flush=True)
