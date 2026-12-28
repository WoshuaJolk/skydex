"""Steady waves of five heavy white dwarfs, and of a likely sixth, J1417+1805, that is not counted: check of the measured numbers on the page.
  python check_waves.py               period, size and moment in each survey, the same with the period from ZTF alone, halves of ZTF, the Moon's 29.5-day signal in ZTF, one-day copies, and the data never used in the search (under a minute; needs numpy)
  python check_waves.py J1651-0307    blind search of one star, 2 to 72 minutes: Gaia alone, ZTF alone, both, and both after shuffling (a few minutes, 2 GB; needs finufft)
epochs.csv: Gaia G and ZTF g, r (used to find the waves). unused.csv: ZTF i and Pan-STARRS (never used to find them). neighbours.csv: Gaia G of the star next to J2219-1654 (5.1 arcsec) and of the brighter one next to J0632-1734 (10.0 arcsec).
Each light curve (one filter, field and chip) has its own zero. Times: barycentre, TDB. Sizes are from the middle to the top of the wave, in 0.001 mag."""
import sys,csv,numpy as np
P={'J1651-0307':528.1456,'J1142+2936':2369.4546,'J1728+4256':1735.9757,'J2219-1654':494.38876,'J0632-1734':2491.7030,'J1417+1805':2700.6600}; T0=58600.; NOT_COUNTED='J1417+1805'
def read(name):
    D={}
    for r in csv.DictReader(open(sys.path[0]+'/'+name)): D.setdefault(r['star'],{}).setdefault(r['curve'],[]).append((float(r['mjd_tdb'])-T0,float(r['mag']),float(r['err'])))
    return {s:{c:level(*np.array(v).T,floor=.004 if c[0]=='P' else 0.) for c,v in d.items()} for s,d in D.items()}
def level(t,m,e,floor):
    """add scatter to the errors until the mean square of (magnitude / error) is 1"""
    e=np.hypot(e,floor); s=0.
    for _ in range(80): w=1/(e*e+s*s); z=m-(w*m).sum()/w.sum(); x=(w*z*z).sum()/(len(m)-1); s=np.sqrt(max(s*s+(x-1)*np.median(e*e+s*s)*.7,0))
    q=e*e+s*s; w=1/q; z=m-(w*m).sum()/w.sum(); return t,z,w/max((w*z*z).sum()/(len(m)-1),1.)
def fit(B,F):
    """one common wave per frequency in F (cycles a day); returns the drop in chi-square, the coefficients and their covariance"""
    t,m,w=(np.concatenate([b[k] for b in B.values()]) for k in range(3)); i=np.repeat(np.arange(len(B)),[len(b[0]) for b in B.values()]); w=np.sqrt(w); n=len(B); O=(i[:,None]==np.arange(n))*1.
    X=np.column_stack([O]+[q(2*np.pi*((f*t)%1)) for f in F for q in (np.cos,np.sin)])*w[:,None]; y=m*w; c=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X[:,:n]@np.linalg.lstsq(X[:,:n],y,rcond=None)[0]; return r@r-((y-X@c)**2).sum(),c[n:],np.linalg.inv(X.T@X)[n:,n:]
def wave(c,C): A=np.hypot(*c); u=c/A; v=np.array([-u[1],u[0]]); return 1000*A,1000*np.sqrt(u@C@u),(np.arctan2(-c[1],-c[0])/2/np.pi)%1,np.sqrt(v@C@v)/A/2/np.pi
def refine(B,f0,h=4e-4):
    F=f0+np.arange(-h,h,8e-6); y=[fit(B,[f])[0] for f in F]; F=F[int(np.argmax(y))]+np.arange(-1.2e-5,1.21e-5,1e-6); y=np.array([fit(B,[f])[0] for f in F]); a=np.polyfit(F-F[12],y,2); return F[12]-a[1]/2/a[0],1/np.sqrt(-a[0]),fit(B,[F[12]-a[1]/2/a[0]])[0]
def pick(B,s): return {k:v for k,v in B.items() if k[0] in s}
def cut(B,g): B={k:tuple(x[g(v[0])] for x in v) for k,v in B.items()}; return {k:v for k,v in B.items() if len(v[0])>7}
turn=lambda x:(x+.5)%1-.5
def share(X,c,f,shift=0.,moved=0.):
    """size of the wave in X as a share of the wave c predicted from Gaia and ZTF g, r (1 = as predicted, 0 = none)"""
    t,m,w=(np.concatenate([b[k] for b in X.values()]) for k in range(3)); i=np.repeat(np.arange(len(X)),[len(b[0]) for b in X.values()]); w=np.sqrt(w); O=(i[:,None]==np.arange(len(X)))*w[:,None]; a=2*np.pi*((f*(t+shift)+moved)%1); S=(c[0]*np.cos(a)+c[1]*np.sin(a))*w; S=S-O@np.linalg.lstsq(O,S,rcond=None)[0]; return S@(m*w)/(S@S),(S@S)**-.5
def table():
    q=np.array([float(r['cycles_a_day']) for r in csv.DictReader(open(sys.path[0]+'/ztf_best_frequencies.csv'))]); print(f'{(abs(q-np.round(q))<.012).sum()} of {len(q)} stars with a strong best period in ZTF lie within 0.012 cycles a day of a whole number')
    D,U,NB=read('epochs.csv'),read('unused.csv'),read('neighbours.csv'); rng=np.random.default_rng(1); tot={'P':[0,0],'i':[0,0]}
    for s,p in P.items():
        B=D[s]; f,ef,J=refine(B,86400/p); x,c,C=fit(B,[f]); R={b:(lambda q:(q[0],)+wave(*q[1:]))(fit(pick(B,b),[f])) for b in ('G','g','r','gr')}
        print(f'\n{s}{" (likely sixth, NOT COUNTED: %.4f cycles a day, within 0.012 of a whole number)"%f if s==NOT_COUNTED else ""}  period {86400/f:.5f} +- {86400/f**2*ef:.5f} s, gain in chi-square {J:.0f}; a maximum at MJD {T0+wave(c,C)[2]/f:.5f} +- {wave(c,C)[3]/f:.5f} (TDB, barycentre)')
        print('   size '+', '.join(f'{n} {R[b][1]:.1f} +- {R[b][2]:.1f} (gain {R[b][0]:.0f})' for b,n in (('G','Gaia G'),('g','ZTF g'),('r','ZTF r')))); print(f'   Gaia maximum minus ZTF maximum: {turn(R["G"][3]-R["gr"][3]):+.3f} +- {np.hypot(R["G"][4],R["gr"][4]):.3f} cycle')
        Z=pick(B,'gr'); fz,ez,_=refine(Z,86400/p); u,v=(wave(*fit(pick(B,b),[fz])[1:]) for b in ('G','gr')); q=[np.average(np.concatenate([x[0] for x in X.values()]),weights=np.concatenate([x[2] for x in X.values()])) for X in (pick(B,'G'),Z)]; print(f'   period from ZTF alone {86400/fz:.5f} +- {86400/fz**2*ez:.5f} s; Gaia maximum minus ZTF maximum with it: {turn(u[2]-v[2]):+.4f} +- {np.sqrt(u[3]**2+v[3]**2+((q[1]-q[0])*ez)**2):.4f} cycle')
        m=np.median(np.concatenate([v[0] for v in Z.values()])); H=[fit(cut(Z,g),[f]) for g in (lambda t:t<m,lambda t:t>=m)]; w=[wave(*h[1:]) for h in H]; print(f'   ZTF first half {w[0][0]:.0f} +- {w[0][1]:.0f} (gain {H[0][0]:.0f}), second half {w[1][0]:.0f} +- {w[1][1]:.0f} (gain {H[1][0]:.0f}), maximum moves by {turn(w[1][2]-w[0][2]):+.3f} +- {np.hypot(w[0][3],w[1][3]):.3f} cycle')
        print('   copies up to 3 cycles a day away fall short by at least %.0f'%(J-max(fit(B,[f+k*d+q])[0] for k in (-3,-2,-1,1,2,3) for d in (1.,1.0027379) for q in np.arange(-3e-4,3.1e-4,3e-5))))
        L=1/29.5306; print('   29.5-day signal of the Moon in ZTF: gain %.0f in ZTF alone, where the wave has %.0f; gain of the wave in both surveys after removing it: %.0f'%(fit(Z,[L])[0],fit(Z,[f])[0],fit(B,[f,L])[0]-fit(B,[L])[0]))
        N=[fit(B,[f,2*f])[0]]; N.append(fit(B,[f,2*f,f/2,1.5*f])[0]-N[0]); q=np.array([fit(B,[f,2*f,z,z+f])[0]-N[0] for z in rng.uniform(8,360,300)]); print(f'   unequal alternate waves: gain {N[1]:.0f}, as good at {(q>=N[1]).sum()} of 300 random places')
        if s==NOT_COUNTED: print('   slow changes in ZTF, 5 days to 9 years: highest gain %.0f'%max(fit(Z,[z])[0] for z in np.arange(3e-4,.2,1e-4)))
        if s in NB: print('   neighbour in Gaia: %.1f +- %.1f at this period'%wave(*fit(NB[s],[f])[1:])[:2])
        for b,n,sh in (('i','ZTF i',(0.,)),('P','Pan-STARRS',(0.,-35/86400))):
            X=pick(U[s],b)
            if not X: continue
            for d in sh:
                a,e=share(X,c,f,d); v=np.array([(lambda z:z[0]/z[1])(share(X,c,z,0.,u)) for z,u in zip(rng.uniform(20,720,2000),rng.uniform(0,1,2000))]); print(f'   never used: {n}, {sum(len(v[0]) for v in X.values())} points{", clock 35 s earlier" if d else ""}: {a:.2f} +- {e:.2f} of the predicted wave; {(v>=a/e).sum()} of 2,000 random periods and moments do as well')
                if not d and s!=NOT_COUNTED: tot[b][0]+=a/e**2; tot[b][1]+=1/e**2
    print(); [print(n,f'the five counted stars together: {tot[b][0]/tot[b][1]:.2f} +- {tot[b][1]**-.5:.2f} of the predicted wave') for b,n in (('i','ZTF i,'),('P','Pan-STARRS,'))]
def search(s):
    import finufft; df=5e-5; F0=20.; N=int(700/df); F=F0+df*np.arange(N); mid=F0+df*(N//2); rng=np.random.default_rng(3); B=read('epochs.csv')[s]
    nu=lambda t,c,k: finufft.nufft1d1(2*np.pi*((k*df*t)%1),(c*np.exp(-2j*np.pi*((k*mid*t)%1))).astype(complex),N,isign=-1,eps=1e-6)
    def part(B):
        W2=nu(*(np.concatenate([b[k] for b in B.values()]) for k in (0,2)),2); W=sum(b[2].sum() for b in B.values()); Q=[.5*(W+W2.real),.5*(W-W2.real),-.5*W2.imag]
        for t,m,w in B.values(): z=nu(t,w,1)/np.sqrt(w.sum()); Q[0]-=z.real**2; Q[1]-=z.imag**2; Q[2]+=z.real*z.imag
        return Q
    def proj(B,mix=False): z=nu(np.concatenate([b[0] for b in B.values()]),np.concatenate([(lambda y:w*(y-(w*y).sum()/w.sum()))(rng.permutation(m) if mix else m) for t,m,w in B.values()]),1); return z.real,-z.imag
    gain=lambda Q,a,b:(Q[1]*a*a+Q[0]*b*b-2*Q[2]*a*b)/np.maximum(Q[0]*Q[1]-Q[2]**2,1e-3)
    G,Z=pick(B,'G'),pick(B,'gr'); QG,QZ=part(G),part(Z); QA=[x+y for x,y in zip(QG,QZ)]; g,z=proj(G),proj(Z)
    for n,x in (('Gaia alone',gain(QG,*g)),('ZTF alone',gain(QZ,*z)),('both',gain(QA,g[0]+z[0],g[1]+z[1]))):
        j=x.argmax(); d=np.zeros(N,bool)
        for k in (-3,-2,-1,1,2,3): d|=abs(F-F[j]-k*1.0027379)<.03
        far=~d&(abs(F-F[j])>.03); near=abs(F-86400/P[s])<1e-3; print(f'{s} {n}: best {86400/F[j]:.4f} s (gain {x[j]:.0f}); at the listed period {x[near].max():.0f}; best copy up to 3 cycles a day away {x[d].max():.0f}; best elsewhere {x[far].max():.0f}',flush=True)
    m=[]
    for _ in range(5): a,b=proj(G,True),proj(Z,True); m.append(gain(QA,a[0]+b[0],a[1]+b[1]).max())
    print(f'{s} both, shuffled five times: highest gain {max(m):.0f}')
if __name__=='__main__': search(sys.argv[1]) if len(sys.argv)>1 else table()
