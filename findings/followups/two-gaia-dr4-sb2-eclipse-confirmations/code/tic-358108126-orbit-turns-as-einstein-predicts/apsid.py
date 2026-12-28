"""Does the oval orbit of TIC 358108126 turn as Einstein predicts? Gap between the two eclipses in each sector, so TESS clock errors drop out."""
import sys;sys.argv=['x','d']
import numpy as np,pandas as pd
from scipy.optimize import brentq,least_squares
P,T0,PH=12.3304462,3196.10163,.73114
D=pd.read_csv('times_d.csv');yr=lambda t:2014+(t+341.5)/365.25
def lin(M,y,e):
    A=M/e[:,None];c=np.linalg.lstsq(A,y/e,rcond=None)[0];C=np.linalg.inv(A.T@A);return c,np.sqrt(np.diag(C)),(((y-M@c)/e)**2).sum()
def slope(d,floor=(0,0),clock=True,drop=(),verb=False):
    d=d[~d.sector.isin(drop)&(d.err_min<3)];y=d.late_min.values;w2=(d.which==2).values;e=np.hypot(d.err_min.values,np.where(w2,floor[1],floor[0]));t=(d.t.values-2700)/365.25
    if clock:
        ss=[s for s in sorted(d.sector.unique()) if len(d[d.sector==s].which.unique())==2];k=d.sector.isin(ss).values;y,w2,e,t=y[k],w2[k],e[k],t[k];S=d.sector.values[k];M=np.c_[[(S==s)*1. for s in ss]].T;M=np.c_[M,w2*1.,w2*t]
    else:M=np.c_[np.ones(len(y)),t,w2*1.,w2*t]
    c,s,x=lin(M,y,e);return c[-1],s[-1],x,len(y)-M.shape[1]
# geometry: middle of eclipse = smallest sky distance
def conj(e,w,inc,front):
    f=np.linspace(-.15,.15,3001)+(np.pi/2 if front else -np.pi/2)-w;r=(1-e*e)/(1+e*np.cos(f));s=r*np.sqrt(1-np.sin(f+w)**2*np.sin(inc)**2);j=np.argmin(s);q=np.polyfit(f[j-2:j+3]-f[j],s[j-2:j+3]**2,2);f=f[j]-q[1]/2/q[0];E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2));return (E-e*np.sin(E))/2/np.pi
gap=lambda e,w,inc=np.radians(86.13):(conj(e,w,inc,SIDE)-conj(e,w,inc,not SIDE))%1
G=4*np.pi**2
def gr(M,e):a=(M*(P/365.25)**2)**(1/3);return np.degrees(6*np.pi*M*9.8706e-9/(a*(1-e*e)))*365.25/P   # deg per year
if __name__=='__main__':
    # K1,K2,e from velocities (sb2.py), star A = first
    from sb2 import fit
    q=fit('d')[0];K1,K2=abs(q.x[0]),abs(q.x[1]);e0=np.hypot(q.x[2],q.x[3]);w0=np.arctan2(q.x[3],q.x[2])+(np.pi if q.x[0]<0 else 0);C=np.linalg.pinv(q.jac.T@q.jac)
    for SIDE in(True,False):print('gap from velocities alone, side',SIDE,gap(e0,w0))
    SIDE=min((True,False),key=lambda s:abs((globals().update(SIDE=s) or gap(e0,w0))-PH))
    # e and w from velocities AND the measured gap
    w_of=lambda e:brentq(lambda w:gap(e,w)-PH,w0-.35,w0+.35)
    from sb2 import load,model
    t,v1,e1,v2,e2,ro,*_=load('d');sw=ro==0;A,EA,B,EB=[np.where(sw,x,y) for x,y in((v2,v1),(e2,e1),(v1,v2),(e1,e2))]
    def f(p):
        w=w_of(p[2]);x=np.array([p[0],p[1],p[2]*np.cos(w),p[2]*np.sin(w),p[3],T0-P*conj(p[2],w,np.radians(86.13),not SIDE)]);a,b=model(x,t,P);return np.r_[(a-A)/np.hypot(EA,1.2),(b-B)/np.hypot(EB,1.2)]
    r=min((least_squares(f,[s*67,s*66,.41,7]) for s in(1,)),key=lambda r:r.cost);p=r.x;s=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)));e,w=p[2],w_of(p[2]);m=1.0361e-7*(1-e*e)**1.5*(p[0]+p[1])**2*P/np.sin(np.radians(86.13))**3
    print('velocities + TESS clock and gap: chi2 %.0f of %d K %.2f+-%.2f %.2f+-%.2f e %.4f+-%.4f w %.2f deg, masses %.3f %.3f'%(2*r.cost,2*len(t)-4,p[0],s[0],p[1],s[1],e,s[2],np.degrees(w),m*p[1],m*p[0]))
    M=m*(p[0]+p[1]);dg=(gap(e,w+1e-3)-gap(e,w-1e-3))/2e-3*P*1440*np.pi/180   # minutes per degree
    print('gap changes %.2f min per degree; Einstein: %.5f deg/yr = %.3f min/yr'%(dg,gr(M,e),gr(M,e)*dg))
    for R in(1.12,1.22,1.31):
        a=(M*(P/365.25)**2)**(1/3)*215.03;e2_=e*e;f2=(1-e2_)**-5*(1+1.5*e2_+e2_**2/8);O=(1+e)/(1-e)**3;g2=(1-e2_)**-2;k2=.008;c=2*k2*(R/a)**5*(15*f2+2*O*g2)*360*365.25/P;print('  tides and spin, two stars of %.1f Suns: %.6f deg/yr = %.1f%% of Einstein'%(R,c,100*c/gr(M,e)))
    for ap in(1.6,2.6):
        d=D[D.aperture==ap]
        for nm,k in(('clock free per sector',{}),('steady clock',dict(clock=False)),('steady clock, +.5 min scatter main',dict(clock=False,floor=(.5,0))),('clock free, no sectors 29,39',dict(drop=(29,39))),('clock free, no 1,2,9,13',dict(drop=(1,2,9,13))),('clock free, no 2025',dict(drop=(89,93,94,95,96,98)))):
            a,s_,x,n=slope(d,**k);s_*=max(1,(x/n)**.5);print('aperture %.1f %-36s gap slope %+.3f+-%.3f min/yr chi2 %.0f of %d -> turn %.5f+-%.5f deg/yr, over Einstein %.2f+-%.2f'%(ap,nm,a,s_,x,n,a/dg,abs(s_/dg),a/dg/gr(M,e),abs(s_/dg/gr(M,e))))
    d=D[(D.aperture==2.6)&(D.err_min<3)];print('sector gaps:')
    for s_,g in d.groupby('sector'):
        a,b=g[g.which==1],g[g.which==2]
        mm=lambda q:(np.average(q.late_min,weights=q.err_min**-2),(q.err_min**-2).sum()**-.5)
        if len(a) and len(b):x,y=mm(a),mm(b);print('  S%d %.2f main %+.2f gap %+.2f+-%.2f'%(s_,yr(g.t.mean()),x[0],y[0]-x[0],np.hypot(x[1],y[1])))
