"""Planted orbits through fit_orbit.py (same visits, angles and errors, Hubble position included): does the weight of B come back?
Usage: python planted.py [random seed] [how many]     (numpy, scipy, emcee; about 2 minutes per orbit; the README quotes seeds 11 and 12, ten orbits each)"""
import sys,os,numpy as np; K=os.path.dirname(os.path.abspath(__file__))+'/'; SEED=int(sys.argv[1]) if len(sys.argv)>1 else 11; NUM=int(sys.argv[2]) if len(sys.argv)>2 else 10
src=open(K+'fit_orbit.py').read().split("if __name__=='__main__':")[0].replace('return L,z,N,B','return (L,z,N,B) if not FULL[0] else (L,z,N,B,A,s)').replace('os.path.abspath(__file__)',repr(K+'x')); FULL=[False]; sys.argv=['x','quick']; exec(src)
r=np.random.default_rng(SEED); inA=inB=n=0
for k in range(NUM):
    MA=r.uniform(1.8,2.4); MB=np.exp(r.uniform(np.log(.8),np.log(2.3))); x=np.array([np.log(r.uniform(14,20)),r.uniform(.3,.7),r.uniform(-.35,-.2),r.uniform(-.7,.7),r.uniform(0,6.28),r.uniform(0,6.28),MA,np.log(MB),r.uniform(0,.035),np.log10(.5),np.log10(1.2),-1.])
    z=np.array([0.,0.,109.9,-22.5,21.6,38.4,4.8]); FULL[0]=True; _,_,_,_,A,s=solve(x,False); FULL[0]=False; y=A[0]@z+r.normal(size=A.shape[1])*s[0]
    # move the planted star's data into the globals of the fit (cluster rows keep their real expectation: the planted star gets the cluster motion within the allowed scatter)
    wG=y[:n1]; vo=orbit(tV,np.exp(x[0]),x[1],x[2]*np.exp(x[0]),x[3],x[4],x[5])[2][0]*((MA+MB)*np.exp(2*x[0]))**(1/3)*KM*MB/(MA+MB); vV=y[n1:n2]-vo;   # solve() fits vV + q*Ve*KM, so the orbit's velocity must be subtracted
    HP=tuple(y[n2:n2+2]); HM=tuple(y[n2+2:n2+4]); P=np.exp(x[0]); a=((MA+MB)*P*P)**(1/3)*z[4]; e,no,_=orbit(np.array([HST]),P,x[1],x[2]*P,x[3],x[4],x[5]); e,no=a*e[0,0],a*no[0,0]
    HU=tuple((e*np.sin(np.radians(p))+no*np.cos(np.radians(p))+r.normal()*q,q,p) for _,q,p in HU); best=search(8,30,True,(1.8,2.4),6)[0]; X,tau=chain(best.x,True,(1.8,2.4),3000); m=np.exp(X[:,7]); c=np.percentile(m,[2.5,16,50,84,97.5]); f=np.percentile(X[:,8],95); n+=1; inA+=c[1]<MB<c[3]; inB+=c[0]<MB<c[4]
    print('   ln L at truth %.1f, at best start %.1f, best in chain %.1f; MA planted %.2f found %.2f; Hubble pulls %s'%(lnp(x[None],True,(1.8,2.4))[0],-best.fun,lnp(X[::5],True,(1.8,2.4)).max(),MA,np.median(X[:,6]),np.round([(e*np.sin(np.radians(p))+no*np.cos(np.radians(p))-v)/q for v,q,p in HU],1)))
    print('planted P %.1f e %.2f MB %.2f light %.3f | found P %.1f MB %.2f (68%% %.2f-%.2f, 95%% %.2f-%.2f), light below %.3f'%(P,x[1],MB,x[8],np.exp(np.median(X[:,0])),c[2],c[1],c[3],c[0],c[4],f),flush=True)
print('inside 68%%: %d of %d; inside 95%%: %d of %d'%(inA,n,inB,n))
