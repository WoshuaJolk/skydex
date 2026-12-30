"""Swing K of the speeds: Gaia's table with several error treatments, and all raw spectra together with one rest spectrum of the star (no table speeds). Period, shape and dates from the joint orbit or free."""
from joint import *
import hk
from orbit import kepler
from hk import ST,W2,setup,cost,conts,CK
from spec import prep
from scipy.optimize import minimize
ST['s']=(ID['s'],.88,101.6)
def h_(t,P,e,T,w):E=kepler(2*np.pi*((t-T)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(nu+w)+e*np.cos(w)
def spectra():t,v,ev,lam,F,E=hk.load('s');X,F,E=prep(lam,F,E);return t,v,ev,X,F,E
def Kfit(Sx,h,C,Ks,idx=None):c=W2.scan(Sx,h,Ks,idx,C);return W2.par(Ks,c)
def job(a):Sx,h,C,Ks,idx=a;return Kfit(Sx,h,C,Ks,idx)[0]
def pl(a):       # planted: best rest spectrum moved with swing K, fresh noise
    Sx,h,C,co,K,s,Ks,ns=a;g=np.random.default_rng(s);S=dict(Sx);S['F']=np.array([(W2.basis(S['x']-K*h[i]/CK,S['lo'],S['hi'],S['dk'])@co)*C[i]+g.normal(0,1,len(S['x']))*ns/S['W'][i] for i in range(len(h))]);C2=conts(S,49.4*h);return Kfit(S,h,C2,Ks)[0]
if __name__=='__main__':
    d=getd();d['ja']=0.;x=np.load('x.npy');q=x[:7]
    for lab,sc,cut in(('errors as listed',1,9),('all speeds within 3 errors',1,3),('all speeds within 2 errors',1,2)):
        e=dict(d);e['sv']=d['sv']*sc;c,y=fitl(e,[x]);r=res(y,e,'dark',PR,full=True);m=abs(r[1])<cut
        for k in('tv','v','sv'):e[k]=e[k][m]
        c,y=fitl(e,[y]);r=res(y,e,'dark',PR,full=True);K0=r[4];b=ratio(e,y);print('Gaia table, %-45s joint K %.2f companion %.3f ratio %.3f +- %.3f chi2 speeds %.1f of %d'%(lab,K0,y[6],*b,(r[1]**2).sum(),m.sum()))
        P,ec,T,w=np.exp(y[0]),y[1],y[2],y[3];f=lambda z:(lambda A:(lambda s:((e['v']-A@s)/e['sv']))(np.linalg.lstsq(A/e['sv'][:,None],e['v']/e['sv'],rcond=None)[0]))(np.c_[np.ones(m.sum()),h_(e['tv'],np.exp(z[0]),min(abs(z[1]),.9),z[2],z[3])])
        z=least_squares(f,[np.log(P),ec,T,w],x_scale=[.0005,.03,.003,.2]).x;hh=h_(e['tv'],np.exp(z[0]),min(abs(z[1]),.9),z[2],z[3]);A=np.c_[np.ones(m.sum()),hh]/e['sv'][:,None];N=np.linalg.inv(A.T@A);print('      speeds alone: K %.2f +- %.2f e %.3f'%((N@(A.T@(e['v']/e['sv'])))[1],N[1,1]**.5,abs(z[1])))
    P,ec,T,w=np.exp(x[0]),x[1],x[2],x[3];t,v,ev,X,F,E=spectra();h=h_(2010+t/365.25-2017.5,P,ec,T,w);Ks=np.arange(42,57.1,1.);L_=len(h)
    with Pool(9) as p:
        for kn in(14,10,20):
            W2.KN['s']=kn;Sx=setup(X,F,E,'s',120.);C=conts(Sx,49.4*h);K,s=Kfit(Sx,h,C,Ks);C=conts(Sx,K*h);K,s=Kfit(Sx,h,C,Ks);m,co,_=cost(Sx,K*h,out=True,cont=C);ns=np.sqrt(m/(np.sum(E<100)-len(co)))
            if kn!=14:print('raw spectra, knots %d km/s: K %.2f +- %.2f'%(kn,K,s*ns),flush=True);continue
            D=np.array(p.map(job,[(Sx,h,C,Ks,np.delete(np.arange(L_),i)) for i in range(L_)],chunksize=2));B=np.array(p.map(pl,[(Sx,h,C,co,49.4,s_,Ks,ns) for s_ in range(36)],chunksize=2));print('raw spectra, S/N %.1f, knots %d km/s: K %.2f +- %.2f, leave-out error %.2f (range %.2f to %.2f) | planted 49.40: %.2f +- %.2f'%(np.median(1/E),kn,K,s*ns,np.sqrt((L_-1)/L_*np.sum((D-D.mean())**2)),D.min(),D.max(),B.mean(),B.std()),flush=True)
