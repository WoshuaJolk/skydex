"""How long has 2022 LQ7 been a quasi-satellite, with the four inner planets as bodies of their own? Writes inner_planets.json.
Three orbits: this page's, and Owen Colegrove's longer ones, with and without the light of May 2021. About ten minutes on four cores."""
import json,os,sys,numpy as np
from multiprocessing import Pool
import qs_screen as S, analyze as A
from jplephem.spk import SPK
rb=S.rebound
F=os.path.join(A.H,'..','..','followups','2022-lq7-jupiter-quasi-satellite','code','older-sightings')
def vecs(els):
    s=rb.Simulation(); s.G=S.k**2; s.add(m=1.)
    for a,e,i,O,w,M in els: s.add(primary=s.particles[0].copy(),m=0,a=a,e=e,inc=i,Omega=O,omega=w,M=M)
    return [((p.x,p.y,p.z),(p.vx,p.vy,p.vz)) for p in s.particles[1:]]
def full(ep):
    s=rb.Simulation(); s.G=S.k**2
    for b in [10]+list(range(1,9)):
        r,v=S.state(b,ep); s.add(m=1 if b==10 else 1/S.IM[b-1],x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=9; return s,5
def add_true(s,rv):
    q=s.particles[0]; r,v=rv; s.add(m=0,x=q.x+r[0],y=q.y+r[1],z=q.z+r[2],vx=q.vx+v[0],vy=q.vy+v[1],vz=q.vz+v[2])
def half(a):
    orb,lo,hi,sg=a; S.K=SPK.open(S.naif_de440.de440)
    if orb=='page': ep,els=A.clones(A.orbit('2022 LQ7'),200); RV=vecs(els)
    else:
        Z=json.load(open(os.path.join(F,orb))); ep=Z['epoch_jd_tdb']; r0,v0=S.state(10,ep)
        X=np.array(Z['state_au_au_per_day'])+np.vstack([np.zeros(6),np.random.default_rng(5).standard_normal((199,6))@np.array(Z['error_steps'])])
        RV=[(S.Rx@y[:3]-r0,S.Rx@y[3:]-v0) for y in X]
    s,ip=full(ep); na=s.N
    for rv in RV[lo:hi]: add_true(s,rv)
    s.move_to_com(); s.testparticle_type=0; s.integrator='whfast'; s.integrator.coordinates='democraticheliocentric'
    s.dt=sg*4; T=np.arange(0,10000+1e-6,1)*365.25*sg
    X=np.empty((hi-lo,len(T)),np.float32); P=np.empty((s.N,3)); V=np.empty((s.N,3))
    for q,t in enumerate(T):
        s.integrate(t,exact_finish_time=0); s.serialize_particle_data(xyz=P,vxvyvz=V); l,_=S.meanlon(P[1:]-P[0],V[1:]-V[0]); X[:,q]=(l[na-1:]-l[ip-1])%360
    return a,X
if __name__=='__main__':
    out={}
    for orb in ('page','orbit.json','orbit-without-2021.json'):
        J=[(orb,i,i+50,sg) for i in range(0,200,50) for sg in (1,-1)]
        with Pool(4) as p: R=dict(p.map(half,J,chunksize=1))
        Q=[]
        for i in range(0,200,50):
            u=np.concatenate([R[(orb,i,i+50,-1)][:,:0:-1],R[(orb,i,i+50,1)]],1).astype(float); Q+=[S.classify(S.smooth(x,10000,24),10000,1) for x in u]
        Q=[q for q in Q if q]; g=lambda k:[round(float(z)) for z in np.percentile([q[k] for q in Q],[0,5,50,95,100])]
        out[orb]=dict(copies=200,quasi_now=len(Q),years_back_min_5_50_95_max=g('back'),years_ahead_min_5_50_95_max=g('ahead')); print(orb,out[orb],flush=True)
    json.dump(out,open(os.path.join(A.H,'inner_planets.json'),'w'),indent=1)
