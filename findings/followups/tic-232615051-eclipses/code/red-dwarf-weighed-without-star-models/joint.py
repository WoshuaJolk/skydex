"""TIC 232615051: all usable eclipses and Gaia velocities in one fit. No stellar model is used.
p = dP dT ecosw esinw K1 gamma rsum k cosi J u1 + level and slope per eclipse"""
import sys,numpy as np,pandas as pd
from lc import *
from scipy.optimize import least_squares
RG=np.sqrt((np.arange(300)+.5)/300);MUg=np.sqrt(1-RG**2)
def lost(z,k,u):
    U=1-u*(1-MUg)-.2*(1-MUg)**2;U/=U.sum();z=np.maximum(np.asarray(z,float)[:,None],1e-9);return (np.arccos(np.clip((z*z+RG**2-k*k)/(2*z*RG),-1,1))/np.pi)@U
def nu(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def tp(per,T,e,w):
    f=np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2));return T-(E-e*np.sin(E))*per/2/np.pi
R_=pd.read_csv('rv_1437442888737399808.csv');rt=R_.obs_time_rv.values-1802.5;rv=R_.radial_velocity.values;re=R_.radial_velocity_error.values
def data(rad,ev=EV,deg=1):
    o=[]
    for s,w,n in ev:
        if s in(51,78):continue
        d,v,e,x=cut(s,w,n,rad,14.,deg);t=d/24+(TM if w==1 else TS)+n*P;b=np.floor(d*4) if x<.1 else np.arange(len(d))   # 15-minute bins
        u=np.unique(b);o.append((s,w,np.array([t[b==i].mean() for i in u]),np.array([v[b==i].mean() for i in u]),np.array([e/(b==i).sum()**.5 for i in u]),max(x,.25 if x<.1 else x)/24))
    return o
def unpack(p):per=P+p[0]*1e-3;T=TM+p[1]*1e-2;return per,T,np.hypot(p[2],p[3]),np.arctan2(p[3],p[2])
def lc_model(p,t,w,x):
    per,T,e,om=unpack(p);t0=tp(per,T,e,om);r1=p[6]/(1+p[7]);k=p[7];o=0
    for q in(-1/3,0,1/3):
        f=nu(2*np.pi*(t+q*x-t0)/per,e);r=(1-e*e)/(1+e*np.cos(f));z=r*np.sqrt(1-np.sin(f+om)**2*(1-p[8]**2));L=1+p[9]*k*k
        o=o+(lost(z/r1,k,p[10])/L if w==1 else lost(z/(k*r1),1/k,.4)*p[9]*k*k/L)/3
    return 1-o*(1-L3)
L3=0.
def rvm(p,t=rt):per,T,e,om=unpack(p);f=nu(2*np.pi*(t-tp(per,T,e,om))/per,e);return p[5]+p[4]*(np.cos(f+om)+e*np.cos(om))
S0=np.array([0,0,-.058,.15,9.3,-19.6,.0083,.33,.0008,.1,.4]);SC=np.array([.1,.1,.001,.03,.4,.3,.0001,.004,.0005,.01,.05])
def fit(D,y=None,yr=None,userv=True,z0=None,nf=40):
    n=len(D);yr=rv if yr is None else yr
    def f(z,full=False):
        p=S0+z[:11]*SC;r=[]
        for i,(s,w,t,v,e,x) in enumerate(D):
            v=v if y is None else y[i];m=lc_model(p,t,w,x)*(1+1e-3*z[11+2*i]+1e-3*z[12+2*i]*(t-t.mean())*2);r.append((v-m)/np.hypot(e,2e-4))
        a=(rv if yr is None else yr)
        if userv:r.append((a-rvm(p))/re)
        r.append(np.array([(p[10]-.4)/.15]));return r if full else np.concatenate(r)
    lo=np.full(11+2*n,-np.inf);hi=-lo;lo[8]=-S0[8]/SC[8];lo[9]=-S0[9]/SC[9]+.01;b=None
    for c in((0,3,8) if z0 is None else (None,)):
        z=np.zeros(11+2*n) if z0 is None else z0.copy()
        if c is not None:z[8]=c
        r=least_squares(f,z,bounds=(lo,hi),diff_step=1e-4,max_nfev=nf)
        if b is None or r.cost<b.cost:b=r
    return b,S0+b.x[:11]*SC,f(b.x,True)
def derive(p):
    per,T,e,om=unpack(p);si=np.sqrt(1-p[8]**2);r1=p[6]/(1+p[7]);r2=r1*p[7];g2=2*np.pi*p[4]*1e5*np.sqrt(1-e*e)/(per*86400*si*r2**2)
    rho=3*np.pi/(6.674e-8*(per*86400)**2)/r1**3   # = density of star 1 x (1+q)
    return e,np.degrees(om),np.degrees(np.arccos(p[8])),r1,r2,np.log10(g2),rho
def show(n,p,r,b):e,w,i,r1,r2,g,rho=derive(p);print('%-16s chi2 %.0f of %d | P %.5f e %.4f w %.1f K1 %.2f gam %.2f | k %.4f R1/a %.6f tilt %.3f surface %.3f u %.2f | log g2 %.3f density1*(1+q) %.3f | rv chi2 %.1f'%(n,2*b.cost,len(b.fun)-len(b.x),P+p[0]*1e-3,e,w,p[4],p[5],p[7],r1,i,p[9],p[10],g,rho,(r[-2]**2).sum()))
def phys(p,rK=None,d=None,TT=(5470.,3400.)):
    """R1 from the K light and the distance; then the companion from its gravity, the main star from the velocities"""
    e,w,i,r1,r2,g,rho=derive(p);si=np.sin(np.radians(i));B=lambda T:1/(np.exp(14388/2.16/T)-1);rK=10.564 if rK is None else rK;d=1000/3.872 if d is None else d
    MK=rK-5*np.log10(d/10);R1=np.sqrt(10**(-.4*(MK-3.27))/((B(TT[0])+p[7]**2*B(TT[1]))/B(5772)));R2=p[7]*R1;M2=10**(g-4.438)*R2**2;per=(P+p[0]*1e-3)
    a=R1/r1;Mt=(a*.00465047)**3/(per/365.25)**2;return R1,R2,M2,Mt-M2,Mt
def one(a):
    global L3
    nm,rad,l3,deg,drop,us=a;L3=l3;D=data(rad,[q for q in EV if q[0] not in drop],deg);b,p,r=fit(D,userv=us);return a,b,p,r
if __name__=='__main__':
    from multiprocessing import Pool
    J=[('main',1.6,.045,1,(),True),('other light 3%',1.6,.03,1,(),True),('other light 6%',1.6,.06,1,(),True),('large aperture',2.6,.14,1,(),True),('curved baseline',1.6,.045,2,(),True),('large, curved',2.6,.14,2,(),True),('no S16',1.6,.045,1,(16,),True),('no S60',1.6,.045,1,(60,),True),('no S47',1.6,.045,1,(47,),True)]
    with Pool(9) as q:
        for a,b,p,r in q.imap(one,J):
            L3=a[2];show(a[0],p,r,b);print('      R1 %.3f R2 %.3f M2 %.3f M1 %.3f'%phys(p)[:4],'second at phase %.5f'%(((TS-TM)/P)%1),flush=True)
            if a[0]=='main':
                np.save('best.npy',p);C=np.linalg.pinv(b.jac.T@b.jac)*max(1,2*b.cost/(len(b.fun)-len(b.x)));g=np.random.default_rng(2);Q=S0+g.multivariate_normal(b.x,C,3000)[:,:11]*SC
                G=np.array([list(derive(q))+list(phys(q,10.564+.022*g.normal(),1000/(3.872+.04*g.normal()),(5470+100*g.normal(),3400.)))+[q[4],q[7],q[9]] for q in Q]);print('   errors: e %.4f w %.2f tilt %.4f R1/a %.6f R2/a %.6f logg2 %.3f dens %.3f | R1 %.3f R2 %.3f M2 %.3f M1 %.3f Mt %.3f K1 %.2f k %.4f J %.4f'%tuple(np.nanstd(G,0)))
