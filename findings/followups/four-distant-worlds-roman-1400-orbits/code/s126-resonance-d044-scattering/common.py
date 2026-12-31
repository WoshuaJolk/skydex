import json,csv,math,numpy as np,rebound
YR=365.25; EPOCH=2461398.8; B=json.load(open('data/planets.json'))['bodies']
GM={'Sun':0.000295912208284+4.9125e-11+7.2434e-10+8.9970e-10+9.5495e-11,'Jupiter':2.825345825225792e-07,'Saturn':8.459705993376290e-08,'Uranus':1.292026564968240e-08,'Neptune':1.524357347885110e-08}
M=np.array(list(GM.values())); MT=M.sum(); ob=math.radians(84381.448/3600); R=np.array([[1,0,0],[0,math.cos(ob),math.sin(ob)],[0,-math.sin(ob),math.cos(ob)]]); D=math.pi/180
def rot(v): v=np.asarray(v,float); return np.concatenate([v[...,:3]@R.T,v[...,3:]@R.T],-1)   # ICRF -> ecliptic
PL=rot([B[n] for n in GM])
def el(s,mu=MT):
    x,v=s[...,:3],s[...,3:]; r=np.linalg.norm(x,axis=-1); a=1/(2/r-(v*v).sum(-1)/mu); h=np.cross(x,v); H=np.linalg.norm(h,axis=-1); ev=np.cross(v,h)/mu-x/r[...,None]; e=np.linalg.norm(ev,axis=-1); i=np.arccos(h[...,2]/H); nd=np.arctan2(h[...,0],-h[...,1])
    n=np.stack([np.cos(nd),np.sin(nd),0*nd],-1); w=np.arctan2((np.cross(n,ev)*h).sum(-1)/H,(n*ev).sum(-1)); f=np.arctan2((np.cross(ev,x)*h).sum(-1)/H,(ev*x).sum(-1)); return np.stack([a,e,i,nd,w,f,r],-1)
def state(a,e,i,nd,w,f):
    a,e,i,nd,w,f=np.broadcast_arrays(*[np.asarray(q,float) for q in (a,e,i,nd,w,f)]); p=a*(1-e*e); r=p/(1+e*np.cos(f)); k=np.sqrt(MT/p); c,s=np.cos,np.sin
    P=np.stack([c(nd)*c(w)-s(nd)*s(w)*c(i),s(nd)*c(w)+c(nd)*s(w)*c(i),s(w)*s(i)],-1); Q=np.stack([-c(nd)*s(w)-s(nd)*c(w)*c(i),-s(nd)*s(w)+c(nd)*c(w)*c(i),c(w)*s(i)],-1)
    return np.concatenate([(r*c(f))[...,None]*P+(r*s(f))[...,None]*Q,(-k*s(f))[...,None]*P+(k*(e+c(f)))[...,None]*Q],-1)
def sim(S,nm=1.0):   # barycentric frame moved to the five bodies' own centre, as in the D031 work
    m=M.copy(); m[4]*=nm; s=rebound.Simulation(); s.G=1.
    for k,n in enumerate(GM): s.add(m=m[k],x=PL[k,0],y=PL[k,1],z=PL[k,2],vx=PL[k,3],vy=PL[k,4],vz=PL[k,5])
    for q in np.atleast_2d(S) if len(S) else []: s.add(m=0,x=q[0],y=q[1],z=q[2],vx=q[3],vy=q[4],vz=q[5])
    s.move_to_com(); s.N_active=5; s.testparticle_type=0; return s,m
def XV(s,m):
    n=s.N; x=np.zeros((n,3)); v=np.zeros((n,3)); s.serialize_particle_data(xyz=x,vxvyvz=v); q=np.concatenate([x,v],1); return q-(m[:,None]*q[:5]).sum(0)/m.sum()
