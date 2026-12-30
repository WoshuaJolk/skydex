"""What does the Gaia orbit predict for the LAMOST date? Random walk over all orbits that fit the raw passes and speeds."""
from lit import *
from multiprocessing import Pool
import sys,warnings;warnings.filterwarnings('ignore')
TL=(2456280.3+0.0-2457936.875)/365.25      # 18 Dec 2012, 18:52 UT = JD 2456280.286
VL,EL=-31.0,4.4
def lnp(x,d,kind,pr,lam=None,sysv=0.):
    if (x<=LO).any() or (x>=HI).any() :return -1e30,0.,0.
    r=res(x,d,kind,pr,.8,full=True);c=(r[0]**2).sum()+(r[1]**2).sum()+((x[7]-pr[0])/pr[1])**2
    e=dict(d);e['tv']=np.array([TL]);m=model(x[:7],e,x[7])[1][0]
    wv=1/np.hypot(d['sv'],d['jv'])**2
    if lam is None:g=r[3]
    else:          # mean speed refitted with the LAMOST point
        rv=d['v']-r[1]/np.sqrt(wv)-r[3];w=np.r_[wv,1/lam[1]**2];y=np.r_[d['v'],lam[0]];mm=np.r_[rv,m];g=(w*(y-mm)).sum()/w.sum();c+=(w*(y-mm-g)**2).sum()-(r[1]**2).sum()
    return -.5*c,m+g,r[4]
def walk(a):
    seed,d,x,pr,lam,n=a;r=np.random.default_rng(seed);W=24;s=np.array([.002,.04,.01,.1,.1,.05,.1,.05]);X=np.array([np.clip(x+r.normal(0,1,8)*s*.5,LO+1e-4,HI-1e-4) for _ in range(W)]);L=[lnp(q,d,'dark',pr,lam) for q in X];o=[]
    for it in range(n):          # stretch moves
        for i in range(W):
            j=r.integers(W-1);j+=j>=i;z=(1+r.random())**2/2;q=X[j]+z*(X[i]-X[j]);l=lnp(q,d,'dark',pr,lam)
            if np.log(r.random())<7*np.log(z)+l[0]-L[i][0]:X[i]=q;L[i]=l
        if it>n//3 and it%4==0:o+=[np.r_[X[i],L[i][1],L[i][2],L[i][0]] for i in range(W)]
    return np.array(o)
def go(p,d,x,pr,lam,n=900):
    Z=[z for z in p.map(walk,[(s,d,x,pr,lam,n) for s in range(9)],chunksize=1)];return np.concatenate(Z),Z
pc=lambda v,f='%.2f':(f+' (68%% '+f+' to '+f+', 95%% '+f+' to '+f+')')%tuple(np.percentile(v,[50,16,84,2.5,97.5]))
if __name__=='__main__':
    pr=MH['k'];d=load('k');d['jv']=.5;d['ja']=.02;c,x=fit(d,starts('k',60),'dark',pr,nf=60)
    for key,i,n in(('ja',0,len(d['y'])-9),):
        for j in np.r_[0,np.geomspace(.003,1,150)]:
            d[key]=j
            if np.sum(res(x,d,'dark',pr,full=True)[i]**2)<=n:break
    d['zp']=.055;c,x=fit(d,[x],'dark',pr);r=res(x,d,'dark',pr,full=True);d['plx']=r[2][4]
    print('passes %d speeds %d extra noise %.3f chi2 passes %.1f speeds %.1f | P %.2f e %.2f K %.1f companion %.2f mean speed %.1f'%(len(d['y']),len(d['v']),d['ja'],(r[0]**2).sum(),(r[1]**2).sum(),np.exp(x[0])*365.25,x[1],r[4],x[6],r[3]))
    np.save('best.npy',x)
    with Pool(9) as p:
        for lab,lam in(('Gaia only',None),('with LAMOST -31.0 +- 4.4',(VL,EL)),('with the entry value -41.7 +- 6.3',(-41.7,6.3))):
            A,Z=go(p,d,x,pr,lam);print('==',lab,'samples',len(A),'spread of chain means of the predicted speed %.1f'%np.std([z[:,8].mean() for z in Z]))
            print('   P',pc(np.exp(A[:,0])*365.25),'\n   e',pc(A[:,1]),'\n   K',pc(A[:,9],'%.1f'),'\n   companion',pc(A[:,6]),'above 1.38: %.1f%%'%(100*np.mean(A[:,6]>1.38)),'\n   LAMOST speed',pc(A[:,8],'%.1f'),' best chi2 %.1f'%(-2*A[:,10].max()))
            if lam is None:
                v=A[:,8]
                for V_,E_ in((-31.,4.4),(-41.7,6.3)):n=np.random.default_rng(1).normal(0,E_,len(v));print('   share of orbits that give %.1f +- %.1f or lower: %.3f'%(V_,E_,np.mean(v+n<=V_)))
                np.save('gaia.npy',A)
            else:np.save('lam_%d.npy'%abs(lam[0]),A)
