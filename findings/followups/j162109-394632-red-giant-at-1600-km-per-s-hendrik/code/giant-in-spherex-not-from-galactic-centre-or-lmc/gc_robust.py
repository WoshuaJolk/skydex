"""How firmly is the Galactic Centre excluded, for several choices of Gaia's errors? And luminosity of the star at the M31/M33 distances."""
import numpy as np
m=np.array([-.510,-.770]); from scipy.stats import chi2
p={'Centre 100 kpc':(-.42,.07),'Centre 200 kpc':(-.19,-.04),'Centre 300 kpc':(-.12,-.04),'Centre 400 kpc':(-.09,-.03),'LMC 410 kpc':(-.23,-.03)}
E={'catalogue':(.1258,.1352,.106),'catalogue x1.04 (quasars)':(.1308,.1406,.106),'bootstrap x1.04':(.1186,.1778,.54),'catalogue x1.3 (crowded M31/M33 stars)':(.1635,.1758,.106)}
for n,(a,b,c) in E.items():
    S=np.array([[a*a,a*b*c],[a*b*c,b*b]]); o=[]
    for k,v in p.items(): d=m-np.array(v); x=d@np.linalg.solve(S,d); o.append('%s %.1f (p=%.0e)'%(k,x,chi2.sf(x,2)))
    print(n,' | '.join(o))
for D in (200,350,400,475,565,660,730): print(D,'kpc: M_RP %.2f  M_i %.2f'%(18.734-.02-5*np.log10(D*100),19.24-.02-5*np.log10(D*100)))
