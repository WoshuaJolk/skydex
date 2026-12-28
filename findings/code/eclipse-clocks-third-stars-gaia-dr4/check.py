"""check.py [N]: does the light of an eclipsing pair move on the sky as its published timing orbit demands?
Reads claims.csv (141 published orbits), visits_1.csv and visits_2.csv (Gaia DR4 positions, one per visit), results.csv (the registered test).
Prints the counts of the page, does the date-and-shape test for every star against every claim, and measures how large an orbit
the visits allow for the 20 stars where the published one does not fit. N = number of processes (default 4). 2 to 6 minutes with 4.
(free_orbit.py repeats the registered test itself.)"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import csv,math,sys,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); rd=lambda f: list(csv.DictReader(open(os.path.join(H,f)))); YR=365.25
fl=lambda x: float(x) if x not in('',None) else float('nan')
C=rd('claims.csv'); V=collections.defaultdict(list)
for f in('visits_1.csv','visits_2.csv'):
    for r in rd(f): V[r['star']].append([float(r[k]) for k in('jd_tcb','scan_angle_deg','parallax_factor','position_mas','error_mas')])

def kepler(M,e):
    M=np.mod(M+np.pi,2*np.pi)-np.pi; E=M+e*np.sin(M)
    for _ in range(25): E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    return E
class Star:
    """visits with position, proper motion and parallax taken out; the error floor makes chi2 per degree of freedom 1 for the straight line"""
    def __init__(s,name):
        a=np.array(V[name]).T; s.jd=a[0]; th=np.radians(a[1]); s.s,s.c=np.sin(th),np.cos(th); s.w=a[3]; t=(a[0]-2457936.875)/YR
        A=np.column_stack([s.s,s.c,a[2],s.s*t,s.c*t]); ok=np.ones(len(t),bool); s.A=A; s.e=a[4]
        for _ in range(6):
            def fit(j):
                W=ok/np.hypot(a[4],j); p=np.linalg.lstsq(A*W[:,None],s.w*W,rcond=None)[0]; r=s.w-A@p; return ((r*W)**2).sum()-(ok.sum()-5),r
            lo,hi=0.,200.
            if fit(0.)[0]<=0: hi=0.
            else:
                for _ in range(45):
                    m=(lo+hi)/2
                    if fit(m)[0]>0: lo=m
                    else: hi=m
            r=fit(hi)[1]; new=abs(r)<5*np.hypot(a[4],hi)
            if (new==ok).all(): break
            ok=new
        s.ok,s.floor,s.rms=ok,hi,r[ok].std(); s.setnoise(hi)
    def setnoise(s,j):
        s.W=s.ok/np.hypot(s.e,j); s.Q=np.linalg.qr(s.A*s.W[:,None])[0]; y=s.w*s.W; s.y=y-s.Q@(s.Q.T@y); s.chi=s.y@s.y; s.n=int(s.ok.sum())
    def orbit(s,P,e,T):
        """normal matrix and right side for the four orbit constants A,B,F,G (P in days, T = date of closest approach, JD)"""
        E=kepler(2*np.pi*(s.jd-T)/P,e); X,Y=np.cos(E)-e,math.sqrt(1-e*e)*np.sin(E); K=np.column_stack([s.c*X,s.s*X,s.c*Y,s.s*Y])*s.W[:,None]; K=K-s.Q@(s.Q.T@K); return K.T@K,K.T@s.y
def shape(w,O,ci):
    cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O); return np.stack([cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci],-1)
O_,c_=[x.ravel() for x in np.meshgrid(np.arange(60)*np.pi/30,np.linspace(-.98,.98,50),indexing='ij')]
def size(c,plx):
    """orbit of the pair on the sky for a dark third star [mas]: smallest (edge-on) one for a light-time orbit, true one if dynamics gave the masses"""
    return (fl(c['aAB_sini_Rsun']) if c['kind']=='ltte' else fl(c['aAB_Rsun']))/215.032*plx
def date_and_shape(s,c,plx):
    """gain in log-likelihood with period, eccentricity, argument and date as published (period and date may shift by 2 errors, at least 2% of the period); free tilt and direction; size 0.1 to 1.5 of a dark third star's"""
    P,eP,e,w,T,eT=[fl(c[k]) for k in('P2_d','P2_err','e2','omega2_deg','tau2_mjd','tau2_err')]; e=0. if e!=e else min(e,.94); a=size(c,plx); sz=a/np.sqrt(1-c_*c_) if c['kind']=='ltte' else np.full(len(c_),a)
    sP=min(max(0 if eP!=eP else eP,.01*P),.05*P); sT=min(max(0 if eT!=eT else eT,.01*P),.05*P); best=0.
    for om in([math.radians(w)] if w==w else np.arange(4)*np.pi/4):
        U=shape(om,O_,c_)*sz[:,None]
        for x in(-2,-1,0,1,2):
            for y in((-2,-1,0,1,2) if T==T else np.arange(10)*P/10/sT):
                N,b=s.orbit(P+x*sP,e,(T if T==T else 57000.)+2400000.5+y*sT); B=U@b; q=np.einsum('ij,jk,ik->i',U,N,U); k=np.clip(B/np.maximum(q,1e-12),.1,1.5); best=max(best,float((2*k*B-k*k*q).max()))
    return -s.n/2*math.log(max(1-best/s.chi,1e-6))
al,be=[x.ravel() for x in np.meshgrid(np.arange(72)*np.pi/36,np.arange(72)*np.pi/36,indexing='ij')]; DIR=np.stack([np.cos(al)*np.cos(be),np.cos(al)*np.sin(be),np.sin(al)*np.cos(be),np.sin(al)*np.sin(be)],-1)
def largest(s,c,free=False):
    """largest orbit of the light centre [mas] that the visits allow at 3 sigma: period within 10% (or 3 errors), eccentricity within 0.1 (or 3 errors), any date, tilt and direction. free: period within 30%, eccentricity 0 to 0.9"""
    P,eP,e,ee=[fl(c[k]) for k in('P2_d','P2_err','e2','e2_err')]; dP=.3*P if free else max(.1*P,3*eP if eP==eP else 0); de=max(.1,3*ee if ee==ee else 0); R=[]
    es=np.linspace(0,.9,13) if free else np.linspace(max(0,e-de),min(.9,e+de),7); nT=36 if free else 30
    ex=np.repeat(es,nT); f=np.tile(np.arange(nT)/nT,len(es))
    for p in 1/np.linspace(1/(P+dP),1/(P-dP),25 if free else 13):
        E=kepler(2*np.pi*(s.jd-2457000.-f[:,None]*p)/p,ex[:,None]); X,Y=np.cos(E)-ex[:,None],np.sqrt(1-ex*ex)[:,None]*np.sin(E); K=np.stack([s.c*X,s.s*X,s.c*Y,s.s*Y],-1)*s.W[:,None]; K=K-s.Q@(s.Q.T@K); b=np.einsum('nij,i->nj',K,s.y); I=np.linalg.inv(np.einsum('nij,nik->njk',K,K)+1e-9*np.eye(4)); x0=np.einsum('nij,nj->ni',I,b); R+=list(zip((x0*b).sum(1),x0,I))
    top=max(r[0] for r in R); out=0.
    for g,x0,I in R:
        d=9-(top-g)
        if d>0: out=max(out,float((DIR@x0+math.sqrt(d)*np.sqrt(np.einsum('ij,jk,ik->i',DIR,I,DIR))).max()))
    return out,top
def published(s,c,plx):
    """published orbit with a dark third star, in the tilt and direction that suit the visits best: shift of every visit [mas], what is left of it and of the measured positions after a straight line is taken out"""
    P,e,w,T=[fl(c[k]) for k in('P2_d','e2','omega2_deg','tau2_mjd')]; a=size(c,plx); sz=a/np.sqrt(1-c_*c_) if c['kind']=='ltte' else np.full(len(c_),a); T+=2400000.5
    N,b=s.orbit(P,e,T); U=shape(math.radians(w),O_,c_)*sz[:,None]; i=(np.einsum('ij,jk,ik->i',U,N,U)-2*U@b).argmin(); E=kepler(2*np.pi*(s.jd-T)/P,e); X,Y=np.cos(E)-e,math.sqrt(1-e*e)*np.sin(E); z=np.column_stack([s.c*X,s.s*X,s.c*Y,s.s*Y])@U[i]
    line=lambda y: y-s.A@np.linalg.lstsq(s.A*s.W[:,None],y*s.W,rcond=None)[0]
    return line(z),line(s.w)
def rms(s,r): k=s.ok; W=s.W[k]**2; return math.sqrt((W*r[k]**2).sum()/W.sum())
def planted(s,c,plx,n=20):
    """the published orbit added to the star's own visits in n random tilts and directions: how often would it be called excluded?"""
    rng=np.random.default_rng(8); P,e,w,T=[fl(c[k]) for k in('P2_d','e2','omega2_deg','tau2_mjd')]; a=size(c,plx); E=kepler(2*np.pi*(s.jd-T-2400000.5)/P,e); X,Y=np.cos(E)-e,math.sqrt(1-e*e)*np.sin(E); K=np.column_stack([s.c*X,s.s*X,s.c*Y,s.s*Y]); w0,m=s.w,0
    for _ in range(n):
        ci=rng.uniform(-.98,.98); u=shape(np.array([math.radians(w)]),np.array([rng.uniform(0,2*np.pi)]),np.array([ci]))[0]*a/(math.sqrt(1-ci*ci) if c['kind']=='ltte' else 1); s.w=w0+K@u; s.setnoise(s.floor); m+=largest(s,c)[0]<a
    s.w=w0; s.setnoise(s.floor); return m
def one(i): s=Star(C[i]['star']); return [date_and_shape(s,c,fl(C[i]['parallax_mas'])) for c in C]
def two(i):
    c=C[i]; s=Star(c['star']); plx=fl(c['parallax_mas']); z,r=published(s,c,plx); a,_=largest(s,c); b,_=largest(s,c,free=True); return size(c,plx),a,b,rms(s,r),rms(s,r-z),planted(s,c,plx)
def wilson(k,n,z=1.96): p=k/n; m=(p+z*z/2/n)/(1+z*z/n); h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return f'{k} of {n} ({100*p:.0f}%, 95% range {100*(m-h):.0f} to {100*(m+h):.0f}%)'
def swapped(R,limit):
    """registered rule with the claims dealt to other stars: period range of the orbit seen overlaps the claimed window, size inside the predicted range"""
    n=len(R); M=np.zeros((n,n),bool)
    for i,r in enumerate(R):
        if fl(r['gain_any_period'])<=limit: continue
        for j,c in enumerate(C):
            P,eP=fl(c['P2_d']),fl(c['P2_err']); d=max(.1*P,3*min(eP if eP==eP else 0,.3*P)); k=fl(C[i]['parallax_mas'])/fl(c['parallax_mas']); q=R[j]
            M[i,j]=P-d<=fl(r['period_high_d']) and P+d>=fl(r['period_low_d']) and .7*fl(q['predicted_low_mas'])*k<=fl(r['size_mas'])<=1.3*fl(q['predicted_high_mas'])*k
    return M
if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 4; R=rd('results.csv'); n=len(R); assert [r['star'] for r in R]==[c['star'] for c in C]; g=np.array([c['grade'] for c in C]); v=np.array([r['verdict'] for r in R]); seen=v=='seen'; off=~np.eye(n,dtype=bool)
    print('REGISTERED TEST (results.csv)'); print('  all',wilson(seen.sum(),n),dict(collections.Counter(v.tolist())))
    for x in '123': print('  grade',x,wilson(int(seen[g==x].sum()),int((g==x).sum())),'excluded',int((v[g==x]=='excluded').sum()))
    c=rd('controls.csv'); q=[fl(r['gain_in_window']) for r in c if r['has_dr4_orbit_or_curve']=='0']; limit=np.quantile(q,.99); assert all((fl(r['gain_in_window'])>limit)==(r['verdict'] in('seen','moves, wrong size')) for r in R if r['verdict'] in('seen','excluded','may hide')); print(f"  unclaimed pairs with a borrowed claim: {sum(r['passes']=='1' for r in c)} of {len(c)} pass; limit = 99% value of the {len(q)} without a DR4 orbit: {limit:.0f}")
    sw=swapped(R,limit); print(f'  claims dealt to other stars: {100*sw[off].mean():.2f}% pass (registered limit 5%)')
    rng=np.random.default_rng(1); b=[]
    for _ in range(2000): i,j=rng.integers(0,n,n),rng.integers(0,n,n); b.append(100*sw[np.ix_(i,j)][i[:,None]!=j[None]].mean())
    print('  95%% range if other stars and claims had been drawn: %.1f to %.1f%%'%tuple(np.quantile(b,(.025,.975))))
    with ProcessPoolExecutor(N) as ex: M=np.array(list(ex.map(one,range(n),chunksize=3)))
    own=np.diag(M); rank=1+np.array([(np.delete(M[i],i)>=own[i]).sum() for i in range(n)]); ok=(own>16.4)&(rank<=7); rk=np.array([[1+(M[i]>M[i,j]).sum() for j in range(n)] for i in range(n)]); P=(M>16.4)&(rk<=7)
    print('DATE-AND-SHAPE TEST (added later): own claim gains over 16.4 in log-likelihood and is among the best 7 of 141'); print('  passes',ok.sum(),'| both tests',wilson(int((ok&seen).sum()),n),'| both, by grade',[f'{(ok&seen)[g==x].sum()} of {(g==x).sum()}' for x in '123']); print(f'  claims dealt to other stars: {100*P[off].mean():.1f}% pass this test, {100*(P&sw)[off].mean():.1f}% pass both')
    print('  seen in the registered test only:',', '.join(f"{C[i]['star']} (rank {rank[i]})" for i in np.nonzero(seen&~ok)[0])); print('  in this test only:',', '.join(f"{C[i]['star']} ({v[i]})" for i in np.nonzero(ok&~seen)[0]))
    pr=[i for i in range(n) if R[i]['proven_triple']=='1']; print('  proven triples:',', '.join(f"{C[i]['star']} {v[i]}/{'yes' if ok[i] else 'no'}" for i in pr))
    I=np.nonzero(v=='excluded')[0]
    with ProcessPoolExecutor(N) as ex: Z=list(ex.map(two,I))
    print('EXCLUDED: smallest orbit of the pair that the published timing demands if the third star is dark, largest one the visits allow (mas); share = least part of the light that comes from the pair\n  star, grade | demanded | allowed here / in our first program | with other light | period +-30% and any e to 0.9 | scatter around a straight line, around the published orbit | planted orbits missed')
    for i,(a,l,f,r0,r1,m) in sorted(zip(I,Z),key=lambda x:x[1][1]/x[1][0]): L=max(l,fl(R[i]['largest_allowed_mas'])); sh=fl(R[i]['pair_light_share']); print(f"  {C[i]['star']:20s} {g[i]} | {a:.3f} | {l:.3f} / {fl(R[i]['largest_allowed_mas']):.3f} | {a*sh:.3f} {'still excluded' if a*sh>L else 'not excluded'} | {f:.3f} {'still excluded' if f<a else 'not excluded'} | {r0:.3f}, {r1:.3f} | {m} of 20")
