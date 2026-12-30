"""All orbits that fit: Gaia passes and speeds, with and without the 1998 position (UCAC5), companion dark."""
from past import *
UC=(8.4-.10,-17.7+.26,.68,.57)      # UCAC5 motion minus the offset of 211 neighbours, and their scatter
LL,HH=LO.copy(),HI.copy();HH[0]=np.log(100);LL[6]=.1;HH[6]=12
def cost(x,d,uc,kind='dark',W=.6):
    if (x<=LL).any() or (x>=HH).any():return 1e30
    r=res(x,d,kind,PR,W,full=True);c=(r[0]**2).sum()+(r[1]**2).sum()+((x[7]-PR[0])/PR[1])**2
    if uc:c+=(ures(x,d,r)**2).sum()
    return c
def ures(x,d,r):       # misfit against UCAC5, in errors
    e=dict(d);tt=np.array([1998.343,2015.])-2017.5;pl=r[2][4]+d['zp'];o=[]
    for ps in(np.pi/2,0.):e['t']=tt;e['psi']=np.full(2,ps);o.append(model(x[:7],e,x[7],r[5])[0]*pl)
    b=16.657;return np.array([(r[2][2]+(o[0][1]-o[0][0])/b-UC[0])/UC[2],(r[2][3]+(o[1][1]-o[1][0])/b-UC[1])/UC[3]])
def lsq(d,st,uc,kind='dark',W=.6,P=None,M=None,nf=60):
    l,h=LL.copy(),HH.copy();B=None
    if P:l[0],h[0]=np.log(P)-1e-5,np.log(P)+1e-5
    if M:l[6],h[6]=M-1e-4,M+1e-4
    def f(x):r=res(x,d,kind,PR,W,full=True);return np.r_[r[0],r[1],[(x[7]-PR[0])/PR[1]],ures(x,d,r) if uc else []]
    for q in st:
        r=least_squares(f,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=[.05,.05,.2,.2,.1,.05,.1,.1],max_nfev=nf)
        if B is None or 2*r.cost<B[0]:B=(2*r.cost,r.x)
    return B
def L(a):return lsq(*a[0],**a[1])
def walk(a):
    seed,d,X0,uc,n=a;r=np.random.default_rng(seed);W=24;X=X0[r.integers(0,len(X0),W)]+r.normal(0,1,(W,8))*[.02,.01,.03,.03,.01,.005,.03,.03];X=np.clip(X,LL+1e-3,HH-1e-3);C=[cost(q,d,uc) for q in X];o=[]
    for it in range(n):
        for i in range(W):
            j=r.integers(W-1);j+=j>=i;z=(1+r.random())**2/2;q=X[j]+z*(X[i]-X[j]);c=cost(q,d,uc)
            if np.log(r.random())<7*np.log(z)-.5*(c-C[i]):X[i]=q;C[i]=c
        if it>n//3 and it%4==0:o+=[np.r_[X[i],C[i]] for i in range(W)]
    return np.array(o)
def data(drop):
    d=getd();d['plx']=1.283;x=np.load('best.npy')
    if drop:r=res(x,d,'dark',PR,full=True)[1];m=abs(r)<2.8;[d.__setitem__(k,d[k][m]) for k in('tv','v','sv')]
    for j in np.arange(0,4,.05):
        d['jv']=j
        if (res(x,d,'dark',PR,full=True)[1]**2).sum()<=len(d['v'])-3:break
    return d,x
pc=lambda v,f='%.2f':(f+' (68%% '+f+' to '+f+', 95%% '+f+' to '+f+')')%tuple(np.percentile(v,[50,16,84,2.5,97.5]))
if __name__=='__main__':
    with Pool(9) as p:
        for drop in(0,1):
            d,x=data(drop);print('=====','two odd speeds dropped' if drop else 'all speeds','speeds',len(d['v']),'extra speed noise %.2f'%d['jv'])
            for uc in(0,1):
                Ps=(6,7,8,9,10,11,12,13.35,15,18,22,30);Z=p.map(L,[((d,[x]+starts(3,P),uc),dict(P=P)) for P in Ps],chunksize=1);c0=min(z[0] for z in Z);print('  1998 position',bool(uc),'best chi2 %.1f |'%c0,' '.join('%g:%+.1f(%.2f)'%(P,z[0]-c0,z[1][6]) for P,z in zip(Ps,Z)))
                X0=np.array([z[1] for z in Z if z[0]<c0+4]);A=p.map(walk,[(s,d,X0,uc,500) for s in range(9)],chunksize=1);m=[a[:,6].mean() for a in A];A=np.concatenate(A)
                print('     P',pc(np.exp(A[:,0]),'%.1f'),'\n     companion',pc(A[:,6]),'chain means spread %.2f | above 1.38: %.0f%%, above 2.2: %.0f%%, above 1.9: %.0f%%'%(np.std(m),100*np.mean(A[:,6]>1.38),100*np.mean(A[:,6]>2.2),100*np.mean(A[:,6]>1.9)),flush=True);np.save('A_%d%d.npy'%(drop,uc),A)
