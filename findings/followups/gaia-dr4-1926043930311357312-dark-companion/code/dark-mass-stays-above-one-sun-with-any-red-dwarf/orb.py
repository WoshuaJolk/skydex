# orbit from the Gaia visits alone: size of the light's orbit (mas), period, shape, and parallax. run: orb.py seed steps
import sys,numpy as np,red
SEED,N=int(sys.argv[1]),int(sys.argv[2]); R=np.random.default_rng(SEED); d=red.load()[0]; S,C=np.sin(d['psi']),np.cos(d['psi']); X=np.c_[S,C,d['f'],S*d['t'],C*d['t']]; y,s,t=d['y'],d['s'],d['t']
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=M+.85*e*np.sign(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
# ln P(yr), ln a(mas), e, cos i, w, node, phase, ln noise
LO=np.array([np.log(1),np.log(.3),0,-1,-9,-9,-9,np.log(.01)]); HI=np.array([np.log(60),np.log(60),.95,1,9,9,9,np.log(2)])
def solve(q):
    P,a,e=np.exp(q[:,:1]),np.exp(q[:,1:2]),np.clip(q[:,2:3],0,.95); ci=np.clip(q[:,3:4],-1,1); w,W=q[:,4:5],q[:,5:6]; E=kep(2*np.pi*t/P-q[:,6:7],e); x,z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); u=x*np.cos(w)-z*np.sin(w); v=(x*np.sin(w)+z*np.cos(w))*ci
    r=y-a*(S*(u*np.sin(W)+v*np.cos(W))+C*(u*np.cos(W)-v*np.sin(W))); s2=s**2+np.exp(2*q[:,7:8]); A=np.einsum('ij,ki,il->kjl',X,1/s2,X); b=np.einsum('ij,ki,ki->kj',X,1/s2,r); m=np.linalg.solve(A,b[...,None])[...,0]; c=(r*r/s2).sum(1)-(b*m).sum(1); return -.5*c-.5*np.log(s2).sum(1)-.5*np.linalg.slogdet(A)[1],m,A
def f(q): return np.where(((q>=LO)&(q<=HI)).all(1),solve(q)[0],-1e30)
if __name__=='__main__':
    n=80; q=R.uniform(LO,HI,(6000,8)); q[:,4:7]=R.uniform(-3.14,3.14,(6000,3)); q[:,7]=np.log(.3); l=f(q); j=np.argsort(-l)[:800]; q,l=q[j],l[j]
    for g in range(300):
        z=q+R.normal(0,1,q.shape)*np.array([.2,.2,.1,.1,.3,.3,.3,.2])*R.choice([.02,.1,.5],(len(q),1)); z[:,4:7]=(z[:,4:7]+np.pi)%(2*np.pi)-np.pi; lz=f(z); u=lz>l; q[u],l[u]=z[u],lz[u]
        if g%60==59: j=np.argsort(-l)[:len(l)//2]; q,l=np.r_[q[j],q[j]],np.r_[l[j],l[j]]
    j=np.argsort(-l)[:n]; q,l=q[j]+R.normal(0,1e-3,(n,8)),l[j]; l=f(q); out=[]
    for it in range(N):
        a=R.integers(0,n,n); b=(a+R.integers(1,n,n))%n; g=1. if it%10==0 else 2.38/4*R.choice([.3,.6,1.],(n,1)); dq=q[a]-q[b]; dq[:,4:7]=(dq[:,4:7]+np.pi)%(2*np.pi)-np.pi; p=q+g*dq+R.normal(0,1e-4,(n,8)); p[:,4:7]=(p[:,4:7]+np.pi)%(2*np.pi)-np.pi; lp=f(p); z=np.log(R.random(n))<lp-l; q[z],l[z]=p[z],lp[z]
        if it>N//2 and it%20==0: _,m,A=solve(q); pl=m[:,2]+R.normal(size=n)*np.sqrt(np.linalg.inv(A)[:,2,2]); out.append(np.c_[q,l,pl])
    o=np.concatenate(out); np.save(f'orb{SEED}.npy',o); h=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),3).tolist(); print(SEED,'P d',h(np.exp(o[:,0])*365.25),'a0',h(np.exp(o[:,1])),'e',h(o[:,2]),'i',h(np.degrees(np.arccos(o[:,3]))),'plx',h(o[:,9]),'noise',h(np.exp(o[:,7])),'max %.1f'%o[:,8].max())
