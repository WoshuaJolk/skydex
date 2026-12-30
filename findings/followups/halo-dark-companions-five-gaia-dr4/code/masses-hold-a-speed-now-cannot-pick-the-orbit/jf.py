"""Joint orbit from Gaia DR4 passes (sky position) and RVS speeds, written from scratch. The companion is dark in this model.
Free: period, e, time, two angles, tilt, companion mass (giant mass fixed). Sky position, motion, parallax and mean speed are solved directly."""
import csv,sys,numpy as np
from scipy.optimize import least_squares
from orbit import reduce_epochs,kepler
csv.field_size_limit(10**9)
S={'h11':('6074860468564385664',2.9,.3,8.8),'h16':('4036779189683557376',5.3,.4,6.6)}
G4='g4.csv';GM=4*np.pi**2;KM=4.740470
def load(k):
    i=S[k][0];d=reduce_epochs(list(csv.DictReader(open(f'ea/{i}.csv'))))
    g=next(r for r in csv.DictReader(open(G4)) if r['source_id']==i);zp=-float(g['tentative_parallax_bias'] or 0) if g.get('tentative_parallax_bias') else .03
    R=[r for r in csv.DictReader(open(f'rv_{i}.csv')) if r['radial_velocity'] and r['rv_validity_flag']=='True' and r['radial_velocity_error'] and r['radial_velocity']!='nan']
    a=np.array([[2010+float(r['obs_time_rv'])/365.25-2017.5,float(r['radial_velocity']),float(r['radial_velocity_error'])] for r in R]);a=a[np.isfinite(a).all(1)]
    m=abs(a[:,1]-np.median(a[:,1]))<(60 if k!='imp' else 130);a=a[m];return dict(d,tv=a[:,0],v=a[:,1],sv=a[:,2],zp=zp,ja=0.,jv=0.)
def model(q,d,M1,beta=1.):
    lP,e,T,w,O,ci,M2=q;P=np.exp(lP);si=np.sqrt(max(1-ci*ci,1e-9));a1=(P*P*(M1+M2))**(1/3)*M2/(M1+M2)
    E=kepler(2*np.pi*((d['t']-T)/P%1),e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);c,s,C,Z=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    ra=(c*Z+s*C*ci)*X+(-s*Z+c*C*ci)*Y;de=(c*C-s*Z*ci)*X+(-s*C-c*Z*ci)*Y
    o=beta*a1*(np.sin(d['psi'])*ra+np.cos(d['psi'])*de)
    K=2*np.pi*a1*si/P/np.sqrt(1-e*e)*KM;E=kepler(2*np.pi*((d['tv']-T)/P%1),e);nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    return o,K*(np.cos(nu+w)+e*c),K
def solve(q,d,M1,beta=1.):
    o,rv,K=model(q,d,M1,beta);W=1/np.hypot(d['s'],d['ja']);S_,C_=np.sin(d['psi']),np.cos(d['psi'])
    A=np.array([S_,C_,S_*d['t'],C_*d['t'],d['f']+o]).T*W[:,None];y=(d['y']-o*d['zp'])*W
    p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p;w=1/np.hypot(d['sv'],d['jv']);g=np.sum(w*w*(d['v']-rv))/np.sum(w*w);return r1,(d['v']-rv-g)*w,p,g,K
LO=[np.log(.02),0,-np.inf,-np.inf,-np.inf,-.9999,.02];HI=[np.log(60),.97,np.inf,np.inf,np.inf,.9999,30]
def fit(d,M1,starts,M2=None,nf=120,beta=1.):
    b=None
    for q0 in starts:
        q0=np.array(q0,float)
        if M2 is None:f=lambda q:np.r_[solve(q,d,M1,beta)[:2]];x0,l,h=q0,LO,HI
        else:f=lambda q:np.r_[solve(np.r_[q,M2],d,M1,beta)[:2]];x0,l,h=q0[:6],LO[:6],HI[:6]
        x0=np.clip(x0,np.array(l)+1e-6,np.array(h)-1e-6)
        r=least_squares(f,x0,bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1][:len(x0)],max_nfev=nf)
        if b is None or r.cost<b[0]/2:b=(2*r.cost,np.r_[r.x,[] if M2 is None else [M2]])
    return b
def grid(k,rng):
    P0=S[k][3];return [[np.log(P0*f),e,T*P0,w,O,ci,1.5] for f in(.8,1,1.3) for e,T,w,O,ci in zip(rng.uniform(.1,.8,14),rng.uniform(-.5,.5,14),rng.uniform(0,6.28,14),rng.uniform(0,6.28,14),rng.uniform(-.8,.8,14))]
def noise(d,q,M1):
    # extra noise that brings each data set to chi2 = its share of the degrees of freedom
    for _ in range(3):
        d['ja']=d['jv']=0. if _==0 else d['ja']
        for key,i,n in(('ja',0,len(d['y'])-9),('jv',1,len(d['v'])-4)):
            for j in np.r_[0,np.geomspace(.003,3,200)]:
                d[key]=j
                if np.sum(solve(q,d,M1)[i]**2)<=n:break
        q=fit(d,M1,[q])[1]
    return q
def run(k):
    d=load(k);M1,sM=S[k][1:3];c,q=fit(d,M1,grid(k,np.random.default_rng(1)),nf=60);q=noise(d,q,M1);b=fit(d,M1,[q]);q=b[1];r1,r2,p,g,K=solve(q,d,M1);P=np.exp(q[0])
    o=f"{k} passes {len(r1)} speeds {len(r2)} extra noise {d['ja']:.3f} mas {d['jv']:.2f} km/s zp {d['zp']:.3f} | chi2 {b[0]:.1f} P {P:.2f} yr e {q[1]:.3f} tilt {np.degrees(np.arccos(abs(q[5]))):.1f} K {K:.2f} parallax {p[4]:.3f} M2 {q[6]:.3f} at giant {M1}"
    ch=[]
    for M in(.6,.9,1.2,1.38,1.6,2.0,2.5):
        x=fit(d,M1,[q,np.r_[q[0]+.2,q[1:]],np.r_[q[0]-.2,q[1:]]],M2=M);ch.append('%.2f:%+.1f'%(M,x[0]-b[0]))
    o+='\n   chi2 cost of a lighter companion '+' '.join(ch)+f"  P at 1.38: "+'%.1f'%np.exp(fit(d,M1,[q],M2=1.38)[1][0])
    bb=min(((fit(d,M1,[q],beta=b_)[0]-b[0],b_) for b_ in(.8,.85,.9,.95,1.05,1.1,1.15)));o+=f'\n   best light-free ratio near {bb[1]} ({bb[0]:+.1f})';return o
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(6) as p:
        for o in p.imap(run,sys.argv[1:] or list(S)):print(o,flush=True)
