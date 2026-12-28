"""Add the difference between Gaia's two telescopes (images of slightly different shape) to the hidden-neighbour model"""
from lc import *
from lc import _a
from scipy.optimize import least_squares
def addfov(g,path):
    b={}
    for r in csv.DictReader(open(path)):
        if not r['obs_time_bary_corr'].strip():continue
        t=_a(r['obs_time_tcb'])[4];b[2010+(t+float(r['obs_time_bary_corr']))/86400e9/365.25-2017.5]=1 if (int(r['transit_id'])>>15)&3==1 else -1
    k=np.array(list(b));v=np.array(list(b.values()));g['fov']=np.array([v[abs(k-x).argmin()] for x in g['t']]);return g
if __name__=='__main__':
    g=addfov(target(),'EA.dat');t=g['t'];S,C=np.sin(g['psi']),np.cos(g['psi']);u=1/g['F']-1;v=g['fov'];print('telescopes',(v>0).sum(),(v<0).sum())
    for ex in(.1,.2):
        w=1/np.hypot(g['s'],ex)
        def mod(p,ret=0):   # -> separation vector X,Y (x share), linear motion
            d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);A=np.c_[B(g,2),(v>0)*d*d/1e3,(v<0)*d*d/1e3];q=orbit.lsq(A,g['y']-d*u,w)[0];r=g['y']-d*u-A@q;return (r,q) if ret else r*w
        def mod0(p):d=S*(p[0]+p[2]*t)+C*(p[1]+p[3]*t);A=B(g,2);return (g['y']-d*u-A@orbit.lsq(A,g['y']-d*u,w)[0])*w
        a=least_squares(mod0,[-36,7,8,0],x_scale=[10]*4);b=least_squares(mod,[-36,7,8,0],x_scale=[10]*4);r,q=mod(b.x,1);cov=np.linalg.inv(b.jac.T@b.jac)*2*b.cost/(len(t)-13)
        print('ex %.1f: linear chi2 %.0f; with telescope term %.0f rms %.2f'%(ex,2*a.cost,2*b.cost,r.std()),b.x.round(1),'+-',np.sqrt(np.diag(cov)).round(1),'tel',q[-2:].round(2),'plx',q[2].round(2))
        for y in(2014.8,2017.5,2019.9):E,N=b.x[0]+b.x[2]*(y-2017.5),b.x[1]+b.x[3]*(y-2017.5);print('   ',y,'share x sep %.0f mas PA %.0f'%(np.hypot(E,N),np.degrees(np.arctan2(E,N))%360))
    al=np.cos(g['psi']-np.radians(281));
    for lo,hi in((0,.25),(.25,.5),(.5,.75),(.75,1.01)):
        k=(abs(al)>=lo)&(abs(al)<hi);print('|cos| %.2f-%.2f n %d within-pass error: %.2f'%(lo,hi,k.sum(),np.median(g['s'][k])),' first half %.2f second %.2f'%(np.median(g['s'][k&(t<0)]),np.median(g['s'][k&(t>=0)])))
