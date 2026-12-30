# joint posterior of BD-12 3458: Gaia epochs + Hipparcos-Gaia motion + speeds. run: post.py tag speeds(entry|dace) Pmax_yr emax seed steps [plant seed-of-planet]
import csv,sys,numpy as np, red
M1=.63; MJ=9.5458e-4; TAG,SP,PM,EM,SEED,N=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); R=np.random.default_rng(SEED)
d=red.load()[0]; S,C=np.sin(d['psi']),np.cos(d['psi']); ng=len(S); PLX=33.11
rv=[r for r in csv.DictReader(open('speeds.csv')) if r['set'].startswith(SP)]; I=np.array([r['set'] for r in rv]); ins=sorted(set(I)); tr=np.array([(float(r['bjd'])-2457936.875)/365.25 for r in rv]); v=np.array([float(r['rv_ms']) for r in rv]); ev=np.array([float(r['err_ms']) for r in rv]); nr=len(v)
# HGCA (Brandt 2021): mean motion between 1991.1/1991.4 and 2015.9/2015.6
HG=np.array([-285.697,-69.050]); EHG=np.array([.074,.051]); TH=np.array([1991.1,1991.4])-2017.5; TG=np.array([2015.9,2015.6])-2017.5; DT=TG-TH
k=len(ins); X=np.zeros((ng+2+nr,5+k)); X[:ng,:5]=np.c_[S,C,d['f'],S*d['t'],C*d['t']]; X[ng,3]=1; X[ng+1,4]=1
for j,i in enumerate(ins): X[ng+2:,5+j]=(I==i)
y=np.r_[d['y'],HG,v]; s=np.r_[d['s'],EHG,ev]; isg=np.arange(len(y))<ng; isr=np.arange(len(y))>=ng+2
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=M+.85*e*np.sign(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
T=np.r_[d['t'],TG,TH,tr]
def model(q):
    P,m,e=np.exp(q[:,0:1]),np.exp(q[:,1:2])*MJ,np.clip(q[:,2:3],0,.97); ci=np.clip(q[:,3:4],-1,1); w,Wn=q[:,4:5],q[:,5:6]
    E=kep(2*np.pi*(T/P)-q[:,6:7],e); x,z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); a=(P*P*(M1+m))**(1/3)*m/(M1+m)
    u=x*np.cos(w)-z*np.sin(w); V=x*np.sin(w)+z*np.cos(w); east=PLX*a*(u*np.sin(Wn)+V*ci*np.cos(Wn)); north=PLX*a*(u*np.cos(Wn)-V*ci*np.sin(Wn))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); K=2*np.pi*a*np.sqrt(1-ci**2)/P/np.sqrt(1-e*e)*4740.47; vr=K*(np.cos(nu+w)+e*np.cos(w))
    h=ng; return np.c_[S*east[:,:ng]+C*north[:,:ng],(east[:,h:h+1]-east[:,h+2:h+3])/DT[0],(north[:,h+1:h+2]-north[:,h+3:h+4])/DT[1],vr[:,ng+4:]]
LO=np.array([np.log(10),np.log(.3),0,-1,-9,-9,-9,np.log(.005),np.log(.5)]); HI=np.array([np.log(PM),np.log(700),EM,1,9,9,9,np.log(1.),np.log(30)])
def lp(q,y=y,null=False):
    ok=((q>=LO)&(q<=HI)).all(1); r=y-(0 if null else model(q)); r=np.broadcast_to(r,(len(q),len(y))); s2=s**2+np.where(isg,np.exp(2*q[:,7:8]),0)+np.where(isr,np.exp(2*q[:,8:9]),0)
    A=np.einsum('ij,ki,il->kjl',X,1/s2,X); b=np.einsum('ij,ki,ki->kj',X,1/s2,r); c=(r*r/s2).sum(1)-(b*np.linalg.solve(A,b[...,None])[...,0]).sum(1)
    return np.where(ok,-.5*c-.5*np.log(s2).sum(1)-.5*np.linalg.slogdet(A)[1],-1e30)
def sample(y,N,n=120):
    f=lambda q:lp(q,y); q=R.uniform(LO,HI,(12000,9)); q[:,4:7]=R.uniform(-3.14,3.14,(12000,3)); q[:,7]=np.log(.05); q[:,8]=np.log(4); 
    l=f(q)
    # start from many separate hill climbs so that no period range is favoured
    j=R.permutation(12000)[:2400]; q,l=q[j],l[j]
    for g in range(60):
        z=q+R.normal(0,1,q.shape)*np.array([.3,.3,.1,.15,.4,.4,.4,.1,.1])*R.choice([.1,.4,1],(len(q),1)); z[:,4:7]=(z[:,4:7]+np.pi)%(2*np.pi)-np.pi; lz=f(z); u=lz>l; q[u],l[u]=z[u],lz[u]
    j=np.argsort(-l)[:n]; q,l=q[j],l[j]; out=[]
    for it in range(N):
        a=R.integers(0,n,n); b=(a+R.integers(1,n,n))%n; g=1. if it%10==0 else 2.38/np.sqrt(18)*R.choice([.3,.6,1.],(n,1)); dq=q[a]-q[b]; dq[:,4:7]=(dq[:,4:7]+np.pi)%(2*np.pi)-np.pi; p=q+g*dq+R.normal(0,1e-3,(n,9)); u=R.random(n)
        h=u<.04; p[h,4]+=np.pi; p[h,5]+=np.pi; h=(u>.04)&(u<.08); p[h,4]+=np.pi; p[h,6]+=np.pi; p[:,4:7]=(p[:,4:7]+np.pi)%(2*np.pi)-np.pi
        lq=f(p); z=np.log(R.random(n))<lq-l; q[z],l[z]=p[z],lq[z]
        if it>N//3 and it%25==0: out.append(np.c_[q,l].copy())
    return np.concatenate(out)
if __name__=='__main__':
    o=sample(y,N); np.save(f'post_{TAG}_{SEED}.npy',o); f=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),2).tolist(); m=np.exp(o[:,1])
    print(TAG,SEED,'n',nr,'P',f(np.exp(o[:,0])),'m',f(m),'>13: %.3f'%(m>13).mean(),'e',f(o[:,2]),'i',f(np.degrees(np.arccos(o[:,3]))),'max lp %.2f'%o[:,9].max())
