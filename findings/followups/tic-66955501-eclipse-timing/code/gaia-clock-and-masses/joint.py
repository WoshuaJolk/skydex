"""One triple-star orbit from Gaia positions, Gaia velocities, and eclipse times (Gaia photometry, ASAS-SN, ZTF, TESS): masses and light shares.
Bright star (velocities) and eclipsing pair move around each other. No mass ratio is assumed."""
import sys
from clock import *
import orbit
from scipy.optimize import least_squares
from multiprocessing import Pool
NH={'355971237':8,'66955501':6,'83624200':6}
def timings(k):
    o=[]
    if k=='355971237':
        d=pd.read_csv('p355971237/asas-sn.csv');o.append(('ASAS-SN',d.bjd_effective.values-2457000,d.shift_min.values,np.hypot(d.sigma68_min.values,1)))
        d=pd.read_csv('p355971237/tess-events.csv');g=d.groupby(['sector','eclipse']).agg(t=('reference_bjd','median'),y=('shift_min','median')).groupby('sector').mean();o.append(('TESS',g.t.values-2457000,g.y.values,np.full(len(g),.35)))
    if k=='66955501':
        d=pd.read_csv('p66955501/season-timings.csv');d=d[d.conjunction=='both']
        for s,g in d.groupby('survey'):o.append((s,g.bjd_effective.values-2457000,g.shift_min.values,np.hypot(g.sigma68_min.values,1)))
        o.append(('TESS',np.array([2924.043,3298.454,3650.457]),np.array([-.252,21.289,-.558]),np.full(3,.5)))
    if k=='83624200':
        for s,g in pd.read_csv('p83624200/annual.csv').groupby('survey'):o.append((s,g.bjd_effective.values-2457000,g.shift_min.values,np.hypot(g.error_min.values,1)))
    return o
class Star:
    def __init__(s,k,use=('sky','rv','gaia','ground')):
        s.k=k;s.use=use;s.o=o=orb(k);s.g=orbit.reduce_epochs(list(csv.DictReader(open(f'ea/{S[k]}.csv'))));g=s.g;s.S,s.C=np.sin(g['psi']),np.cos(g['psi']);s.tb=(g['t']+7.5)*365.25+2455197.5-2457000;s.B=orbit.base(g);s.w=1/np.hypot(g['s'],float(N[S[k],'AstroSpectroSB1']['astrometric_jitter']));s.y=g['y']
        d=pd.read_csv(f'rv_{S[k]}.csv');d=d[d.rv_validity_flag.astype(str).str.lower().eq('true')&d.radial_velocity.notna()];s.tr,s.v,s.ev=d.obs_time_rv.values-1802.5,d.radial_velocity.values,d.radial_velocity_error.values;zz=(z1(s.tr+.02,o)-z1(s.tr-.02,o))/.04*a1sini(o)*60*299792.458/86400;rr=s.v-zz;rr=rr-np.median(rr);k_=abs(rr)<5*np.hypot(s.ev,1.4826*np.median(abs(rr)));s.nout=(~k_).sum();s.tr,s.v,s.ev=s.tr[k_],s.v[k_],s.ev[k_]
        s.t,s.f,s.e=phot(k);r=chi(s.t,s.f,s.e,o['Pin'],-14*z1(s.t,o),NH[k]);q=abs(r-np.median(r))<5*1.4826*np.median(abs(r));s.t,s.f,s.e=s.t[q],s.f[q],s.e[q];s.sc=1.;s.T=timings(k);s.jr=1.;s.shift=None
        u=a1sini(o)*60*299792.458/1.495979e8/np.sin(o['i']);P2=o['P'];s.x0=np.array([o['P'],o['e'],np.cos(o['w']),0,o['T'],np.cos(o['i']),o['O'],u,.8*u,.1,o['plx'],0.]);s.x0[2]=o['w'];s.x0=np.delete(s.x0,3)
        s.names='P e w T cosi O a_star a_pair beta plx dPin'.split();s.xs=np.array([5,.02,.05,8,.02,.02,.05,.1,.05,.01,1e-6]);s.lo=[o['P']*.7,0,-20,-5000,-1,-20,.01,-9,-.5,.01,-1e-4];s.hi=[o['P']*1.4,.95,20,5000,1,20,20,20,1.2,9,1e-4]
    def parts(s,p):
        P,e,w,T,ci,O,a1,a2,be,plx,dp=p;o=dict(P=P,e=e,w=w,T=T);si=np.sqrt(1-ci*ci);A=[]
        def XY(t):E=kep(2*np.pi*(t-T)/P,e);return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),E
        if 'sky' in s.use:
            X,Y,_=XY(s.tb);cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O);ap=((1-be)*a1-be*a2)*plx
            N_=(cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y;Ea=(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y
            y=s.y-ap*(s.S*Ea+s.C*N_)-plx*s.g['f'];B=np.delete(s.B,2,1);c=orbit.lsq(B,y,s.w)[0];r=(y-B@c)*s.w;s.dplx=c;A.append(('sky',r))
        if 'rv' in s.use:
            h=.02;z=(z1(s.tr+h,o)-z1(s.tr-h,o))/(2*h)*a1*si*1.495979e8/86400;W=1/np.hypot(s.ev,s.jr);r=(s.v-z);r=r-(r*W*W).sum()/(W*W).sum();A.append(('rv',r*W))
        am=a2*si*1.495979e8/299792.458/60   # minutes
        if 'gaia' in s.use:A.append(('gaia clock',chi(s.t,s.f,s.e,s.o['Pin']+dp,-am*z1(s.t,o),NH[s.k])/s.sc))
        if 'ground' in s.use:
            for n,t,y,er in s.T:
                q=y+am*z1(t,o);V=np.c_[np.ones(len(t)),(t-t.mean())/1000]/er[:,None];q=q/er;A.append((n,q-V@np.linalg.lstsq(V,q,rcond=None)[0]))
        return A
    def res(s,p):
        r=np.concatenate([a for _,a in s.parts(p)]);return r if s.shift is None else r+s.shift
    def fit(s,x=None):return least_squares(s.res,s.x0 if x is None else x,x_scale=s.xs,bounds=(s.lo,s.hi),max_nfev=60)
def derive(p):
    P,e,w,T,ci,O,a1,a2,be,plx,dp=p;M=(a1+a2)**3/(P/365.25)**2;return dict(M_star=M*a2/(a1+a2),M_pair=M*a1/(a1+a2),pair_light=be,a_au=a1+a2,a_star=a1,a_pair=a2,P=P,e=e,incl=np.degrees(np.arccos(ci)),plx=plx)
def job(a):
    k,seed,use=a;s=Star(k,use);q=s.fit();
    for _ in range(2):
        pt=dict(s.parts(q.x))
        if 'gaia clock' in pt:s.sc*=max(np.sqrt((pt['gaia clock']**2).sum()/(len(s.t)-2*NH[k]-3)),.5)
        if 'rv' in pt:
            for j in(.1,.5,1,1.5,2,3,5,8):
                s.jr=j
                if (dict(s.parts(q.x))['rv']**2).sum()<len(s.v)-3:break
        q=s.fit(q.x)
    if seed is None:return s.names,q.x,[(n,round(float((r**2).sum()),1),len(r)) for n,r in s.parts(q.x)],s.jr,s.sc
    s.shift=np.random.default_rng(seed).normal(size=len(q.fun));return derive(s.fit(q.x).x)
if __name__=='__main__':
    out={}
    with Pool(9) as pool:
        for k in S:
            n,x,pt,jr,sc=job((k,None,('sky','rv','gaia','ground')));print('=====',k,'chi2 per data set',pt,'velocity jitter',jr);print('   ',{a:round(float(b),4) for a,b in derive(x).items()})
            d=pd.DataFrame(pool.map(job,[(k,i,('sky','rv','gaia','ground')) for i in range(100)],chunksize=4));print(d.quantile([.16,.5,.84]).round(3).to_string(),flush=True);d.to_csv(f'draws_{k}.csv',index=False,float_format='%.5g')
            for u in(('sky','rv','gaia'),('sky','rv','ground')):
                x=job((k,None,u))[1];q=derive(x);print('    only',u,{a:round(float(q[a]),2) for a in('M_star','M_pair','pair_light','a_star','a_pair')},flush=True)
