"""Doppler factor from the star's own SDSS spectrum: change of Kepler light = B * v/c, with B = photon-weighted mean of 5 + dlnF/dlnλ."""
import numpy as np
from astropy.io import fits
from scipy.interpolate import UnivariateSpline
d=fits.open('sdss.fits')[1].data; l=10**d['loglam']; f=d['flux'].astype(float); iv=d['ivar']
K=np.array([[400,.0],[420,.10],[430,.37],[440,.47],[460,.51],[480,.54],[500,.56],[520,.575],[540,.59],[560,.61],[580,.625],[600,.64],[620,.64],[640,.64],[660,.635],[680,.63],[700,.62],[720,.61],[740,.59],[760,.575],[780,.55],[800,.52],[820,.47],[840,.40],[860,.28],[880,.16],[900,.0]])
T=np.interp(l/10,K[:,0],K[:,1],0,0)
def ext(l,ebv):  # CCM optical, R=3.1
    y=1e4/l-1.82; a=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.77530*y**6+.32999*y**7; b=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.30260*y**6-2.09002*y**7; return 10**(-.4*ebv*3.1*(a+b/3.1))
def B(f,ebv,T=T):
    # direct: shift the intrinsic spectrum by v, redden, integrate photons
    v=300/299792.458; F0=f/ext(l,ebv); S=np.convolve(np.pad(F0,2,'edge'),np.ones(5)/5,'valid')
    def cnt(b): lam=l*(1+b); return np.trapezoid(np.interp(lam,l,S)*(1+5*b)*ext(l,ebv)*T*l,l)
    return (cnt(v)-cnt(-v))/(2*v)/cnt(0)
for e in (0,.03,.05,.08): print('reddening',e,'factor B %.3f'%B(f,e))
x=1.43878e8/(6300*np.array([8000.,9000,10000,12000])); print('black body at 630 nm, 8000/9000/10000/12000 K',np.round(x*np.exp(x)/(np.exp(x)-1),2))
for tilt in (-.05,.05): print('spectrum tilted by %+.0f%% over the band'%(100*tilt),'%.3f'%B(f*(1+tilt*(l-6300)/2000),.04))
