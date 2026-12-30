"""What width and swing say about the two masses, if the star fills 90 to 100 percent of its room"""
import sys, numpy as np
SWING=float(sys.argv[1]) if len(sys.argv)>1 else 215.7   # km/s, the page's value; another one can be tried: masses.py 209 (one error lower)
FILL=float(sys.argv[2]) if len(sys.argv)>2 else .9   # the least share of its room that the star fills: masses.py 215.7 1
r=np.random.default_rng(1); N=200000; v=r.normal(86,4,N); K=r.normal(SWING,7,N); f=r.uniform(FILL,1,N); ci=r.uniform(0,np.cos(np.radians(65)),N); s=np.sqrt(1-ci**2)
v=v/r.uniform(1.018,1.036,N)   # a stretched star looks 2 to 4 percent wider than a round one of the same volume at phases 0.848 and 0.858 (shape.py)
q=np.linspace(.05,1.5,3000); rl=.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3))); Q=np.interp(v/K/f,(1+q)*rl,q); m2=1.0361e-7*K**3*.3383382*(1+Q)**2
p=lambda x:'%.2f (%.2f to %.2f)'%tuple(np.percentile(x,(50,16,84)))
print('radius x sin i',p(v*.3383382*86400/2/np.pi/695700)); print('mass ratio',p(Q)); print('partner x sin^3 i',p(m2)); print('partner, tilt 65 to 90',p(m2/s**3)); print('star, tilt 65 to 90',p(Q*m2/s**3)); print('partner x sin^3 i, 2.5 percent',np.percentile(m2,2.5))
