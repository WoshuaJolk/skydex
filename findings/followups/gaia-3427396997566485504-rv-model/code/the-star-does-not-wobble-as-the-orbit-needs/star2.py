"""Star 3427396997566485504: which orbits fit the Gaia speeds, the LAMOST speeds and the still position together?"""
import csv,sys,numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
from orbit import kepler
from search import load,base
from sptest import ID,O
R=[r for r in csv.DictReader(open(f'rv_{ID["g"]}.csv'))];T=np.array([(2010+float(r['obs_time_rv'])/365.25-2017.5)*365.25 for r in R]);V=np.array([float(r['radial_velocity']) for r in R]);E=np.array([float(r['radial_velocity_error']) for r in R]);k=abs(V)<300;T,V,E=T[k],V[k],E[k]
# LAMOST: 25 Oct 2012, 29 Oct 2013; days from 2017.5 (JD 2457936.875). 2012: mean of three lines, wide error
L=np.array([[2456225.8-2457936.875,-54.,8.],[2456594.8-2457936.875,-63.93,5.]])
d=load('g');B=base(d);s=np.hypot(d['s'],.048);W=1/s;Q=np.linalg.qr(B*W[:,None])[0];y0=d['y']*W;y0=y0-Q@(Q.T@y0);c00=y0@y0;plx=.467+.066
def shape(q,t):P,e,w,t0=q;A=kepler(2*np.pi*((t-t0)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(A/2),np.sqrt(1-e)*np.cos(A/2));return np.cos(nu+w)+e*np.cos(w)
def vfit(q,t,v,e):h=shape(q,t);A=np.c_[np.ones(len(t)),h]/e[:,None];p=np.linalg.lstsq(A,v/e,rcond=None)[0];return v/e-A@p,p
def sky(q,K):
    P,e,w,t0=q;a=abs(K)/4.74047*P/365.25*np.sqrt(1-e*e)/2/np.pi*plx;w=w+(np.pi if K<0 else 0);A=kepler(2*np.pi*((d['t']*365.25-t0)/P%1),e);X,Y=np.cos(A)-e,np.sqrt(1-e*e)*np.sin(A);sp,cp=np.sin(d['psi']),np.cos(d['psi']);b=1e9;c_,s_=np.cos(w),np.sin(w)
    for ci in np.linspace(-.95,.95,15):
        for Om in np.linspace(0,2*np.pi,25)[:-1]:
            C,Z=np.cos(Om),np.sin(Om);o=a/np.sqrt(1-ci*ci)*(sp*((c_*Z+s_*C*ci)*X+(-s_*Z+c_*C*ci)*Y)+cp*((c_*C-s_*Z*ci)*X+(-s_*C-c_*Z*ci)*Y))*W;r=y0-o+Q@(Q.T@o);b=min(b,r@r)
    return b-c00
def at(a):
    P,use,emax=a;t,v,e=use;b=None
    for e0 in ((0.05,) if emax<.1 else (.1,.4)):
        for w0 in np.arange(0,6.28,2.1):
            for f in (0,.33,.67):
                r=least_squares(lambda q:vfit((P*np.exp(q[3]),np.clip(q[0],0,emax),q[1],q[2]),t,v,e)[0],(min(e0,emax),w0,f*P,0),bounds=([-.01,-9,-2*P,-.004],[emax+.01,15,3*P,.004]),x_scale=(.05,.3,P*.05,.001),max_nfev=25)
                if b is None or 2*r.cost<b[0]:b=(2*r.cost,(P*np.exp(r.x[3]),np.clip(r.x[0],0,emax),r.x[1],r.x[2]))
    c,q=b;K=vfit(q,t,v,e)[1][1];return P,c,q,K,sky(q,K)
if __name__=='__main__':
    m=~np.isin(np.arange(len(T)),[]);cst=lambda t,v,e:np.sum(((v-np.average(v,weights=1/e**2))/e)**2)
    good=np.ones(len(T),bool);j=np.where(abs(V-8.113)<.01)[0][0]
    o=O[ID['g']];qg=(float(o['period']),float(o['eccentricity']),np.radians(float(o['arg_periastron'])),float(o['t_periastron']))
    for lab,k in(('all visits',good),('without the +8 visit',np.arange(len(T))!=j)):
        r,p=vfit(qg,T[k],V[k],E[k]);print(lab,k.sum(),'constant %.0f, published orbit shape %.0f with K %.1f'%(cst(T[k],V[k],E[k]),r@r,p[1]))
    D=[(cst(T[k],V[k],E[k])-np.sum(vfit(qg,T[k],V[k],E[k])[0]**2)) for i in range(len(T)) for k in[np.arange(len(T))!=i]];i=int(np.argmin(D));print('gain of the published orbit, all visits %.0f; without one visit %.0f to %.0f, lowest without speed %.1f'%(cst(T,V,E)-np.sum(vfit(qg,T,V,E)[0]**2),min(D),max(D),V[i]))
    t=np.r_[T,L[:,0]];v=np.r_[V,L[:,1]];e=np.r_[E,L[:,2]];pr=vfit(qg,T,V,E)[1];print('published orbit at the LAMOST dates:',np.round(pr[0]+pr[1]*shape(qg,L[:,0]),1),'seen',L[:,1])
    G=np.exp(np.arange(np.log(4),np.log(1500),.008))
    with Pool(8) as p:Z=p.map(at,[(x,(t,v,e),.7) for x in G],chunksize=4)
    print('constant, with LAMOST: %.0f for %d'%(cst(t,v,e),len(t)));Z.sort(key=lambda z:z[1]+max(z[4],0));pk=[]
    for z in Z:
        if all(abs(np.log(z[0]/a[0]))>.03 for a in pk):pk.append(z)
        if len(pk)==12:break
    for z in pk:
        f=abs(z[3])**3*z[2][0]*(1-z[2][1]**2)**1.5*1.0361e-7;g=np.linspace(.01,30,30000);print('P %.1f e %.2f K %.1f | speeds chi2 %.0f, sky %+.1f, sum %.0f | companion at least %.2f suns (giant 1.9)'%(z[2][0],z[2][1],abs(z[3]),z[1],z[4],z[1]+z[4],g[np.argmin(abs(g**3/(g+1.9)**2-f))]))
    x=[z for z in Z if 340<z[0]<400];z=min(x,key=lambda z:z[1]+z[4]);print('best near 369 d: P %.1f e %.2f K %.1f speeds %.0f sky %+.1f'%(z[2][0],z[2][1],abs(z[3]),z[1],z[4]))
