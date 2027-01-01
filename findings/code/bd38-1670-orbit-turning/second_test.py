"""Second, separately written test: both velocity sets alone and together, blended light, infrared velocities, close pair, outer body.
Needs numpy and scipy, about three minutes. Reads velocities.csv; the two velocities that Gaia itself left out are typed in below."""
import os,csv,warnings
import numpy as np
from scipy.optimize import least_squares
warnings.filterwarnings('ignore')
V=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'velocities.csv'))))
O,G=[np.array([[float(r[c]) for c in('jd','velocity_km_s','error_km_s')] for r in V if r['set']==k]) for k in('old','gaia')]
X=np.array([[2456912.14992,47.788,.808],[2458248.94,84.713,.870]])
def kep(M,e):
    M=np.mod(M,2*np.pi);E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def rv(t,P,e,w,K,T):return K*(np.cos(kep(2*np.pi*(t-T)/P,e)+w)+e*np.cos(w))
def lin(t,v,s,sets,P,e,T):
    f=kep(2*np.pi*(t-T)/P,e);A=np.c_[np.cos(f)+e,-np.sin(f),sets]/s[:,None];c,*_=np.linalg.lstsq(A,v/s,rcond=None);return c,((A@c-v/s)**2).sum()
def one(D,P0=(80,90)):
    t,v,s=D.T;se=np.ones((len(t),1));b=(1e9,)
    for P in np.arange(*P0,.05):
        for e in(.1,.2,.3,.4):
            for T in t[0]+np.arange(0,1,.05)*P:
                c,x=lin(t,v,s,se,P,e,T)
                if x<b[0]:b=(x,P,e,T,c)
    x,P,e,T,c=b;f=lambda q:(rv(t,q[0],q[1],q[2],q[3],q[4])+q[5]-v)/s
    r=least_squares(f,[P,e,np.arctan2(c[1],c[0]),np.hypot(*c[:2]),T,c[2]],x_scale=[.01,.01,.03,.2,.5,.2]);C=np.linalg.inv(r.jac.T@r.jac);q=r.x;ch=2*r.cost
    return q,np.sqrt(np.diag(C)),ch,len(t)-6,C
R={}
for n,D in(('old',O),('gaia',G)):
    q,s,ch,dof,C=one(D);R[n]=(q,s*max(1,(ch/dof)**.5));print(n,'P %.4f+-%.4f e %.4f+-%.4f w %.2f+-%.2f K %.3f+-%.3f T %.2f gamma %.3f'%(q[0],s[0],q[1],s[1],np.degrees(q[2])%360,np.degrees(s[2]),q[3],s[3],q[4],q[5]),'chi2 %.1f/%d'%(ch,dof))
t=np.r_[O[:,0],G[:,0]];v=np.r_[O[:,1],G[:,1]];s=np.r_[O[:,2],G[:,2]];se=np.c_[np.arange(len(t))<len(O),np.arange(len(t))>=len(O)].astype(float)
def fixed(t,v,s,se):
    res=[]
    for P in np.arange(80,90,.01):
        b=min((lin(t,v,s,se,P,e,T)[1],e,T) for e in(.15,.25,.35) for T in O[0,0]+np.arange(0,1,.125)*P);res.append((b[0],P)+b[1:])
    res.sort();best=1e9
    for x,P,e,T in res[:25]:
        c,_=lin(t,v,s,se,P,e,T);r=least_squares(lambda q:(rv(t,*q[:5])+se@q[5:]-v)/s,[P,e,np.arctan2(c[1],c[0]),np.hypot(*c[:2]),T,*c[2:]],x_scale=[.002,.01,.03,.2,.5,.2,.2])
        if 2*r.cost<best:best=2*r.cost;q=r.x
    return best,q
print('fixed',fixed(t,v,s,se))
q0,_=R['gaia'];tm=2457000.
def turn(t,v,s,se,wr=0):
    b=None
    for r0 in np.radians(np.array([-900,-600,-275,0,290,600])/36525):
      for P in np.arange(85.1,85.3,.01):
        f=lambda q:(rv_t(t,q)+se@q[6:]-v)/s
        r=least_squares(f,[P,q0[1],q0[2],q0[3],q0[4],r0*1e5,64,64],x_scale=[.001,.01,.03,.2,.5,.1,.2,.2],max_nfev=60)
        if b is None or r.cost<b.cost:b=r
    return b
def rv_t(t,q):
    P,e,w0,K,T,dw=q[:6];w=w0+dw*1e-5*(t-q0[4]);f=kep(2*np.pi*(t-T)/P,e);return K*(np.cos(f+w)+e*np.cos(w))
b=turn(t,v,s,se);C=np.linalg.inv(b.jac.T@b.jac);print('turn',2*b.cost,b.x,'rate deg/cy',np.degrees(b.x[5]*1e-5)*36525,np.degrees(C[5,5]**.5*1e-5)*36525)
for lab,tt,vv in(('old +0.5 d',t+.5*se[:,0],v),('old -0.5 d',t-.5*se[:,0],v),('old sign flipped',t,np.where(se[:,0]==1,-v,v))):print('fixed,',lab,fixed(tt,vv,s,se)[0])
dt=.0008;print('IR 2451916.9 2451942.9; turning diff',np.diff(rv_t(np.array([2451916.9,2451942.9]),b.x)),'old',np.diff(rv(np.array([2451916.9,2451942.9]),*R['old'][0][:5])),'gaia',np.diff(rv(np.array([2451916.9,2451942.9]),*R['gaia'][0][:5])))

b=b.x
def rt(t,q,T0=None):
    P,e,w0,K,T,dw=q[:6];w=w0+dw*1e-5*(t-TR);f=kep(2*np.pi*(t-T)/P,e);return K*(np.cos(f+w)+e*np.cos(w))
TR=one(G)[0][4]
print('epochs Gaia left out: obs - turning model',X[:,1]-rt(X[:,0],b)-b[7],'errors',X[:,2])
qo=one(O)[0];qg=one(G)[0]
# 3 blend: old-epoch data made from the Gaia-epoch orbit (phase from turning fit T), companion light L, line width s
best=[]
for L in(.02,.04,.1,.2):
  for s in(8,12,20,30):
    D=O.copy();base=(rv(O[:,0],b[0]*(1-b[5]*1e-5*b[0]/2/np.pi),qg[1],qg[2],qg[3],2447092.))
    dv=base*(1+1/.972);D[:,1]=64+base-L*dv*np.exp(-(dv/s)**2/2)
    q,_,ch,dof,_=one(D,(84.5,86));sh=(np.degrees(q[2]-qg[2])+180)%360-180;best.append((L,s,round(sh,2),round(q[3]/qg[3]-1,3),round(ch,1)))
print('blend: light, width, false turn deg, K change, chi2 of noiseless misfit');[print(x) for x in best]
# 5 infrared
t=np.array([2451916.9,2451942.9]);y=np.array([57.3,87.6]);y2=np.array([72.0,35.2])
for n,p in(('turning',rt(t,b)),('old',rv(t,*qo[:5])),('gaia',rv(t,*qg[:5]))):
    z=(y-p).mean();print('IR',n,'chi2 for 1 km/s errors %.1f'%((y-p-z)**2).sum(),'zero point %.1f'%(z-64.))
# 6 pair
M1,M2=.842,.818;Pw=85.18;eo=.24;io=np.radians(131.77)
def need(q,F):  # inner period for 289.6 deg/cy
    ma=M2/(1+q);mb=M2-ma
    k=1.5*.5*ma*mb/M2**2*(2*np.pi/(Pw/365.25))/(1-eo**2)**2  # J2R^2 of ring = mu/M a^2/2
    x=np.radians(289.6)/100/k/F           # (ain/aout)^2
    ao=((M1+M2)*(Pw/365.25)**2)**(1/3);return 365.25*((x**.5*ao)**3/M2)**.5
print('coplanar inner periods q=1,.5,.33:',[round(need(q,1),2) for q in(1,.5,1/3)])
rng=np.random.default_rng(3);N=400000
g0=64.2;ex=g0-(y-g0)/(M2/M1);print('companion minus wide orbit',y2-ex, 'with zero point from the turning fit', y2-((y-rt(t,b)).mean()-rt(t,b)*M1/M2))
def prob(copl,qmin,lim=(3,7)):
    q=rng.uniform(qmin,1,N);c=np.ones(N) if copl else rng.uniform(3**-.5,1,N);phi=rng.uniform(0,2*np.pi,N);F=(3*c*c-1)/2
    P=need(q,F);ok=P<Pw/6.2;ci=np.cos(io)*c+np.sin(io)*np.sqrt(1-c*c)*np.cos(phi);si=np.sqrt(np.clip(1-ci**2,0,1))
    K=212.9*(M2*q/(1+q))/M2**(2/3)*P**(-1/3)*si
    v=K[:,None]*np.sin(rng.uniform(0,2*np.pi,(N,2)));h=(abs(v[:,0])<lim[0])&(abs(v[:,1])<lim[1])&ok
    return h.sum()/ok.sum(),np.percentile(K[ok],[5,50,95]).round(0),np.degrees(np.arccos(np.median(c[h]))),np.median(P[h]),np.median(K[h])
for a in((1,.99),(1,.4),(0,.4)):
    for lim in((3,7),(5,5),(6,10)):print('coplanar' if a[0] else 'any tilt','q_in>',a[1],'limits',lim,'chance, K range, and median tilt/P/K of those that fit',prob(*a,lim))
# 7 outer body
print('outer body: m3, P_out yr, ratio, K km/s edge-on, light-centre wobble mas')
M=M1+M2
for m in(.05,.1,.2,.5,1.4,5,10):
  for e3 in(0,.5):
    Po=(1.5*np.pi*(Pw/365.25)*m/(M+m)*(1-eo**2)**.5/(1-e3**2)**1.5/(np.radians(289.6)/100))**.5
    a3=((M+m)*Po**2)**(1/3);print(m,e3,round(Po,2),round(Po*365.25/Pw,1),round(29.78*m/((M+m)**(2/3)*Po**(1/3))/(1-e3**2)**.5,2),round(a3*m/(M+m)*13.91,2))
# sinusoid allowed in residuals of turning fit
t=np.r_[O[:,0],G[:,0]];r=np.r_[O[:,1]-rt(O[:,0],b)-b[6],G[:,1]-rt(G[:,0],b)-b[7]];s=np.r_[O[:,2],G[:,2]]
mx=0
for P in np.linspace(.8,5,400)*365.25:
    w=2*np.pi/P;A=np.c_[np.cos(w*t),np.sin(w*t),t<2452000,t>2452000]/s[:,None];c,*_=np.linalg.lstsq(A,r/s,rcond=None);C=np.linalg.inv(A.T@A);mx=max(mx,np.hypot(c[0],c[1])+3*max(C[0,0],C[1,1])**.5)
print('largest circular K allowed at 3 errors, P 0.8-5 yr: %.2f'%mx,'rms old %.2f gaia %.2f'%(r[:29].std(),r[29:].std()))
