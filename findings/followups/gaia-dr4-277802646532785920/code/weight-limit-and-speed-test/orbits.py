"""Orbits of 3.0 and 8.5 Msun that reach a chosen speed in 2027.0"""
from more import *
B=json.load(open('best.json'))
for m in(1.75,3.,8.5):
    C=dict(CFG);x=np.array(B[str(m)]);
    for v in np.arange(-28.5,-24.9,.25):
        r=warm((m,[x],C,v));x=r[3]
        if v in(-28.5,-27.5,-26.5,-25.5,-25.):
            o,z,z2=resid(x,2.,m,C,True);w=star(x,2.,m,np.array([2027.,2028.,2030.]))[2]+z2[0];print('weight %.2f chi2 %.1f (passes %.1f, speeds %.1f) P %.1f e %.2f closest %.1f tilt %.0f parallax %.3f offset %.2f | speeds 2027 %.1f 2028 %.1f 2030 %.1f'%(m,(o**2).sum(),(o[:55]**2).sum(),(o[55:86]**2).sum(),np.exp(x[0]),np.hypot(x[1],x[2]),x[3],np.degrees(np.arccos(x[4])),x[6],z2[1],*w),flush=True)
