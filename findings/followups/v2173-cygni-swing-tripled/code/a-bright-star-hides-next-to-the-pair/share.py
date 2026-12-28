"""Separation and light share one by one: full blended-image model + telescope term, chi2 for each share"""
from fov import *
from blend import shift
g=addfov(target(),'EA.dat');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);v=g['fov']
for ex in(.1,.2):
    w=1/np.hypot(g['s'],ex)
    for q in(.1,.2,.3,.4,.5,.6,.7,.8,.9):
        def f(p,ret=0):
            d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);A=np.c_[B(g,2),(v>0)*d*d/1e3,(v<0)*d*d/1e3];y=g['y']-shift(d,q/g['F']);z=orbit.lsq(A,y,w)[0];r=y-A@z;return r if ret else r*w
        o=[]
        for k in(.8,1,1.3):o.append(least_squares(f,[-38*k/q,8*k/q,3/q,0],x_scale=[10]*4,max_nfev=60))
        b=min(o,key=lambda z:z.cost);p=b.x;P=[(np.hypot(p[0]+p[2]*T,p[1]+p[3]*T),np.degrees(np.arctan2(p[0]+p[2]*T,p[1]+p[3]*T))%360) for T in(-2.7,0,2.4)];print('ex %.1f share %.1f chi2 %.0f'%(ex,q,2*b.cost),'sep/PA 2014.8, 2017.5, 2019.9:',' '.join('%.0f/%.0f'%x for x in P),'au(2017.5) %.0f'%(P[1][0]/2.9))
