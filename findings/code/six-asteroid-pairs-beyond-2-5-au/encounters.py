
"""Slow close encounters of orbit clones. python3 encounters.py WORKDIR YEARS (default 60000), about 5 minutes per direction."""
import sys,os,csv,json,time,urllib.parse,urllib.request
import numpy as np,rebound,orbits as ap
CA=sys.argv[1] if len(sys.argv)>1 else '.';YRS=float(sys.argv[2]) if len(sys.argv)>2 else 6e4
PA=[(r['asteroid'],r['partner']) for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pairs-6.csv')))]
NC=30;r=np.random.default_rng(29);YR=365.25
def pl(n,jd):
    p,v=ap.spkf[0,n].compute_and_differentiate(jd);return ap.RE@p/ap.AU,ap.RE@v/ap.AU
def body(s):
    f=CA+'/'+s.replace(' ','_')+'.json'
    if not os.path.exists(f):open(f,'wb').write(urllib.request.urlopen('https://ssd-api.jpl.nasa.gov/sbdb.api?'+urllib.parse.urlencode({'sstr':s,'cov':'mat','full-prec':1,'phys-par':1}),timeout=60).read())
    q=json.load(open(f));c=q['orbit']['covariance'];ep=float(c['epoch']);H=float([x['value'] for x in q['phys_par'] if x['name']=='H'][0])
    e0=np.array([float(x['value']) for x in c['elements']]) ;lab=[x['name'] for x in c['elements']]
    o=[lab.index(k) for k in('e','q','tp')]+[lab.index([k for k in lab if k in('node','om')][0]),lab.index([k for k in lab if k in('peri','w')][0]),lab.index('i')]
    e0=e0[o];C=np.array(c['data'],float);D=np.vstack([e0,r.multivariate_normal(e0,C,NC-1,method='eigh')])
    a=D[:,1]/(1-D[:,0]);M=np.sqrt(ap.GMS/a**3)*(ep-D[:,2]);X,V=ap.kepstate(D[:,0],a,np.deg2rad(D[:,5]),np.deg2rad(D[:,3]),np.deg2rad(D[:,4]),M)
    s=rebound.Simulation();s.G=ap.GMS;x0,v0=pl(10,ep);s.add(m=1,x=x0[0],y=x0[1],z=x0[2],vx=v0[0],vy=v0[1],vz=v0[2])
    for n in range(1,9):
        x,v=pl(n,ep);s.add(m=1/ap.INV[n],x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=9
    for x,v in zip(X+x0,V+v0):s.add(x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2])
    s.integrator='ias15';s.integrate(ap.JD-ep);XX=np.zeros((s.N,3));VV=np.zeros((s.N,3));s.serialize_particle_data(xyz=XX,vxvyvz=VV)
    return XX[9:]-XX[0],VV[9:]-VV[0],1.329e6/np.sqrt(.15)*10**(-H/5),a[0]
S=[body(x) for p in PA for x in p];X=np.vstack([s[0] for s in S]);V=np.vstack([s[1] for s in S]);dia=np.array([s[2] for s in S]);a0=np.array([s[3] for s in S])
yk=np.concatenate([np.r_[0,r.uniform(-1,1,NC-1)]*2.5e-4/(d/1000) for d in dia])/1e6/YR   # au/day

for sg in(-1,1):
    s=rebound.Simulation();s.G=ap.GMS;x0,v0=ap.planet(10);s.add(m=1+1/ap.INV[1],x=x0[0],y=x0[1],z=x0[2],vx=v0[0],vy=v0[1],vz=v0[2])
    for n in range(2,9):
        x,v=ap.planet(n);s.add(m=1/ap.INV[n],x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=8;s.integrator='whfast';p0=s.particles[0]
    for x,v in zip(X+np.array(p0.xyz),V+np.array(p0.vxyz)):s.add(x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2])
    s.move_to_com();dt=12.;s.dt=sg*dt;P=len(PA);nP=len(PA)
    R=dia[::2]/2;RH=a0[::2]*R*1.12e-9;ve=R*1.06e-3;RHkm=RH*ap.AU;
    SH=np.arange(0,NC,3);ii=np.arange(NC);k1=np.concatenate([8+(2*q)*NC+ii for q in range(P) for h in SH]);k2=np.concatenate([8+(2*q+1)*NC+(ii+h)%NC for q in range(P) for h in SH]);pq=np.repeat(np.arange(P),NC*len(SH))
    best=np.full(len(k1),np.inf);bt=np.zeros(len(k1));bv=np.zeros(len(k1));bd=np.zeros(len(k1));N=s.N;XX=np.zeros((N,3));VV=np.zeros((N,3));n=int(YRS*YR/dt/2);t0=time.time();KM=ap.AU;MS=ap.AU*1000/86400;ev=[]
    for j in range(n):
        s.steps(2);s.synchronize();s.serialize_particle_data(xyz=XX,vxvyvz=VV)
        dx=XX[k1]-XX[k2];
        c=np.where(np.abs(dx).max(1)<3e-3)[0]
        if len(c):
            x=dx[c];v=VV[k1[c]]-VV[k2[c]];t=np.clip(-(x*v).sum(1)/((v*v).sum(1)+1e-30),-12,12);D=np.sqrt(((x+v*t[:,None])**2).sum(1))*KM/RHkm[pq[c]];vv=np.sqrt((v*v).sum(1))*MS/ve[pq[c]]
            sc=np.maximum(D/10,vv/4);b=sc<best[c];w=c[b];best[w]=sc[b];bt[w]=s.t/YR;bd[w]=D[b];bv[w]=vv[b]
        if j%80==0:
            rr=(VV[8:]-VV[0]);xh=XX[8:]-XX[0];f=(yk*80*2*dt*sg)*(ap.GMS/((rr*rr).sum(1)))/(2*np.repeat(a0,NC)**2)
            ps=s.particles
            VV[8:]+=rr*f[:,None];s.set_serialized_particle_data(xyz=XX,vxvyvz=VV)
    for q in range(P):
        m=(pq==q);ok=best[m]<1;t=np.abs(bt[m][ok])/1000;print('past  ' if sg<0 else 'future',PA[q],int(ok.sum()),'of',int(m.sum()),('median %.1f, 95%% %.1f to %.1f kyr'%(np.median(t),*np.percentile(t,[2.5,97.5]))) if ok.any() else '',flush=True)
