# sim.py SET LO HI MYR SAMPLE_YR OUT [integrator mercurius] [step_yr .4] [neptune mass factor 1]
import sys,time; sys.path.insert(0,'.'); from common import *
st,lo,hi,myr,smp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),sys.argv[6]; integ=(sys.argv+['mercurius']*9)[7] if len(sys.argv)>7 else 'mercurius'; dt=float(sys.argv[8]) if len(sys.argv)>8 else .4; nm=float(sys.argv[9]) if len(sys.argv)>9 else 1.
S=np.load('data/starts.npz')[st][lo:hi]; s,m=sim(S,nm); s.integrator=integ; s.dt=dt*YR; T=np.arange(0,myr*1e6+smp/2,smp); keep=np.zeros((len(T),len(S),7),'f4'); nep=np.zeros((len(T),2)); dE=np.zeros(len(T)); tt=np.zeros(len(T)); t0=time.time()
def en(q): K=.5*(m*(q[:5,3:]**2).sum(1)).sum(); return K-sum(m[i]*m[j]/np.linalg.norm(q[i,:3]-q[j,:3]) for i in range(5) for j in range(i))
for n,t in enumerate(T):
    s.integrate(t*YR,exact_finish_time=int(integ=='ias15')); s.synchronize(); q=XV(s,m); tt[n]=s.t/YR; keep[n]=el(q[5:],m.sum()); E=en(q); E0=E if n==0 else E0; dE[n]=E/E0-1
    aN,eN,iN,ndN,wN,fN,rN=el(q[4]-q[0],m[0]+m[4]); EA=2*math.atan(math.sqrt((1-eN)/(1+eN))*math.tan(fN/2)); nep[n]=(EA-eN*math.sin(EA)+wN+ndN)%(2*math.pi),aN
    if n%max(1,len(T)//10)==0: print(f'{t/1e6:.2f} Myr {time.time()-t0:.0f} s dE {dE[n]:.1e}',flush=True)
np.savez_compressed(out,t=tt,el=keep,nep=nep,dE=dE,set=st,lo=lo,integ=integ,dt=dt,nm=nm); print('DONE',st,lo,hi,round(time.time()-t0),'s')
