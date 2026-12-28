# independent check: fly random orbits inside the strike window with ASSIST/REBOUND (different integrator and code), full path from the fitted epoch
import sys,time,warnings; warnings.filterwarnings('ignore')
from deep import *
import rebound,assist,naif_de440
def indep(des,T,seed,lim,narrow=2.5,b=4):
    o=Obj(load()[des]); o.split(max(T,o.t0+400)); keep=[k for k in range(o.res.shape[1]) if np.abs(o.res[:,k]).max()>0]; o.B=np.c_[o.dir,o.res[:,keep]]; rng=np.random.default_rng(100+seed)
    z=np.linspace(-4.5,4.5,400); s,A=o.states(z); r=run(s,o.t0,A,tstart=T-32,t1=T+32,nth=1); q=None; best=None
    for g in sorted(segments(r,z,b,1e-8),key=lambda g:g[1])[:6]:
        q=home(o,b,g)
        if q and (best is None or q['d0']<best['d0']): best=q
    q=best; K=o.B.shape[1]; R=reff(b,q['v']); hw=narrow*R/q['s1']; Q=np.linalg.qr(np.c_[q['e'],np.eye(K)])[0][:,:K]; Q[:,0]=q['e']; eph=assist.Ephem(naif_de440.de440); t0=time.time(); n=h=0; W=0; mine=0
    while time.time()-t0<lim:
        a=rng.uniform(-hw,hw); y=np.r_[q['c']+a,rng.standard_normal(K-1)]; s,A=par2state(o,o.x0+(Q@y)[None]@o.B.T)
        m=run(s,o.t0,A,tstart=q['t']-5,t1=q['t']+5,nth=1,thr=1e6); m=m[m['body']==b]; mm=m['dmin'].min() if len(m) else 9e9
        sim=rebound.Simulation(); ex=assist.Extras(sim,eph); ex.forces=['SUN','PLANETS','EARTH_HARMONICS','SUN_HARMONICS','GR_EIH']+(['NON_GRAVITATIONAL'] if A.any() else []); sim.t=o.t0-eph.jd_ref; p=s[0]/AU; sim.add(x=p[0],y=p[1],z=p[2],vx=p[3],vy=p[4],vz=p[5]); 
        if A.any(): pp=A[0]/AU*1.0; pp=np.array(A[0],float); ex.particle_params=pp
        TT=q['t']-2-eph.jd_ref; sim.integrate(TT); f=np.r_[sim.particles[0].xyz,sim.particles[0].vxyz]*AU
        d=9e9; tt=q['t']-2; # finish with fine REBOUND steps, watching the distance to the Moon
        while tt<q['t']+2:
            x=np.array(sim.particles[0].xyz)*AU-body(b,sim.t+eph.jd_ref)[:3]; v=np.array(sim.particles[0].vxyz)*AU-body(b,sim.t+eph.jd_ref)[3:]; D=np.linalg.norm(x); d=min(d,D); rv=x@v
            if D<RAD[b] or (rv>0 and D<5e5): break
            sp=np.linalg.norm(v); st=max(min(.02,.15*D/sp),20/sp); sim.integrate(sim.t+st); tt=sim.t+eph.jd_ref
        if D>=RAD[b] and rv>0:   # refine the minimum by straight-line step back
            u=-(x@v)/(v@v); d=min(d,np.linalg.norm(x+u*v))
        n+=1; hit=d<RAD[b]; h+=hit; W+=phi(q['c']+a)*2*hw*hit; mine+=(mm<RAD[b])
    return dict(n=n,hits=int(h),P=W/n,mine=int(mine),d0=float(q['d0']),t=q['t'])
if __name__=='__main__':
    des,T,seed,lim=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); x=indep(des,T,seed,lim); print(des,cal(x['t']),'paths %d ASSIST hits %d mine %d P %.2e line miss %.0f km'%(x['n'],x['hits'],x['mine'],x['P'],x['d0']))
