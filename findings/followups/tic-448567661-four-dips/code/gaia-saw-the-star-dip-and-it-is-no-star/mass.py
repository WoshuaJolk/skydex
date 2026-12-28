"""Heaviest companion on the 41.289 d orbit allowed by the 32 Gaia velocities, and the length of the dips expected on this star"""
import pandas as pd,numpy as np
from scipy.optimize import brentq
d=pd.read_csv('rv.csv');t=d.obs_time_rv.values-1802.5;v=d.radial_velocity.values;e=np.maximum(d.radial_velocity_error.values,d.radial_velocity_mc_error.values);T0,P=4101.6604,41.28916;M=1.09
print(len(t),'velocities, scatter %.2f km/s, typical error %.2f, chi2 for a constant %.1f'%(v.std(ddof=1),np.median(e),(((v-np.average(v,weights=e**-2.))/e)**2).sum()))
w=e**-2.
def kep(mean,ec):
    E=mean.copy()
    for _ in range(60):E=E-(E-ec*np.sin(E)-mean)/(1-ec*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2))
def shape(ec,om):
    """velocity shape with the dip at T0"""
    f=np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f/2));m0=E-ec*np.sin(E);nu=kep(((2*np.pi*(t-T0)/P+m0+np.pi)%(2*np.pi))-np.pi,ec);return np.cos(nu+om)+ec*np.cos(om)
def K(x,y):
    A=np.c_[np.ones(len(t)),x];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*y));return c[1],C[1,1]**.5
def mass(k,ec=0):return brentq(lambda m:212.9*(m/(M+m)**(2/3))*(P)**(-1/3)/(1-ec*ec)**.5-k,1e-5,5)   # km/s, Suns, days
s=shape(0,0);k,ek=K(s,v);print('circular orbit: K = %.2f +- %.2f km/s'%(k,ek));
for z,n in((1.645,'95%'),(3,'3 sigma')):u=max(k,0)+z*ek;print('  upper limit %s: %.2f km/s = %.3f Suns = %.0f Jupiters'%(n,u,mass(u),mass(u)*1047.6))
worst=max((( max(a,0)+3*b),ec,om) for ec in(.2,.4,.6) for om in np.radians(np.arange(0,360,15)) for a,b in [K(shape(ec,om),v)]);print('  long orbits (e up to 0.6): highest 3 sigma limit %.1f km/s at e=%.1f: %.2f Suns'%(worst[0],worst[1],mass(worst[0],worst[1])))
rng=np.random.default_rng(1);r=v-np.average(v,weights=w)
for m in(.1,.2,.3):
    kk=212.9*m/(M+m)**(2/3)*P**(-1/3);q=[K(s,r[rng.permutation(len(r))]+kk*s) for _ in range(1000)];print('  made-up companion of %.1f Suns (K %.1f km/s): seen above 3 sigma in %.0f%%'%(m,kk,100*np.mean([a>3*b for a,b in q])))
R=1.38765;a=(M*(P/365.25)**2)**(1/3)*215.03;k_=.058;print('central crossing on this star would take %.1f h; 6.6 h means a path at %.2f radii from the middle'%(P*24/np.pi*R*(1+k_)/a,np.sqrt((1+k_)**2-(6.6*np.pi/(P*24)*a/R)**2)))
