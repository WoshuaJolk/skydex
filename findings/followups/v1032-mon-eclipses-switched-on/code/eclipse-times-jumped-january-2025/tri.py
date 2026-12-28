"""Three stars: V1032 Mon pair plus a third star. Data: single TESS eclipses (time, tilt), ASAS-SN points."""
import ctypes,glob,time,pickle,warnings;warnings.filterwarnings('ignore')
from rate import *
from numpy.ctypeslib import ndpointer as NP
L=ctypes.CDLL('./nk.so');Dp=NP(np.float64,flags='C');L.run.argtypes=[Dp,Dp]+[ctypes.c_double]*3+[Dp,ctypes.c_int,Dp,ctypes.c_int,Dp,ctypes.c_double,Dp];L.setk.argtypes=[ctypes.c_double]
G=2.959122082855911e-4;MA,MB=2.09,1.78;TR=2213.;Z=56999.5
def kep(P_,k,h,Man,i,Om,M):
    e=np.hypot(k,h);om=np.arctan2(h,k);a=(G*M*P_**2/4/np.pi**2)**(1/3);n=2*np.pi/P_;MM=Man%(2*np.pi);E=MM+e*np.sin(MM)
    for _ in range(80):
        dE=(E-e*np.sin(E)-MM)/(1-e*np.cos(E));E-=np.clip(dE,-1,1)
        if abs(dE)<1e-14:break
    b=np.sqrt(1-e*e);X=a*(np.cos(E)-e);Y=a*b*np.sin(E);q=n*a/(1-e*np.cos(E));VX=-q*np.sin(E);VY=q*b*np.cos(E)
    cO,sO,co,so,ci,si=np.cos(Om),np.sin(Om),np.cos(om),np.sin(om),np.cos(i),np.sin(i);Pv=np.array([cO*co-sO*so*ci,sO*co+cO*so*ci,so*si]);Q=np.array([-cO*so-sO*co*ci,-sO*so+cO*co*ci,co*si]);return X*Pv+Y*Q,VX*Pv+VY*Q
# conventions: the light-curve model times are tied to phase 0 (main) and p2 (second); correct to the moment of closest approach on the sky
gp=np.linspace(-.006,.006,4001);TT=np.arange(75,90.01,.25);OM=np.array([gp[np.argmin(geo(gp,a)[0])] for a in TT])*P;OS=np.array([gp[np.argmin(geo(gp+p2,a)[0])] for a in TT])*P
AOV=(G*(MA+MB)*P**2/4/np.pi**2)**(1/3)
# sky distance at closest approach over a, for a tilt: main, second
BM=np.array([geo(gp,a)[0].min() for a in TT]);BS=np.array([geo(gp+p2,a)[0].min() for a in TT])
T=pd.concat([pd.read_csv(f'own_{s}.csv') for s in(6,33,87,111)]);T['t']=T.mjd_expected+T.late_min/1440+np.where(T.eclipse==1,np.interp(90-T.edge_deg,TT,OM),np.interp(90-T.edge_deg,TT,OS))-Z
T['et']=np.maximum(T.err_min,.15);T['tilt']=90-T.edge_deg;T['ed']=.03;T=T.sort_values('t').reset_index(drop=True)
A=data();A=A.sort_values('mjd');am,af_,asg=A.mjd.values,A.f.values,A.sg.values*1.05;aph=((am-T0)/P+.5)%1-.5;asec=abs((aph-PH2+.5)%1-.5)<.05;anc=np.where(asec,np.round((am-T0)/P-PH2),np.round((am-T0)/P))
N=['P1','k1','h1','M1','i1','kap','mC','P2','k2','h2','M2','i2','dOm']
def sim(p,t0=80.,t1=4400.,h=.03):
    d=dict(zip(N,p));m=np.array([MA,MB,d['mC']]);m12=MA+MB;M=m12+m[2];r1,v1=kep(d['P1'],d['k1'],d['h1'],d['M1'],d['i1'],d['dOm'],m12);r2,v2=kep(d['P2'],d['k2'],d['h2'],d['M2'],d['i2'],0.,M)
    f=lambda a,b:np.concatenate([-b*m[2]/M-a*MB/m12,-b*m[2]/M+a*MA/m12,b*m12/M]);s=np.concatenate([f(r1,r2),f(v1,v2)]);L.setk(d['kap']*1e-9)
    nmax=int((t1-t0)/1.5);o=[];z=np.zeros(18)
    for te in(t0,t1):
        if (te-TR)==0:continue
        e=np.zeros((nmax,5));n=L.run(m,s,TR,te,h,e,nmax,np.zeros(1),0,np.zeros(2),-9e9,z);o.append(e[:n][::-1] if te<TR else e[:n])
    return np.vstack(o)
def obs(p,**k):
    """times and equivalent tilts of all eclipses: main (B in front of the hotter A) and second"""
    ec=sim(p,**k);m=ec[ec[:,3]==1];s=ec[ec[:,3]==0];b=lambda q,B:np.interp(q[:,1]/AOV,B[::-1],TT[::-1]);return m[:,0],b(m,BM),s[:,0],b(s,BS)
_g=pd.factorize(T.sector*10+T.eclipse)[0];NG=_g.max()+1;GI=np.eye(NG)[_g];GM_=(GI/GI.sum(0)).T
def near(t,T_):
    j=np.clip(np.searchsorted(T_,t),1,len(T_)-1);return np.where(abs(T_[j-1]-t)<abs(T_[j]-t),j-1,j)
def res(p,soft=1.,asas=True):
    try:tm,im,ts,is_=obs(p)
    except Exception:return np.full(2*len(T)+NG+len(am)*asas+3,30.)
    if len(tm)<700 or len(ts)<700:return np.full(2*len(T)+NG+len(am)*asas+3,30.)
    r=[];mn=(T.eclipse==1).values;tt=T.t.values;jm,js=near(tt,tm),near(tt,ts);r.append(np.where(mn,tm[jm]-tt,ts[js]-tt)*1440/T.et.values/soft);dv=np.where(mn,im[jm],is_[js])-T.tilt.values;mu=GM_@dv;r.append(np.r_[(dv-GI@mu)/.02,mu/.08]/soft)
    if asas:
        e=am-Z;tm2=tm-np.interp(im,TT,OM);ts2=ts-np.interp(is_,TT,OS);jm,js=near(e,tm2),near(e,ts2);il=np.where(asec,is_[js],im[jm]);dt=np.where(asec,ts2[js]+Z-(T0+P*(anc+PH2)),tm2[jm]+Z-(T0+P*anc));r.append((af_-fast(am,90-il,np.clip(dt,-.3,.3)))/asg)
    d=dict(zip(N,p));r.append([(d['mC']-.5)/1.5*0,0.,0.]);return np.concatenate(r)
E_,W_=em.E,em.W
lo=np.array([3.72,-.45,-.45,-9,1.35,0,.02,25,-.92,-.92,-9,.05,-7]);hi=np.array([3.745,.45,.45,9,np.pi/2+.25,30,3.,4000,.92,.92,9,3.09,7]);SC=np.array([1e-4,2e-3,5e-3,5e-3,5e-3,3,.1,2,.05,.05,.1,.1,.1])
def start(g,P2,tp,side):
    k2=None;e2=g.uniform(.2,.75);w2=g.uniform(0,2*np.pi);p=np.zeros(13);p[0]=P
    # the light-curve model: nu+W = 90 deg at the main eclipse (B in front). Here z points away, so w1 = W+180 with B relative to A
    w1=W_+np.pi;p[1],p[2]=E_*np.cos(w1),E_*np.sin(w1);nu=np.pi/2-W_;p[3]=f2M(nu)+2*np.pi*((TR+Z-T0)/P);p[3]=(p[3]+np.pi)%(2*np.pi)-np.pi
    p[4]=np.pi/2-np.radians(4.27)*side;p[5]=7;p[6]=10**g.uniform(-.8,.2);p[7]=P2;p[8],p[9]=e2*np.cos(w2),e2*np.sin(w2);p[10]=(2*np.pi*(TR-tp)/P2+np.pi)%(2*np.pi)-np.pi;p[11]=np.arccos(g.uniform(-.95,.95));p[12]=g.uniform(-np.pi,np.pi);return np.clip(p,lo+1e-9,hi-1e-9)
