"""Something else in the data? Leftovers of the sky orbit and of the speeds, searched for a second round orbit; the same search on normal dwarfs."""
from vis import *
import os
def sky(k):
    d=load(k,True);n=len(d['y']);S_,C_=np.sin(d['psi']),np.cos(d['psi']);A0=base(d)
    if k=='l':
        dd,q,p,c=orbit();P,e,T=q;E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);A0=np.c_[A0,C_*X,S_*X,C_*Y,S_*Y]
    ja=0.;f=lambda A:np.linalg.lstsq(A/np.hypot(d['s'],ja)[:,None],d['y']/np.hypot(d['s'],ja),rcond=None)
    def c2(A):w=1/np.hypot(d['s'],ja);r=d['y']*w-A*w[:,None]@np.linalg.lstsq(A*w[:,None],d['y']*w,rcond=None)[0];return r@r
    while c2(A0)>n-A0.shape[1]-(3 if k=='l' else 0) and ja<2:ja+=.002
    c0=c2(A0);g=np.geomspace(12,900,2500);v=np.array([c2(np.c_[A0,C_*np.cos(a),S_*np.cos(a),C_*np.sin(a),S_*np.sin(a)]) for a in (2*np.pi*d['t']*365.25/P for P in g)]);return k,n,ja,c0-v.min(),g[v.argmin()]
def spd(a):
    k,t,s,es,h=a;w0=es;K,e,j,_=swing(h,s,es);w=1/np.hypot(es,j);B=np.c_[np.ones(len(t)),h] if k=='l' else np.ones((len(t),1));c=lambda A:(lambda r:r@r)(s*w-A*w[:,None]@np.linalg.lstsq(A*w[:,None],s*w,rcond=None)[0]);g=1/np.linspace(1/900,1/3,6000);v=np.array([c(np.c_[B,np.cos(2*np.pi*t/P),np.sin(2*np.pi*t/P)]) for P in g]);return k,j,c(B)-v.min(),g[v.argmin()]
if __name__=='__main__':
    d,q,p,c=orbit();ks=[k for k in IDS if k!='l'];ea=['l']+[k for k in ks if os.path.exists(f'ea/{IDS[k]}.csv')]
    with Pool(9) as pp:
        T=build(pp,ks);Z=pp.map(measure,[(k,T,0,q,p) for k in IDS],chunksize=1);S_=pp.map(spd,[(k,z[0],z[3],z[4],shape(q,p,z[0])) for k,z in zip(IDS,Z)],chunksize=1);A=pp.map(sky,ea,chunksize=1)
    a=A[0];o=np.array([x[2:4] for x in A[1:]]);print('sky: L 64-33 extra noise %.3f mas, best second period %.1f d gain %.1f | %d normal dwarfs: extra noise median %.3f (largest %.3f), gain median %.1f, as large as ours in %d'%(a[2],a[4],a[3],len(o),np.median(o[:,0]),o[:,0].max(),np.median(o[:,1]),(o[:,1]>=a[3]).sum()))
    a=next(x for x in S_ if x[0]=='l');o=np.array([x[1:3] for x in S_ if x[0]!='l']);print('speeds: L 64-33 extra noise %.2f km/s, best second period %.1f d gain %.1f | %d normal dwarfs: extra noise median %.2f, as large as ours in %d; gain median %.1f, as large as ours in %d'%(a[1],a[3],a[2],len(o),np.median(o[:,0]),(o[:,0]>=a[1]).sum(),np.median(o[:,1]),(o[:,1]>=a[2]).sum()))
