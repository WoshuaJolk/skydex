"""How deep must a repeating dip, or how strong a wave, be to be found in the TESS data?"""
import numpy as np
from astropy.timeseries import LombScargle as LS,BoxLeastSquares as BLS
from multiprocessing import Pool
t,f,e,s=np.loadtxt('tess_lc.txt').T;T0=12.7
def one(a):
    d,P,ph=a;x=((t/P+ph)%1)*P;g=f-d*(x<.25);q=np.exp(np.linspace(np.log(P)-2e-4,np.log(P)+2e-4,60));return BLS(t,g,e).power(q,[.2,.3]).depth_snr.max()>T0*1.2
def wav(a):
    A,P,ph=a;g=f+A*np.sin(2*np.pi*(t/P+ph));fr=np.array([1/P]);p=np.mean([LS(t[s==q],g[s==q],e[s==q]).power(fr,normalization='psd')[0] for q in np.unique(s)]);return p>9.8*1.5
if __name__=='__main__':
    r=np.random.default_rng(1)
    with Pool(8) as p:
        for d in(.0025,.005,.01):print('dip depth %.2f%%, 6 hours long, every 5 to 30 d: found %d of 24'%(100*d,sum(p.map(one,[(d,r.uniform(5,30),r.random()) for _ in range(24)]))))
        for A in(.0005,.001,.002):print('wave half-height %.2f%%, 0.3 to 6 d (slower waves are removed by the 3 d filter): found %d of 24'%(100*A,sum(p.map(wav,[(A,np.exp(r.uniform(np.log(.3),np.log(6))),r.random()) for _ in range(24)]))))
