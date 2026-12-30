# mass limits with the error from wrong orbits (normal error, no negative swings), and the plot points
import numpy as np
from scipy.stats import norm
from rest import mass,ST
for n,a,P,k,e in(('TIC 125287507','a',1.757204,-3,5.9),('TIC 288263486','b',1.990652,6,10.4)):
    lo=norm.cdf(-k/e); u=[k+e*norm.ppf(lo+(1-lo)*q) for q in(.95,.9987)]; m=[mass(x,P,ST[a][1]) for x in u]; K80=28.4329*80*(P/365.25)**(-1/3)*(ST[a][1]+80/1047.6)**(-2/3)/1e3; print('%s swing %d+-%.1f km/s: below %.0f km/s = %.0f Jupiter masses (95%%), %.0f km/s = %.0f (3 sigma); chance that the swing is above that of an 80 Jupiter mass star: %.1f%%'%(n,k,e,u[0],m[0],u[1],m[1],100*(1-norm.cdf((K80-k)/e))/(1-lo)))
