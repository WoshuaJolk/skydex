"""TIC 317250623: one three-body model for Gaia velocities, TESS eclipse times and TESS depths. Gaia's position orbit enters as known values with errors."""
import ctypes,numpy as np,pandas as pd,sys,pickle
from numpy.ctypeslib import ndpointer as NP
from scipy.optimize import least_squares
from sb2 import load
L=ctypes.CDLL('./nk.so');Dp=NP(np.float64,flags='C');L.run.argtypes=[Dp,Dp]+[ctypes.c_double]*3+[Dp,ctypes.c_int,Dp,ctypes.c_int,Dp,ctypes.c_double,Dp];L.setk.argtypes=[ctypes.c_double];L.setk(9.3e-9)   # general relativity for the pair
GG=2.959122082855911e-4;P,T0,PH=19.6052115,2040.62808,.59401;TR=2700.
D=pd.read_csv('times.csv');D=D[(D.aperture==1.6)&(D.sector!=39)].reset_index(drop=True)
SH={93:0.302,94:-0.048}   # light-travel correction for the star itself
for s_,m_,e_ in((93,-43.3+SH[93],2.5),(94,-42.4+SH[94],1.2)):k_=(D.sector==s_)&(D.which==2);D.loc[k_,['late_min','err_min']]=m_,e_;D.loc[k_,'inside']=.5   # partly covered: timed with a fixed shape (part.py), depth unused
D['t']=T0+P*(D.n+np.where(D.which==2,PH,0))+D.late_min/1440
tt=D.t.values;w1=(D.which==1).values;te=np.hypot(D.err_min.values,.35);dep=D.depth.values;de=np.hypot(D.ed.values,.008*dep);dok=(D.inside>.6).values
t,v1,e1,v2,e2,ro,ts,vs,es=load('a');sw=ro==0;VA,EA,VB,EB=[np.where(sw,x,y) for x,y in((v2,v1),(e2,e1),(v1,v2),(e1,e2))]
def kep(P_,ec,om,tp,M,i,Om,t):
    a=(GG*M*P_**2/4/np.pi**2)**(1/3);nn=2*np.pi/P_;MM=(nn*(t-tp)+np.pi)%(2*np.pi)-np.pi;E=MM+ec*np.sin(MM)
    for _ in range(60):E-=(E-ec*np.sin(E)-MM)/(1-ec*np.cos(E))
    b=np.sqrt(1-ec*ec);X=a*(np.cos(E)-ec);Y=a*b*np.sin(E);q=nn*a/(1-ec*np.cos(E));VX=-q*np.sin(E);VY=q*b*np.cos(E);cO,sO,co,so,ci,si=np.cos(Om),np.sin(Om),np.cos(om),np.sin(om),np.cos(i),np.sin(i);A=np.array([cO*co-sO*so*ci,sO*co+cO*so*ci,so*si]);B=np.array([-cO*so-sO*co*ci,-sO*so+cO*co*ci,co*si]);return X*A+Y*B,VX*A+VY*B
# p: mA mB m3 P1 k1 h1 dT i1 dO gamma | P2 e2 w2 tp2 i2 | RA RB surface-brightness-ratio l3.  k1,h1: star A (listed first) around the pair's centre
GP=np.array([1815.145,.20081,np.radians(209.96),1521.489,np.radians(93.512)]);GS=np.array([29.4,.0083,np.radians(3.0),8.7,np.radians(.137)])
def sim(p,h=.1,t0=40.,t1=3890.,tr=None):
    mA,mB,m3,P1,k1,h1,dT,i1,dO,g,P2,e2,w2,tp2,i2=p[:15];m=np.array([mA,mB,m3]);m12=mA+mB;M=m12+m3;ec=np.hypot(k1,h1);om=np.arctan2(h1,k1)
    nu=EC*np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(nu/2));tp1=T0+dT+34*P-(E-ec*np.sin(E))/2/np.pi*P1
    r1,x1=kep(P1,ec,om+np.pi,tp1,m12,i1,dO,TR);r2,x2=kep(P2,e2,w2+np.pi,tp2,M,i2,0.,TR);f=lambda a,b:np.concatenate([-b*m3/M-a*mB/m12,-b*m3/M+a*mA/m12,b*m12/M]);s=np.concatenate([f(r1,r2),f(x1,x2)]);o=[];z=np.zeros(18);V=[]
    for te_,q in((t0,None),(t1,None)):
        c=np.zeros((4000,5));tq=np.zeros(1) if tr is None else (np.sort(tr[tr<TR])[::-1].copy() if te_<TR else np.zeros(1));rv=np.zeros(2*len(tq));k=L.run(m,s,TR,te_,h,c,4000,tq,len(tq) if tr is not None and te_<TR else 0,rv,-9e9,z);o.append(c[:k])
        if tr is not None and te_<TR:V=rv.reshape(-1,2)[::-1]
    o=np.vstack(o);return o[np.argsort(o[:,0])],V
EC=1   # set below: +1 if star A is behind at the main eclipse
_g=(np.arange(24)+.5)/24;_T=np.linspace(0,2*np.pi,49)[:-1];_r=np.sqrt(_g);_X=(_r[:,None]*np.cos(_T)).ravel();_Y=(_r[:,None]*np.sin(_T)).ravel();_I=1-.5*(1-np.sqrt(1-_X**2-_Y**2));_I/=_I.sum()
def lost(b,Rf,Rb):   # smooth edge so that the fit can move
    d=np.sqrt((_X-b[:,None]/Rb)**2+_Y**2);return np.clip((Rf/Rb-d)/.04+.5,0,1)@_I
def model(p,**k):
    ec,V=sim(p,tr=t,**k);out=np.zeros(len(tt));B=np.zeros(len(tt));beh=(ec[:,3]==1)   # front=1: B in front, A behind
    for w,s in((w1,beh==(EC==1)),(~w1,beh!=(EC==1))):x=ec[s];j=abs(x[:,0][:,None]-tt[w]).argmin(0);out[w]=x[j,0];B[w]=x[j,1]*215.032
    RA_,RB_,J,l3=p[15:19];LA,LB=RA_**2,J*RB_**2;S=(LA+LB)/(1-l3);Ab=w1==(EC==1);dd=np.where(Ab,lost(B,RB_,RA_)*LA/S,lost(B,RA_,RB_)*LB/S);return out,dd,V+p[9],B,ec
def resid(p,prior=True,parts=False):
    o,dd,V,B,_=model(p);r=[(tt-o)*1440/te,((dep-dd)/de)[dok],(VA-V[:,0])/np.hypot(EA,1.),(VB-V[:,1])/np.hypot(EB,1.),(p[10:15]-GP)/GS,[(p[15]-.9)/.1,(p[16]-.9)/.1,(p[17]-1)/.15,(p[18]-.065)/.03]]
    if parts:return [round(float((np.asarray(x)**2).sum()),1) for x in r]
    return np.clip(np.concatenate(r),-300,300)
SC=np.r_[.01,.01,.05,1e-4,3e-3,3e-3,1e-3,.003,.05,.3,10,.005,.03,5,.002,.02,.02,.03,.01]
def fit(p0,free=None,nf=40,fun=None):
    p0=np.array(p0,float);free=np.arange(19) if free is None else np.array(free)
    def F(z):p=p0.copy();p[free]+=z*SC[free];
    def f(z):
        p=p0.copy();p[free]+=z*SC[free]
        if p[2]<=0 or np.hypot(p[4],p[5])>.8:return np.full(NR,300.)
        try:return resid(p)
        except Exception:return np.full(NR,300.)
    r=least_squares(f,np.zeros(len(free)),diff_step=None,max_nfev=nf,jac=lambda z:np.array([(f(z+u)-f(z-u))/2/.05 for u in np.eye(len(free))*.05]).T);p=p0.copy();p[free]+=r.x*SC[free];C=np.linalg.pinv(r.jac.T@r.jac);return 2*r.cost,p,np.sqrt(np.diag(C))*SC[free],r
NR=len(tt)+dok.sum()+2*len(t)+9
mut=lambda p:np.degrees(np.arccos(np.cos(p[7])*np.cos(p[14])+np.sin(p[7])*np.sin(p[14])*np.cos(p[8])))
def start(i1,dO):w=np.radians(39.);return np.r_[.93,.92,.72,P+.0002,.196*np.cos(w),.196*np.sin(w),0,np.radians(i1),np.radians(dO),50.6,GP,.9,.9,1.,.065]
if __name__=='__main__':
    import time
    for EC in(1,-1):
        q=time.time();p=start(88.,0.);o,dd,V,B,ec=model(p);print('A behind at main' if EC==1 else 'B behind at main','%.2f s'%(time.time()-q),'spacing off by min',np.round((tt-o)[~w1][:3]*1440-(tt-o)[w1][:3]*1440),'velocity misfit %.0f'%((VA-V[:,0])**2).mean()**.5)
