"""Eclipse times: steady clock, plus the light delay predicted from Gaia, plus the pull of star 3 (full three-body run)"""
import ctypes,numpy as np,pandas as pd,sys
from numpy.ctypeslib import ndpointer as NP
from scipy.optimize import least_squares
from tripl import G,P,T0
from times import sh
L=ctypes.CDLL('./nk.so');Dp=NP(np.float64,flags='C');L.run.argtypes=[Dp,Dp]+[ctypes.c_double]*3+[Dp,ctypes.c_int,Dp,ctypes.c_int,Dp,ctypes.c_double,Dp]
GG=2.959122082855911e-4;D=pd.read_csv('times.csv');D=D[D.aperture==1.6].reset_index(drop=True);t=D.t.values;n=D.n_half.values/2;s2=(D.star==2).values*1.;TR=2200.
e=np.hypot(D.err_min.values,.25)
# depth per sector and star, relative error 1.5% (nearby light differs a little from sector to sector)
DP=D.groupby(['sector','star']).agg(depth=('depth','first'),t=('t','mean')).reset_index()
def kep(P_,ec,om,tp,M,i,Om,t):
    a=(GG*M*P_**2/4/np.pi**2)**(1/3);nn=2*np.pi/P_;MM=nn*(t-tp);E=MM
    for _ in range(60):E-=(E-ec*np.sin(E)-MM)/(1-ec*np.cos(E))
    b=np.sqrt(1-ec*ec);X=a*(np.cos(E)-ec);Y=a*b*np.sin(E);q=nn*a/(1-ec*np.cos(E));VX=-q*np.sin(E);VY=q*b*np.cos(E);cO,sO,co,so,ci,si=np.cos(Om),np.sin(Om),np.cos(om),np.sin(om),np.cos(i),np.sin(i);A=np.array([cO*co-sO*so*ci,sO*co+cO*so*ci,so*si]);B=np.array([-cO*so-sO*co*ci,-sO*so+cO*co*ci,co*si]);return X*A+Y*B,VX*A+VY*B
MA=MB=.98
def sim(p,h=.03,t0=1735.,t1=2670.):
    """p: P1, k1, h1, dT (d), i1, dOm, m3, P2, e2, w2, tp2, i2"""
    P1,k1,h1,dT,i1,dO,m3,P2,e2,w2,tp,i2=p;m=np.array([MA,MB,m3]);m12=MA+MB;M=m12+m3;ec=np.hypot(k1,h1);om=np.arctan2(h1,k1)
    nu=-np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2));tp1=T0+dT+56*P-(E-ec*np.sin(E))/2/np.pi*P1   # star 2 nearest to us at T0
    r1,v1=kep(P1,ec,om,tp1,m12,i1,dO,TR);r2,v2=kep(P2,e2,w2+np.pi,tp,M,i2,0.,TR);f=lambda a,b:np.concatenate([-b*m3/M-a*MB/m12,-b*m3/M+a*MA/m12,b*m12/M]);s=np.concatenate([f(r1,r2),f(v1,v2)]);o=[];z=np.zeros(18)
    for te in(t0,t1):q=np.zeros((4000,5));k=L.run(m,s,TR,te,h,q,4000,np.zeros(1),0,np.zeros(2),-9e9,z);o.append(q[:k])
    return np.vstack(o)
def cover(b,R1=1.03,R2=1.03,l3=.10):   # sky gap in Suns -> share of all light lost, equal stars, plain discs with edge darkening .5
    g=(np.arange(40)+.5)/40;TH=np.linspace(0,2*np.pi,61)[:-1];r=np.sqrt(g);X=(r[:,None]*np.cos(TH)).ravel();Y=(r[:,None]*np.sin(TH)).ravel();I=1-.5*(1-np.sqrt(1-X**2-Y**2));I/=I.sum();return np.array([I[((X-q/R1)**2+Y**2)<(R2/R1)**2].sum() for q in np.atleast_1d(b)])*(1-l3)/2
BB=np.linspace(0,2.3,300);CC=cover(BB)
def pred(p,**k):
    q=sim(p,**k);a=q[q[:,3]==1];b=q[q[:,3]==0];pt=np.zeros(len(t));
    for w,x in((s2==0,a),(s2==1,b)):x=x[np.argsort(x[:,0])];pt[w]=x[abs(x[:,0][:,None]-t[w]).argmin(0),0]
    dd=[np.interp(np.interp(T_,(x:=(a if s==1 else b))[np.argsort(x[:,0])][:,0],x[np.argsort(x[:,0])][:,1])*215.032,BB,CC) for T_,s in zip(DP.t,DP.star)];return pt,np.array(dd)
GP=np.array([G['P'],G['e'],G['w'],G['tp'],G['i']]);GS=np.array([.194,.023,np.radians(3.8),2.,np.radians(.55)])
def fit(i1,dO,free_o=True,depth=True,m3=.753,tt=None,full=False):
    T_=t if tt is None else tt
    def mk(z):return np.r_[P+z[0]*1e-5,z[1]*1e-3,z[2]*1e-3,z[3]/1440,i1+z[4]*.01,dO,m3+(z[5]*.07 if free_o else 0),GP+(z[6:]*GS if free_o else 0)]
    def f(z):
        pt,dd=pred(mk(z));r=[(T_-pt)*1440/e]
        if depth:c=(dd*DP.depth).sum()/(dd*dd).sum() if dd.sum()>0 else 0;r.append((DP.depth/np.maximum(dd,1e-5)-DP.depth.mean()/max(dd.mean(),1e-5))*dd.mean()/DP.depth.mean()/.015);r.append([(dd.mean()/DP.depth.mean()-1)/.1])
        if free_o:r.append(z[5:])
        return np.clip(np.concatenate(r),-1e3,1e3)
    r=least_squares(f,np.zeros(11 if free_o else 5),diff_step=1e-2,x_scale=1.,max_nfev=25);u=r.fun;nt=len(t);return (u[:nt]**2).sum(),(u[nt:nt+8]**2).sum() if depth else 0,(u[nt+8:]**2).sum(),mk(r.x),r
def mut(i1,dO,i2=G['i']):return np.degrees(np.arccos(np.cos(i1)*np.cos(i2)+np.sin(i1)*np.sin(i2)*np.cos(dO)))
if __name__=='__main__':
    # 1. simple: straight clock with one offset for star-2 eclipses, light delay as a pure prediction
    def z(tq):
        M=2*np.pi*(tq-G['tp'])/G['P'];E=M.copy()
        for _ in range(60):E-=(E-G['e']*np.sin(E)-M)/(1-G['e']*np.cos(E))
        nu=2*np.arctan2(np.sqrt(1+G['e'])*np.sin(E/2),np.sqrt(1-G['e'])*np.cos(E/2));return (1-G['e']**2)/(1+G['e']*np.cos(nu))*np.sin(nu+G['w'])
    a=lambda K:K*G['P']*86400*np.sqrt(1-G['e']**2)/2/np.pi/299792.458/60   # light minutes
    B=np.c_[np.ones(len(t)),n-160,s2]
    def lin(extra,tgt=t):
        M=np.c_[B,extra] if extra is not None else B;y=(tgt-T0-P*n)*1440;c,*_=np.linalg.lstsq(M/e[:,None],y/e,rcond=None);C=np.linalg.inv((M/e[:,None]).T@(M/e[:,None]));return (((y-M@c)/e)**2).sum(),c,np.sqrt(np.diag(C))
    print(len(t),'eclipses. steady clock chi2 %.1f'%lin(None)[0])
    for K in(13.61,):q=lin(None,t-a(K)*z(t)/1440);print('light delay predicted from the spectra (swing %.1f km/s = +-%.2f min): chi2 %.1f'%(K,a(K),q[0]),'star 2 offset %.2f+-%.2f'%(q[1][2],q[2][2]));print('  sign reversed: chi2 %.1f'%lin(None,t+a(K)*z(t)/1440)[0])
    q=lin(z(t));print('light delay size free: chi2 %.1f, size %.2f+-%.2f min'%(q[0],q[1][3],q[2][3]))
    # 2. three-body runs
    i0=np.radians(84.0)
    p0=np.r_[P,0,0,0,i0,0,.753,GP];x,_=pred(p0);y,_=pred(p0,h=.015);print('step test: largest time change %.2f s'%(abs(x-y).max()*86400))
