# one orbit, the red dwarf as the only companion, its mass free. run: two.py speeds use(all|nogaia|noHG|norv) seed steps
import sys,os; FIXM=float(os.environ.get('FIXM',0)); a_=sys.argv[1:]; sys.argv=['x','p',a_[0],'20000','.97',a_[2],'0']
import post; from post import *
USE=a_[1]; 
# star -> companion offset (arcsec E,N) in Gaia DR2 and DR3; no relative motion used
REL=[(2015.5,1.6865,1.6377,.030),(2016.0,1.7105,1.6457,.010)]; PMR=(0.,0.); EPM=1e4
if len(a_)>4: # control: companion turned to a wrong angle on the sky
    c_,s_=np.cos(np.radians(float(a_[4]))),np.sin(np.radians(float(a_[4]))); rot=lambda e,n:(e*c_+n*s_,-e*s_+n*c_); REL=[(t_,*rot(e,n),z) for t_,e,n,z in REL]; PMR=rot(*PMR)
tr_=np.array([r[0] for r in REL]+[2016.5,2018.5])-2017.5; ro=np.array([[r[1],r[2]] for r in REL])*1e3; re_=np.array([r[3] for r in REL])*1e3
LO=np.array([np.log(30),np.log(1),0,-1,-9,-9,-9,np.log(.005),np.log(.5),.51]); HI=np.array([np.log(20000),np.log(700),.97,1,9,9,9,0,np.log(30),.75])
base_s=s.copy(); w_=np.ones(len(y),bool)
if USE=='nogaia': w_[:]=~isg
if USE=='noHG': w_[ng:ng+2]=False
if USE=='norv': w_[isr]=False
s=np.where(w_,base_s,1e5); post.s=s
def star(q,T):
    P,m,e=np.exp(q[:,0:1]),(np.exp(q[:,1:2])*MJ if not FIXM else np.full((len(q),1),FIXM)),np.clip(q[:,2:3],0,.97); ci=np.clip(q[:,3:4],-1,1); w,Wn=q[:,4:5],q[:,5:6]; Ms=q[:,9:10]
    E=kep(2*np.pi*(T/P)-q[:,6:7],e); x,z=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E); a=(P*P*(Ms+m))**(1/3)*m/(Ms+m); u=x*np.cos(w)-z*np.sin(w); V=x*np.sin(w)+z*np.cos(w)
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); K=2*np.pi*a*np.sqrt(1-ci**2)/P/np.sqrt(1-e*e)*4740.47
    return PLX*a*(u*np.sin(Wn)+V*ci*np.cos(Wn)),PLX*a*(u*np.cos(Wn)-V*ci*np.sin(Wn)),K*(np.cos(nu+w)+e*np.cos(w)),-(Ms+m)/m
def model2(q):
    east,north,vr,_=star(q,T); h=ng; return np.c_[S*east[:,:ng]+C*north[:,:ng],(east[:,h:h+1]-east[:,h+2:h+3])/DT[0],(north[:,h+1:h+2]-north[:,h+3:h+4])/DT[1],vr[:,ng+4:]]
def lpr(q):
    E,N,_,f=star(q,tr_); E,N=E*f,N*f; n=len(REL); return -.5*(((E[:,:n]-ro[:,0])/re_)**2+((N[:,:n]-ro[:,1])/re_)**2).sum(1)-.5*(((E[:,-1]-E[:,-2])/2-PMR[0])**2+((N[:,-1]-N[:,-2])/2-PMR[1])**2)/EPM**2
def lnd(q):
    # same data and same formula as post.lp
    r=y-model2(q); s2=s**2+np.where(isg,np.exp(2*q[:,7:8]),0)+np.where(isr,np.exp(2*q[:,8:9]),0); A=np.einsum('ij,ki,il->kjl',X,1/s2,X); b=np.einsum('ij,ki,ki->kj',X,1/s2,r); c=(r*r/s2).sum(1)-(b*np.linalg.solve(A,b[...,None])[...,0]).sum(1); return -.5*c-.5*np.log(s2).sum(1)-.5*np.linalg.slogdet(A)[1]
def f(q): return np.where(((q>=LO)&(q<=HI)).all(1),lnd(q)+lpr(q)-.5*((q[:,9]-.63)/.04)**2,-1e30)
if __name__=='__main__':
    N=int(a_[3]); n=100; D=10; q=R.uniform(LO,HI,(40000,D)); q[:,4:7]=R.uniform(-3.14,3.14,(40000,3)); q[:,7]=np.log(.04); q[:,8]=np.log(4); q[:,9]=.63; l=lpr(q); j=np.argsort(-l)[:1500]; q=q[j]
    # climb on the measured offsets first, then on everything
    for g,F in((150,lambda q:np.where(((q>=LO)&(q<=HI)).all(1),lpr(q),-1e30)),(150,f)):
        l=F(q)
        for _ in range(g):
            z=q+R.normal(0,1,q.shape)*np.array([.3,.3,.1,.15,.4,.4,.4,.1,.1,.01])*R.choice([.01,.05,.2,1],(len(q),1)); z[:,4:7]=(z[:,4:7]+np.pi)%(2*np.pi)-np.pi; lz=F(z); u=lz>l; q[u],l[u]=z[u],lz[u]
        if F is not f: j=np.argsort(-l)[:600]; q=q[j]
    if FIXM: # start from the free chains, light end first, so that a fixed mass is not held back by a poor start
        import glob; o=np.concatenate([np.load(g) for g in sorted(glob.glob(f'two_{a_[0]}_all_1[1234].npy'))]); o=o[np.argsort(-o[:,10])[:len(o)//2]]; o=o[np.argsort(abs(np.exp(o[:,1])*MJ-FIXM))[:4000]]; q=o[R.permutation(len(o))[:600],:D]; l=f(q)
        for _ in range(150):
            z=q+R.normal(0,1,q.shape)*np.array([.3,0,.1,.15,.4,.4,.4,.1,.1,.01])*R.choice([.01,.05,.2,1],(len(q),1)); z[:,4:7]=(z[:,4:7]+np.pi)%(2*np.pi)-np.pi; lz=f(z); u=lz>l; q[u],l[u]=z[u],lz[u]
    j=np.argsort(-l)[:n]; q,l=q[j],l[j]; out=[]
    for it in range(N):
        a=R.integers(0,n,n); b=(a+R.integers(1,n,n))%n; g=1. if it%10==0 else 2.38/np.sqrt(20)*R.choice([.2,.5,1.],(n,1)); dq=q[a]-q[b]; dq[:,4:7]=(dq[:,4:7]+np.pi)%(2*np.pi)-np.pi; p=q+g*dq+R.normal(0,1e-4,(n,D)); p[:,4:7]=(p[:,4:7]+np.pi)%(2*np.pi)-np.pi
        lq=f(p); z=np.log(R.random(n))<lq-l; q[z],l[z]=p[z],lq[z]
        if it>N//2 and it%20==0: out.append(np.c_[q,l,lnd(q),lpr(q)].copy())
    o=np.concatenate(out); np.save('two_'+'_'.join(a_[:3]+a_[4:])+('_m%g'%FIXM if FIXM else '')+'.npy',o); h=lambda v:np.round(np.percentile(v,[2.5,16,50,84,97.5]),3).tolist(); k=o[:,10].argmax()
    print('fixed mass %g'%FIXM if FIXM else '',a_,'mass Msun',h(np.exp(o[:,1])*MJ),'P',h(np.exp(o[:,0])),'e',h(o[:,2]),'i',h(np.degrees(np.arccos(o[:,3]))),'| ln L of Gaia+motion+speeds at best %.2f, highest %.2f; offsets chi2 %.1f'%(o[k,11],o[:,11].max(),-2*o[k,12]),'jit %.3f %.1f'%tuple(np.exp(o[k,7:9])))
