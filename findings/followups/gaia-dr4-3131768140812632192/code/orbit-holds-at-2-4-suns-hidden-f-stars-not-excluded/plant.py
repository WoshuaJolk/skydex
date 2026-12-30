"""All orbits that fit (walkers; period limited to 3-60 years), with and without the 2012 speed; planted orbits: what light ratio is found when the companion is dark, or two F stars?"""
from orb import *
def cost(x,d,k):
    if (x<=LL).any() or (x>=HH).any():return 1e30
    r=res(x,d,k,PR);return r@r
def walk(a):
    seed,d,X0,n,k=a;g=np.random.default_rng(seed);W=20;X=X0[g.integers(0,len(X0),W)]+g.normal(0,1,(W,8))*[.02,.01,.03,.03,.01,.005,.03,.05];X=np.clip(X,LL+1e-3,HH-1e-3);C=[cost(q,d,k) for q in X];o=[]
    for it in range(n):
        for i in range(W):
            j=g.integers(W-1);j+=j>=i;z=(1+g.random())**2/2;q=X[j]+z*(X[i]-X[j]);c=cost(q,d,k)
            if np.log(g.random())<7*np.log(z)-.5*(c-C[i]):X[i]=q;C[i]=c
        if it>n//3 and it%4==0:o+=[X[i].copy() for i in range(W)]
    return np.array(o)
pc=lambda v,f='%.2f':(f+' (68%% '+f+' to '+f+', 95%% '+f+' to '+f+')')%tuple(np.percentile(v,[50,16,84,2.5,97.5]))
def pl(a):
    d,x,k,seed=a;r=res(x,d,k,PR,full=True);g=np.random.default_rng(seed);sa,sv=np.hypot(d['s'],d['ja']),np.hypot(d['sv'],d['jv']);e=dict(d);e['y']=d['y']-r[0]*sa+g.normal(0,1,len(sa))*sa;e['v']=d['v']-r[1]*sv+g.normal(0,1,len(sv))*sv;l,h=LL,HH;B=[.6,.7,.8,.9,1.,1.1,1.2,1.35];c=[];q=x
    for b in B:
        z=least_squares(res,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],args=(e,'free',PR,.6,b),max_nfev=12);c.append(2*z.cost);q=z.x
    c=np.array(c);t=np.linspace(.6,1.35,151);y=np.interp(t,B,c);j=np.clip(c.argmin(),1,len(B)-2);p=np.polyfit(B[j-1:j+2],c[j-1:j+2],2);return np.clip(-p[1]/2/p[0],.6,1.35),c[4]-c.min()
if __name__=='__main__':
    x=np.load('best.npy')
    with Pool(9) as p:
        for a in(0,1):
            d=dat(a,None,V12);X0=np.array([job(('',d,'dark',.6,None,P,PR,[x],None))[2] for P in(6.3,6.7,7.2)]);A=p.map(walk,[(s,d,X0,330,'dark') for s in range(9)],chunksize=1);m=[np.median(q[:,6]) for q in A];A=np.concatenate(A)
            print('2012 speed',bool(a),'| P',pc(np.exp(A[:,0])),'| companion',pc(A[:,6]),'| chain spread %.2f | below 2.2: %.0f%%, below 1.4: %.1f%%'%(np.std(m),100*np.mean(A[:,6]<2.2),100*np.mean(A[:,6]<1.4)),flush=True);np.save('A%d.npy'%a,A)
        xd=job(('',d,'dark',.6,None,None,PR,[x],None));xp=job(('',d,'pair',.6,None,None,PR,[x],None));print('with the final 2012 speed: dark chi2 %.1f P %.2f companion %.2f | two F stars chi2 %.1f P %.2f companion %.2f ratio %.2f'%(xd[1],np.exp(xd[2][0]),xd[2][6],xp[1],np.exp(xp[2][0]),xp[2][6],xp[4]))
        for n,y,k in(('dark',xd[2],'dark'),('two F stars',xp[2],'pair')):
            B=np.array(p.map(pl,[(d,y,k,s) for s in range(54)],chunksize=2));print('planted %s: ratio found %.2f, 68%% %.2f to %.2f; cost of dark at or above 2.9: %.0f%%'%(n,np.median(B[:,0]),*np.percentile(B[:,0],[16,84]),100*np.mean(B[:,1]>=2.9)),flush=True)
