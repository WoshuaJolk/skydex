"""Three stars under gravity: every eclipse of the inner pair, Gaia velocities and the wide orbit"""
import numpy as np,ctypes,pandas as pd
from numpy.ctypeslib import ndpointer as P
L=ctypes.CDLL('./nb.so');D=P(np.float64,flags='C');L.run.argtypes=[D,D]+[ctypes.c_double]*3+[D,ctypes.c_int,D,ctypes.c_int,D,ctypes.c_double,D]
G=2.959122082855911e-4;RS=0.00465047;T0=3197.5;KM=1731.456837
r=[]
for l in open('eem.txt'):
    f=l.split()
    if len(f)>30 and f[0][0] in 'FGKM' and f[0].endswith('V'):r.append(dict(sp=f[0],R=f[6],bprp=f[11],grp=f[12],MG=f[13],MJ=f[21],MK=f[22],M=f[-2]))
ms=pd.DataFrame(r)
for c in ms.columns[1:]:ms[c]=pd.to_numeric(ms[c],errors='coerce')
ms=ms.dropna().query('0.1<M<1.6').sort_values('M').drop_duplicates('M');lm=ms.M.values
def star(m):
    f=lambda c:np.interp(m,lm,ms[c].values)
    g=f('MG');rp=g-f('grp');return dict(R=f('R'),G=g,RP=rp,BP=rp+f('bprp'),J=f('MJ'),K=f('MK'))
x,w=np.polynomial.legendre.leggauss(40);x=(x+1)/2;w=w/2
def lost(k,d,u1=.40,u2=.22):
    """share of light lost: disc of radius k at offset d over a limb-darkened disc of radius 1"""
    if d>=1+k:return 0.
    lo,hi=max(0,d-k),min(1,d+k);tot=0
    segs=[(lo,hi)] if d>k else ([(0,k-d),(k-d,hi)] if k-d<1 else [(0,1)])
    for a,b in segs:
        if b<=a:continue
        q=a+(b-a)*x*x*(3-2*x);ww=w*6*x*(1-x)*(b-a)
        c=(q*q+d*d-k*k)/(2*q*max(d,1e-9));an=np.arccos(np.clip(c,-1,1))
        mu=np.sqrt(np.clip(1-q*q,0,1));tot+=np.sum(ww*2*an*q*(1-u1*(1-mu)-u2*(1-mu)**2))
    return tot/(np.pi*(1-u1/3-u2/6))
def kep(P_,e,om,i,Om,Tp,M,t):
    a=(G*M*P_**2/4/np.pi**2)**(1/3);n=2*np.pi/P_;MA=(n*(t-Tp))%(2*np.pi);E=MA+e*np.sin(MA)
    for _ in range(50):
        dE=(E-e*np.sin(E)-MA)/(1-e*np.cos(E));E-=dE
        if abs(dE)<1e-13:break
    b=np.sqrt(1-e*e);X=a*(np.cos(E)-e);Y=a*b*np.sin(E);k=n*a/(1-e*np.cos(E));VX=-k*np.sin(E);VY=k*b*np.cos(E)
    cO,sO,co,so,ci,si=np.cos(Om),np.sin(Om),np.cos(om),np.sin(om),np.cos(i),np.sin(i)
    Pv=np.array([cO*co-sO*so*ci,sO*co+cO*so*ci,so*si]);Q=np.array([-cO*so-sO*co*ci,-sO*so+cO*co*ci,co*si])
    return X*Pv+Y*Q,VX*Pv+VY*Q
def elem(r,v,M):
    h=np.cross(r,v);rr=np.linalg.norm(r);ev=np.cross(v,h)/G/M-r/rr;e=np.linalg.norm(ev);a=1/(2/rr-v@v/G/M)
    H=h/np.linalg.norm(h);i=np.arccos(H[2]);n=np.array([-h[1],h[0],0.]);n/=np.linalg.norm(n)
    om=np.arctan2(ev@np.cross(H,n),ev@n);nu=np.arctan2(np.cross(ev,r)@H,ev@r);E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2))
    return dict(P=2*np.pi*np.sqrt(abs(a)**3/G/M),e=e,i=i,om=om,Om=np.arctan2(n[1],n[0]),M=E-e*np.sin(E),H=H,a=a)
N=['mA','mB','mC','P1','ec1','es1','M1','i1','P2','ec2','es2','M2','i2','dOm','gam','rA','rB','dB','dC']
def state(p):
    d=dict(zip(N,p));mA,mB,mC=p[:3];e1=np.hypot(d['ec1'],d['es1']);w1=np.arctan2(d['es1'],d['ec1']);e2=np.hypot(d['ec2'],d['es2']);w2=np.arctan2(d['es2'],d['ec2'])
    r1,v1=kep(d['P1'],e1,w1,d['i1'],d['dOm'],T0-d['M1']*d['P1']/2/np.pi,mA+mB,T0)
    r2,v2=kep(d['P2'],e2,w2,d['i2'],0.,T0-d['M2']*d['P2']/2/np.pi,mA+mB+mC,T0)
    m12=mA+mB;M=m12+mC;f=lambda a,b:np.concatenate([-b*mC/M-a*mB/m12,-b*mC/M+a*mA/m12,b*m12/M])
    return np.concatenate([f(r1,r2),f(v1,v2)])
rv=pd.read_csv('rv_6523430323281262208.csv').query('rv_validity_flag').copy();rv['t']=rv.obs_time_rv-1802.5;rv=rv.sort_values('t')
TG=937.
trev=np.ascontiguousarray(rv.t.values[::-1],dtype=float)
def sim(p,t0=-900.,t1=4470.,h=.2):
    m=np.array(p[:3],float);s=state(p);snap=np.zeros(18);V=np.zeros((len(rv),2))
    e=np.zeros((2500,5));n=L.run(m,s,T0,t0,h,e,2500,trev,len(trev),V,TG,snap);B=e[:n][::-1].copy()
    e2=np.zeros((2500,5));n=L.run(m,s,T0,t1,h,e2,2500,np.zeros(1),0,np.zeros(2),-9e9,np.zeros(18));return np.vstack([B,e2[:n]]),V[::-1],snap
def lights(p):
    d=dict(zip(N,p));S=[star(m) for m in p[:3]];off=[-5*np.log10(d['rA']),d['dB'],d['dC']]
    F={b:np.array([10**(-.4*(s[b]+o)) for s,o in zip(S,off)]) for b in('G','RP','BP','J','K')}
    return F,np.array([S[0]['R']*d['rA'],S[1]['R']*d['rB']]),F['RP']/F['RP'].sum()
def depths(ec,R,f):
    out=np.zeros(len(ec));wid=np.zeros(len(ec))
    for i,(t,b,v,fr,sg) in enumerate(ec):
        k=int(fr);s=b/RS;back=1-k
        if s<R[0]+R[1]:out[i]=100*f[back]*lost(R[k]/R[back],s/R[back]);wid[i]=2*np.sqrt((R[0]+R[1])**2-s*s)*RS/v*24
    return out,wid
