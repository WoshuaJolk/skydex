# Gaia DR4 (+ 1991 Hipparcos position) orbit posterior. run: post.py g|h seed -> post_<g|h><seed>.npy
import csv,sys,json,numpy as np, orbit as O
MS=1.36; MJ=9.5458e-4; HP=sys.argv[1]; SEED=int(sys.argv[2]); R=np.random.default_rng(SEED)
import red
d=red.load()[0]; S,C=np.sin(d['psi']),np.cos(d['psi'])
ra0,de0=[float(next(csv.DictReader(open('epoch.csv')))[k]) for k in('ra0','dec0')]
X=np.c_[S,C,d['f'],S*d['t'],C*d['t']]; y=d['y']; s=d['s']; t=d['t']
if HP=='h': # position in 1991.25, entry's local frame offset (+1.106,+0.854) removed, errors .70/.60 added
    TH=1991.25-2017.5; dx=(290.74549533-ra0)*3.6e6*np.cos(np.radians(de0))-1.106; dy=(-54.53784903-de0)*3.6e6-.854
    # curvature of the sky over 26 yr is below 0.01 mas here
    X=np.r_[X,[[1,0,0,TH,0],[0,1,0,0,TH]]]; y=np.r_[y,dx,dy]; s=np.r_[s,np.hypot(.53,.70),np.hypot(.47,.60)]; S=np.r_[S,1,0]; C=np.r_[C,0,1]; t=np.r_[t,TH,TH]
G=np.arange(len(y))<len(d['y'])
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=M+.85*e*np.sign(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
LO=np.array([np.log(.82),np.log(.05),0,-1,-9,-9,-9,np.log(.005)]); HI=np.array([np.log(137),np.log(80),.95,1,9,9,9,np.log(1.)])
def lp(q): # lnP lnm e cosi w W phase lnjit
    ok=((q>=LO)&(q<=HI)).all(1); P,m,e=np.exp(q[:,0:1]),np.exp(q[:,1:2])*MJ,np.clip(q[:,2:3],0,.95); ci=np.clip(q[:,3:4],-1,1); w,Wn=q[:,4:5],q[:,5:6]
    E=kep(2*np.pi*(t/P)-q[:,6:7],e); x,z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); a=(P*P*(MS+m))**(1/3)*m/(MS+m)*20.86
    u=x*np.cos(w)-z*np.sin(w); v=(x*np.sin(w)+z*np.cos(w))*ci; east=u*np.sin(Wn)+v*np.cos(Wn); north=u*np.cos(Wn)-v*np.sin(Wn)
    r=y-a*(S*east+C*north); s2=s**2+np.where(G,np.exp(2*q[:,7:8]),0); A=np.einsum('ij,ki,il->kjl',X,1/s2,X); b=np.einsum('ij,ki,ki->kj',X,1/s2,r)
    c=(r*r/s2).sum(1)-(b*np.linalg.solve(A,b[...,None])[...,0]).sum(1)
    l=-.5*c-.5*np.log(s2).sum(1)-.5*np.linalg.slogdet(A)[1]; return np.where(ok,l,-1e30)
if __name__=='__main__':
    n=96; q=R.uniform(LO,HI,(4000,8)); q[:,4:7]=R.uniform(-3.14,3.14,(4000,3)); q[:,1]=R.uniform(np.log(.5),np.log(20),4000); q[:,0]=R.uniform(np.log(2),np.log(40),4000); q[:,7]=np.log(.05)
    l=lp(q); k=np.argsort(-l)[:n]; q,l=q[k],l[k]; out=[]; N=int(sys.argv[3]); acc=0
    for it in range(N):
        a=R.integers(0,n,n); b=(a+R.integers(1,n,n))%n; g=1. if it%10==0 else 2.38/np.sqrt(16)*R.choice([.3,.6,1.],(n,1))
        dq=q[a]-q[b]; dq[:,4:7]=(dq[:,4:7]+np.pi)%(2*np.pi)-np.pi; p=q+g*dq+R.normal(0,1e-3,(n,8)); u=R.random(n)
        f=u<.04; p[f,4]+=np.pi; p[f,5]+=np.pi   # node flip
        f=(u>.04)&(u<.08); p[f,4]+=np.pi; p[f,6]+=np.pi
        p[:,4:7]=(p[:,4:7]+np.pi)%(2*np.pi)-np.pi; lq=lp(p); y_=np.log(R.random(n))<lq-l; q[y_],l[y_]=p[y_],lq[y_]; acc+=y_.mean()
        if it>N//4 and it%60==0: out.append(np.c_[q,l].copy())
    o=np.concatenate(out); np.save(f'post_{HP}{SEED}.npy',o); f=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),2).tolist()
    print(HP,SEED,'n',len(d['y']),'acc',round(acc/N,3),'P',f(np.exp(o[:,0])),'m',f(np.exp(o[:,1])),'e',f(o[:,2]),'i',f(np.degrees(np.arccos(o[:,3]))),'jit',f(np.exp(o[:,7])),'lp',f(o[:,8]))
