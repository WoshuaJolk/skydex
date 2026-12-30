"""Do positions and speeds follow the scan direction of Gaia? A half-resolved pair pulls the measured position by f(angle between scan and pair)."""
import csv,numpy as np
from search import load,base,orb,S
from sptest import ID,h_of
def psi_at(n,t):     # scan angle of the pass nearest in time
    d=load(n);T=(2017.5+d['t']-2010)*365.25;j=np.array([abs(T-a).argmin() for a in t]);return d['psi'][j],abs(T[j]-t)
if __name__=='__main__':
    for n in S:
        d=load(n);s=np.hypot(d['s'],.02);A=base(d);y=d['y'];q=d['psi'];f=lambda M:np.sum(((y-M@np.linalg.lstsq(M/s[:,None],y/s,rcond=None)[0])/s)**2);H=lambda m:np.c_[tuple(g(k*q) for k in m for g in(np.cos,np.sin))]
        print(n,'positions: chi2 no pair %.0f | odd harmonics 3 %.0f, 3+5 %.0f, 3+5+7 %.0f (even 2+4+6 %.0f) | passes %d'%(f(A),f(np.c_[A,H([3])]),f(np.c_[A,H([3,5])]),f(np.c_[A,H([3,5,7])]),f(np.c_[A,H([2,4,6])]),len(y)))
        rng=np.random.default_rng(1);z=[]
        for _ in range(300):
            qq=rng.permutation(q);M=np.c_[A,tuple(g(k*qq) for k in(3,5,7) for g in(np.cos,np.sin))[0],tuple(g(k*qq) for k in(3,5,7) for g in(np.cos,np.sin))[1]];M=np.c_[A,np.c_[tuple(g(k*qq) for k in(3,5,7) for g in(np.cos,np.sin))]];z.append(f(M))
        print('   shuffled angles, 3+5+7: lowest of 300 %.0f, median %.0f'%(min(z),np.median(z)))
        R=[r for r in csv.DictReader(open(f'rv_{ID[n]}.csv'))];t=np.array([float(r['obs_time_rv']) for r in R]);v=np.array([float(r['radial_velocity']) for r in R]);e=np.array([float(r['radial_velocity_error']) for r in R]);ok=np.array([r['rv_validity_flag']=='True' for r in R])&(abs(v)<300);p,dt=psi_at(n,t);k=ok&(dt<.3);t,v,e,p=t[k],v[k],e[k],p[k];o=np.ones(len(t));g=lambda M:np.sum(((v-M@np.linalg.lstsq(M/e[:,None],v/e,rcond=None)[0])/e)**2);h=h_of(n,t)
        print('   speeds %d: constant %.0f; published orbit shape %.0f (2 numbers, 5 more fitted by Gaia); scan angle 1x %.0f (3), 1x+2x %.0f (5), 1x+2x+3x %.0f (7)'%(len(t),g(o[:,None]),g(np.c_[o,h]),g(np.c_[o,np.cos(p),np.sin(p)]),g(np.c_[o,np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p)]),g(np.c_[o,np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p),np.cos(3*p),np.sin(3*p)])))
        for i in np.argsort(p%(2*np.pi)):print('      angle %4.0f  time %.1f speed %6.1f +- %.0f orbit %.2f'%(np.degrees(p[i])%360,t[i],v[i],e[i],h[i]))
