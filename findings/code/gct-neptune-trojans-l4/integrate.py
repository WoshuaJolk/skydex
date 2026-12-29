"""lungo.py IN.json ID MYR OUT : Sun + 4 giants + the orbits of one Neptune Trojan (barycentric ecliptic states, au and yr), WHFast 0.4 yr. Per Myr and orbit: min, mean, max of lambda - lambda_Neptune (deg), mean and max e, min and max i. An orbit is lost when the angle leaves 0-180 in a block. Samples every 1000 yr."""
import sys,json,numpy as np,rebound,time
D=json.load(open(sys.argv[1]));D=D.get(sys.argv[2],D);N=int(float(sys.argv[3]));w=time.time();s=rebound.Simulation();s.units=('yr','AU','Msun');s.G=4*np.pi**2;s.integrator='whfast';s.dt=.4
for m,r,v in D['P']:s.add(m=m,x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
for r,v in D['T']:s.add(m=0,x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
n=len(D['T']);s.N_active=5;s.testparticle_type=0;s.move_to_com();e0=s.energy();R=np.full((N,n,7),np.nan,np.float32);lost=np.full(n,np.nan);t=0.
for b in range(N):
    X=np.empty((1000,n,3))
    for k in range(1000):
        t+=1000.;s.integrate(t,exact_finish_time=0);S=s.particles[0];l=s.particles[4].orbit(primary=S).l
        for j in range(n):
            if lost[j]==lost[j]:X[k,j]=np.nan;continue
            o=s.particles[5+j].orbit(primary=S);X[k,j]=((np.degrees(o.l-l)+180)%360-180,o.e,np.degrees(o.inc))
    p,e,i=X[...,0],X[...,1],X[...,2];ok=np.isnan(lost);bad=ok&((p.min(0)<=0)|(p.max(0)>=180));lost[bad]=b;R[b]=np.stack([p.min(0),p.mean(0),p.max(0),e.mean(0),e.max(0),i.min(0),i.max(0)],1)
    if b%20==0 or b==N-1:np.savez_compressed(sys.argv[4],R=R[:b+1],lost=lost);print(sys.argv[2],b+1,'Myr, still at L4',int(np.isnan(lost).sum()),'of',n,'dE %.0e'%abs(s.energy()/e0-1),round(time.time()-w),'s',flush=True)
    if np.isfinite(lost).all():break
# GCT0741 was run with s.integrator.safe_mode=0 (same scheme, fewer synchronisations; same result over the first 10 Myr to 0.0001 deg).
