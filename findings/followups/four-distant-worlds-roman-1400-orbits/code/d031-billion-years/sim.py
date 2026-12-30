# usage: sim.py CASE SEED0 NCOPIES MYR SAMPLE_YR OUT [integrator] [step_yr]      CASE: D031 D031wide SY99 VP113 C34 check
import sys,json,csv,math,time,numpy as np,rebound
YR=365.25; B=json.load(open('data/bodies.json'))['bodies']
GM={'Sun':0.000295912208284+4.9125e-11+7.2434e-10+8.9970e-10+9.5495e-11,'Jupiter':2.825345825225792e-07,'Saturn':8.459705993376290e-08,'Uranus':1.292026564968240e-08,'Neptune':1.524357347885110e-08}
MT=sum(GM.values()); ob=math.radians(84381.448/3600); R=np.array([[1,0,0],[0,math.cos(ob),math.sin(ob)],[0,-math.sin(ob),math.cos(ob)]])
O={o['label']:o for o in csv.DictReader(open('data/orbits.csv'))}['D031']; ST={k:(R@np.array(v[:3]),R@np.array(v[3:])) for k,v in B.items()}
ST['D031']=(R@np.array([float(O[k]) for k in ('x_au','y_au','z_au')]),R@np.array([float(O[k]) for k in ('vx_au_d','vy_au_d','vz_au_d')]))
def base():
    s=rebound.Simulation(); s.G=1.
    for n in GM: x,v=ST[n]; s.add(m=GM[n],x=x[0],y=x[1],z=x[2],vx=v[0],vy=v[1],vz=v[2],hash=n)
    s.move_to_com(); s.N_active=5; return s
def com(s): return rebound.Particle(m=MT,x=0,y=0,z=0,vx=0,vy=0,vz=0,simulation=None) if 0 else s.com()
def el(x,v,mu=MT):  # vectorised barycentric elements
    r=np.linalg.norm(x,axis=-1); a=1/(2/r-(v*v).sum(-1)/mu); h=np.cross(x,v); H=np.linalg.norm(h,axis=-1); ev=np.cross(v,h)/mu-x/r[...,None]; e=np.linalg.norm(ev,axis=-1); i=np.arccos(h[...,2]/H); nd=np.arctan2(h[...,0],-h[...,1])
    n=np.stack([np.cos(nd),np.sin(nd),0*nd],-1); w=np.arctan2((np.cross(n,ev)*h).sum(-1)/H,(n*ev).sum(-1)); f=np.arctan2((np.cross(ev,x)*h).sum(-1)/H,(ev*x).sum(-1)); return a,e,i,nd,w,f,r
def state(s,a,e,i,nd,w,f): p=rebound.Particle(simulation=None) if 0 else None; c=s.com(); s.add(primary=rebound.Particle(m=MT,x=c.x,y=c.y,z=c.z,vx=c.vx,vy=c.vy,vz=c.vz),m=0,a=a,e=e,inc=i,Omega=nd,omega=w,f=f)
def copies(s,case,seed,n):
    k='D031' if case in('D031','D031wide','C34') else case; c=s.com(); x,v=ST[k]; sun0=np.array([c.x,c.y,c.z]); a,e,i,nd,w,f,r=[float(q) for q in el(x[None],v[None])] if 0 else [float(np.asarray(q).ravel()[0]) for q in el(x[None],v[None])]
    sa={'D031':.2,'D031wide':2.,'C34':.2,'SY99':2.,'VP113':.5,'Pluto':.001}[case]; q=a*(1-e); rng=np.random.default_rng([seed,len(case)])
    if case=='C34': q=34.; r=r-43.418+34.
    for j in range(n):
        g=rng.normal(size=6)*(0 if j==0 and seed==0 else 1); A=a+sa*g[0]; Q=q+.004*g[1]; E=1-Q/A; rr=max(Q*1.00001,r+.006*g[5]); cf=np.clip((A*(1-E*E)/rr-1)/E,-1,1); d=math.radians(.001)
        state(s,A,E,i+d*g[2],nd+d*g[3],w+d*g[4],math.copysign(math.acos(cf),f))
def XV(s):
    N=s.N; x=np.zeros((N,3)); v=np.zeros((N,3)); s.serialize_particle_data(xyz=x,vxvyvz=v); m=np.array(list(GM.values()))[:,None]; return x-(m*x[:5]).sum(0)/MT,v-(m*v[:5]).sum(0)/MT
if __name__=='__main__':
    if sys.platform=='win32': import ctypes; k=ctypes.windll.kernel32; k.GetCurrentProcess.restype=ctypes.c_void_p; k.SetPriorityClass.argtypes=(ctypes.c_void_p,ctypes.c_uint); k.SetPriorityClass(k.GetCurrentProcess(),0x4000)
    case,seed,n,myr,smp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; integ=sys.argv[7] if len(sys.argv)>7 else 'whfast'; dt=float(sys.argv[8]) if len(sys.argv)>8 else .4
    s=base()
    if case=='check':
        for k in ('D031','SY99','VP113'):
            x,v=ST[k]; a,e,i,nd,w,f,r=[float(q[0]) for q in el(x[None],v[None])]; D=180/math.pi; print(k,f'a {a:.3f} e {e:.5f} q {a*(1-e):.3f} i {i*D:.4f} node {nd*D%360:.3f} peri {w*D%360:.3f} f {f*D:.3f} r {r:.3f} period {a**1.5:.0f}')
        copies(s,'D031',0,3); x,v=XV(s); a,e,*_,r=el(x,v); print('copies a,q,r:',[(round(a[j],3),round(a[j]*(1-e[j]),4),round(r[j],4)) for j in range(5,8)]); print('nominal copy minus published state, au:',np.linalg.norm(x[5]-ST['D031'][0]))
        o=s.particles[4].orbit(primary=s.particles[0]); print('Neptune a',round(o.a,3),'period yr',round(o.P/YR,2),'Jupiter a',round(s.particles[1].orbit(primary=s.particles[0]).a,3)); print('published bary a,e,q:',O['a_bary_au'],O['e_bary'],O['q_bary_au']); sys.exit()
    copies(s,case,seed,n); assert s.N==5+n; s.integrator=integ; s.dt=dt*YR
    if integ=='whfast': s.ri_whfast.safe_mode=0
    E0=None; T=np.arange(0,myr*1e6+smp/2,smp); keep=np.zeros((len(T),n,7),'f4'); nep=np.zeros((len(T),2)); pr=np.ones(n)*9e9; t0=time.time()
    def en(): x,v=XV(s); m=np.array(list(GM.values())); K=.5*(m*(v[:5]**2).sum(1)).sum(); return K-sum(m[i]*m[j]/np.linalg.norm(x[i]-x[j]) for i in range(5) for j in range(i))
    for k,t in enumerate(T):
        s.integrate(t*YR,exact_finish_time=0); x,v=XV(s); keep[k]=np.stack(el(x[5:],v[5:]),-1); E0=E0 or en(); xs=x[4]-x[0]; aN,eN,iN,ndN,wN,fN,rN=[float(q[0]) for q in el(xs[None],(v[4]-v[0])[None],GM['Sun']+GM['Neptune'])]
        EA=2*math.atan(math.sqrt((1-eN)/(1+eN))*math.tan(fN/2)); nep[k]=(EA-eN*math.sin(EA)+wN+ndN)%(2*math.pi),aN; pr=np.minimum(pr,np.linalg.norm(x[5:]-x[4],axis=1))
        if k%max(1,len(T)//20)==0: np.savez_compressed(out,t=T[:k+1],el=keep[:k+1],nep=nep[:k+1],dE=en()/E0-1,case=case); s.save_to_file(out+'.bin',delete_file=True); print(f'{t/1e6:.2f} Myr {time.time()-t0:.0f} s dE {en()/E0-1:.1e}',flush=True)
    np.savez_compressed(out,t=T,el=keep,nep=nep,dE=en()/E0-1,case=case); print('DONE',case,time.time()-t0,'s, dE',en()/E0-1)
