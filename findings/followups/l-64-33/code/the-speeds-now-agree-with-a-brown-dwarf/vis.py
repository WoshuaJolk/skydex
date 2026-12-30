"""Speed of every visit from the raw Gaia spectra against a clean template made of 40 normal red dwarfs of the same colour, then the swing K on the sky orbit of L 64-33."""
import csv,re,sys,numpy as np
from multiprocessing import Pool
import small as R
from small import *
import hk
from scipy.interpolate import CubicSpline
from hk import shape,ST,W2,setup,cost,conts,CK
from spec import prep
IDS=dict(re.findall(r"'(\w+)': ?'(\d+)'",open('getsp.py').read()));ST.update({k:(i,.336,1061.5) for k,i in IDS.items()});KNOT=9.
def orbit():
    d=load('l',True);P=1061.5/365.25;c,q=fit(d,.065,[[P,.55,t*P] for t in np.arange(0,1,.125)]);c,p,r=lin(q,d,.065);return d,q,p,c
def raw(k):t,v,ev,lam,F,E=hk.load(k);X,F,E=prep(lam,F,E);return t,v,ev,X,F,E
def smooth(X,F,E,s,vm):W2.KN['tm']=KNOT;Sx=setup(X,F,E,'tm',vm);C=conts(Sx,s);return Sx,cost(Sx,s,out=True,cont=C)[1]
def mean(k):       # mean spectrum of a star and its Gaia speed
    t,v,ev,X,F,E=raw(k);m=np.isfinite(v);w=1/E**2;return X,(F*w).sum(0)/w.sum(0),1/np.sqrt(w.sum(0)),np.average(v[m],weights=1/ev[m]**2)
def build(pp,ks):  # template: 40 normal dwarfs, each at its own Gaia speed
    global TM
    M=pp.map(mean,ks,chunksize=2);X=M[0][0];F=np.array([m[1] for m in M]);E=np.maximum(np.array([m[2] for m in M]),.004);s=np.array([m[3] for m in M]);Sx,c=smooth(X,F,E,s,320.);return Sx['lo'],Sx['hi'],Sx['dk'],c
def measure(a):
    k,T,K,q,p=a;t,v,ev,X,F,E=raw(k);h=shape(q,p,t);lo,hi,dk,c=T
    if K:          # planted swing: shift of the star's own mean spectrum (cubic spline) added to each visit, noise untouched
        w=1/E**2;m_=(F*w).sum(0)/w.sum(0);cs=CubicSpline(X,m_);F=np.array([F[i]+(cs(np.clip(X-K*h[i]/CK,X[0],X[-1]))-m_)*np.median(F[i][E[i]<100])/np.median(m_) for i in range(len(t))])
    m=np.isfinite(v);v0=np.average(v[m],weights=1/ev[m]**2);f=lambda u:W2.basis(X-u/CK,lo,hi,dk)@c;x=(X-X.mean())/(X[-1]-X[0])*2;ok=(X>X[0]+60/CK)&(X<X[-1]-60/CK)
    w=1/E**2;A0=(F*w).sum(0)/w.sum(0)          # mean spectrum against the template: speed offset and shape first
    for _ in range(4):
        B=np.c_[(f(v0+1)-f(v0-1))/2,f(v0),f(v0)*x,f(v0)*x*x,f(v0)*x**3,np.ones_like(x),x];p_=np.linalg.lstsq(B[ok],A0[ok],rcond=None)[0];v0+=p_[0]/p_[1]
    dep=lambda u:np.c_[f(u),f(u)*x,f(u)*x*x,f(u)*x**3,np.ones_like(x),x]@p_[1:];M0=dep(v0);B=np.c_[(dep(v0+1)-dep(v0-1))/2,M0,M0*x,M0*x*x]          # line depth fixed by the mean spectrum of the star
    o=[]
    for i in range(len(t)):
        w=ok/E[i];A=B*w[:,None];N=np.linalg.inv(A.T@A);z=N@(A.T@(F[i]*w));r=F[i]*w-A@z;o.append((z[0]/(z[1]),np.sqrt(N[0,0])/abs(z[1]),(r@r)/(ok&(E[i]<100)).sum()))
    o=np.array(o);return t,v,ev,o[:,0],o[:,1],o[:,2],np.median(1/E),v0
def swing(h,v,e):        # K and its error with extra noise set by the scatter
    j=0.
    while True:
        w=1/np.hypot(e,j);A=np.c_[np.ones(len(h)),h]*w[:,None];N=np.linalg.inv(A.T@A);p=N@(A.T@(v*w));r=v*w-A@p
        if r@r<=len(h)-2 or j>5:break
        j+=.02
    w0=np.sum(((v-np.average(v,weights=w*w))*w)**2);return p[1],np.sqrt(N[1,1]),j,w0-r@r
