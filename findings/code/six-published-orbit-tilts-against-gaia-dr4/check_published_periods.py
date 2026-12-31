"""Refit each star with the published period and eccentricity held, and print the tilt.

Needs numpy and scipy (through check_tilts.py). Takes a few seconds.
"""
import math
import numpy as np
import check_tilts as c
for n,pub,mi,pl,P,e,_ in c.STARS:
    P={'HD 87899':1513.01,'HD 154697':1843.27,'HD 103459':1831.33,'HIP 39064':3521.44,'HD 225155':2276.23,'HD 11131':3358.8,'HD 17155':1426.01}[n]
    e={'HD 87899':.6714,'HD 154697':.1625,'HD 103459':.71124,'HIP 39064':.37776,'HD 225155':.32004,'HD 11131':.6756,'HD 17155':.7751}[n]
    t,y,s0,q,pf=c.visits(n); s0=np.hypot(s0,.082) if n=='HD 11131' else s0; sn,cs=np.sin(q),np.cos(q); B=np.c_[sn,cs,t/365.25*sn,t/365.25*cs,pf]
    def fit(P,e,f):
        X,Y=c.kepler(t,P,e,f); D=np.c_[B,X*cs,X*sn,Y*cs,Y*sn]; th=np.linalg.lstsq(D/s0[:,None],y/s0,rcond=None)[0]; r=(y-D@th)/s0; return float(r@r),th
    f0=min(np.arange(0,1,.002),key=lambda f:fit(P,e,f)[0]); f=min(np.linspace(f0-.002,f0+.002,81),key=lambda f:fit(P,e,f)[0]); x2,th=fit(P,e,f)
    X,Y=c.kepler(t,P,e,f); D=np.c_[B,X*cs,X*sn,Y*cs,Y*sn]/s0[:,None]; C=np.linalg.inv(D.T@D); g=np.random.default_rng(3).multivariate_normal(th,C,4000)
    def tilt(z):
        a,b,F,G=z; u=(a*a+b*b+F*F+G*G)/2; v=a*G-b*F; return math.degrees(math.acos(max(-1,min(1,v/(u+math.sqrt(max(u*u-v*v,0)))))))
    i=tilt(th[5:]); er=np.std([tilt(z[5:]) for z in g]); ee=pl if i>pub else mi
    print(f'{n:10s} chi2 {x2:7.1f} dof {len(t)-10} tilt {i:6.2f} +/- {er:.2f}  published {pub}  sigma {abs(i-pub)/math.hypot(er,ee):.1f}')
