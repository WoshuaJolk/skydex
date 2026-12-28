"""Brightness check, next eclipses, companion mass for an assumed main star, and depth limit at the second conjunction"""
import numpy as np,datetime
P,T0,s=45.094343,2833.53297,1.0e-5
print('next eclipses (barycentric):')
for n in range(35,60):
    t=T0+n*P;d=datetime.datetime(2014,12,8,12)+datetime.timedelta(days=t)
    if t>4402:print('  ',n,d.strftime('%Y-%m-%d %H:%M'),'+- %.1f min'%(1440*np.hypot(n*1.4e-5,1e-4)))
from scipy.optimize import brentq
for nm,K,e in(('Gaia single velocities',38.06,.6554),('two-star spectra fit',41.33,.6408)):
    f=1.0361e-7*(1-e*e)**1.5*K**3*P;print(nm,'mass function %.4f'%f,'companion for main star 1.0, 1.14, 1.4:',[round(brentq(lambda m:m**3/(m+M)**2-f,.05,5),2) for M in(1.,1.14,1.4)])
# K-band light from size and an assumed temperature, blackbody scaled to the Sun (M_K 3.27, 5772 K)
B=lambda T:1/(np.exp(14388/2.16/T)-1);d=1000/2.5279;MK=10.540-5*np.log10(d/10);print('observed M_K %.2f (no dust), distance %.0f pc'%(MK,d))
for T1,T2 in((5800,5000),(6000,5200),(6200,5300)):
    F=(1.23**2*B(T1)+.80**2*B(T2))/B(5772);br=lambda T:1/(np.exp(14388/.8/T)-1);print('  temperatures',T1,T2,'predicted M_K %.2f'%(3.27-2.5*np.log10(F)),'companion share of light near 0.8 micron %.2f'%(.64*br(T2)/(.64*br(T2)+1.23**2*br(T1))))
from bary import corr
print('seen from Earth, UTC:')
for n in(35,36,37,38,39,40,41,42):
    t=T0+n*P;t=t-corr(np.array([t,t+1e-3]),342.980006,46.546649)[0]-69.2/86400;print('  ',n,(datetime.datetime(2014,12,8,12)+datetime.timedelta(days=float(t))).strftime('%Y-%m-%d %H:%M'))
