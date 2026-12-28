"""Errors (events and points drawn again), other edge darkening, forecast from ZTF alone, date of old eclipses"""
import sys,numpy as np,ecl
from ecl import *
from multiprocessing import Pool
D=load();rs=lambda q:q.x
def boot(s):
    g=np.random.default_rng(s);E={}
    for b,x in D.items():
        n=np.floor(x[:,0]).astype(int);u=np.unique(n);pick=g.choice(u,len(u));y=np.concatenate([x[n==k] for k in pick]);E[b]=y
    q=fit(E,ks=(.7,1.1),ci=(.031,));return q.x if q else None
def alt(a):
    nm,sc=a
    for b,(u,v) in LD.items():
        w=(1-sc*u*(1-MU)-sc*v*(1-MU)**2)*RR;ecl.W[b]=w/w.sum()
    return nm,fit(D)
def sub(bs):
    E={b:(x if b in bs else x[:0]) for b,x in D.items()};return bs,fit(E)
if __name__=='__main__':
    with Pool(8) as p:
        for nm,q in p.map(alt,[('edge darkening x0.8',.8),('edge darkening x1.2',1.2)],1):show(q,nm=nm)
        bs,q=p.map(sub,[('g','r','i')])[0];show(q,nm='ZTF only')
        for b in('G','W1','W2'):
            x=D[b];m=fade(x[:,0],'r' if b=='G' else b,q.x[:7],np.exp(q.x[8]))
            for t,o,e,mm in zip(x[:,0],x[:,1],x[:,2],m):
                if mm>.01 or o>.05:print('  forecast %s %.2f seen %.3f +- %.3f forecast %.3f'%(b,t,o,e,mm))
        R=np.array([r for r in p.map(boot,range(160)) if r is not None])
    np.save('boot.npy',R);P,T,es,ec,ci,s,k=R[:,:7].T;e=np.hypot(es,ec);r1=s/(1+k)
    J=np.exp(R[:,7:13]);pr=lambda n,v:print('%-40s %.4f  (16-84%%: %.4f to %.4f; 2.5-97.5%%: %.4f to %.4f)'%(n,np.median(v),*np.percentile(v,[16,84,2.5,97.5])))
    pr('period',P);pr('main eclipse',T);pr('eccentricity',e);pr('w deg',np.degrees(np.arctan2(es,ec)));pr('inclination',90-np.degrees(np.arcsin(ci)));pr('(R1+R2)/a',s);pr('R2/R1',k);pr('R1/a',r1);pr('R2/a',s-r1)
    for j,b in enumerate(B):pr('surface brightness 2/1 '+b,J[:,j])
    pr('light 2/1 r',J[:,1]*k*k);pr('J g/W1',J[:,0]/J[:,4]);pr('J g/r',J[:,0]/J[:,1])
    # 2MASS date and coming eclipses
    t=np.array([50987.38]);
    f=np.array([fade(t+0,'W1',R[n,:7],J[n,4])[0] for n in range(len(R))]);pr('fade on 2MASS date',f)
    tt=np.arange(0,865.4,.05)
    def sec(n):
        d,fr=sky(R[n,1]+tt,*R[n,:5]);d=np.where(fr,9,d);return tt[np.argmin(d)]
    S=np.array([sec(n) for n in range(len(R))]);pr('second eclipse after main, days',S);pr('phase',S/P);pr('second eclipse of 1998',T-10*P+S)
    pr('next main',T+3*P);pr('next second after now',T+S+3*P)
    pr('next second (2026)',T+S+2*P)
    for nm,ph in(('main',0*S),('second',S)):
        L=[]
        for n in range(len(R)):
            h=np.arange(-25,25,.05);d,fr=sky(R[n,1]+ph[n]+h,*R[n,:5]);L.append((d<R[n,5]).sum()*.05)
        pr('length of %s eclipse, days'%nm,np.array(L))
