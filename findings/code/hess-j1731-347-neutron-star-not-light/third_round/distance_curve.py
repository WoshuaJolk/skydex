import numpy as np, sys, json
from scipy.stats import norm
from scipy.ndimage import gaussian_filter1d
O='work/distance/'; D=np.round(np.arange(1.4,4.001,.02),2); K=4.7405
# ---- cloud
WALLS=[(1.96,.082,.45),(2.01,.080,.25),(1.83,.105,.30)]; XS=[(2.,.35),(5.4,.45),(10.,.20)]
def cloud(W=WALLS,X=XS):
    L=0
    for m,s,w in W:
        Pb=norm.cdf((D-m)/s)
        for x,v in X: L=L+w*v*(Pb+(1-Pb)*np.exp(-x))
    return L/L.max()
# ---- glow
def glow(f='c_flat_img',sm=.06,p=1.):
    x=np.load(f'work/global/chains/{f}.npz')['ch'][:,4]; e=np.arange(1.39,4.02,.02); h=np.histogram(x,e)[0].astype(float); h=gaussian_filter1d(h,sm/.02,mode='reflect'); h=np.maximum(h,5*.02/.12); return (h/h.max())**p
# ---- O star
def comp_fraction(n=400000,mmin=22.,mt=.0):
    r=np.random.default_rng(4); a=1.35; u=r.random(n); m1=(8**-a+u*(40**-a-8**-a))**(-1/a); q=r.uniform(.1,1,n); m2=q*m1+mt*(m1-.3*m1); return ((m2>mmin)&(m2>5)).sum()/(m2>5).sum()
FC=comp_fraction(),comp_fraction(mt=.5)
off=-np.array([17.42,-16.01])   # NS minus star, arcsec, E,N (from positions below)
ns=(263.01421,-34.75461); st=(263.020101,-34.759056); cd=np.cos(np.radians(-34.757)); off=-np.array([(st[0]-ns[0])*cd*3600,(st[1]-ns[1])*3600])
ROT=np.array([-.3,-1.8]); PMST=np.array([1.651,-3.267]); PM=np.array([-17.6,19.8]); EPM=np.hypot([5.,4.8],4.)
SIG=((.5,265.),(.5,100.)); AGE=(2.4,9.)
def ND(D,c=2.50,wide=.1): 
    lo,hi=.12*c/2.5,.14*c/2.5; s=np.where(D<c,lo,hi); return (1-wide)*np.exp(-.5*((D-c)/s)**2)*2/(np.sqrt(2*np.pi)*(lo+hi))+wide*norm.pdf(D,c,.30)
def placeA(D,motion):
    """per pc2: former companion now at the star's offset. motion=True also multiplies by the density of the measured proper motion (per mas2)"""
    t=np.geomspace(*AGE,60); w=np.ones(60)/60; out=np.zeros(len(D)); ap=off[None]/206265*1e3 # kpc->pc below
    for j,d in enumerate(D):
        pc=off/206265*d*1e3; vs=(PMST-ROT)*K*d                 # star's peculiar velocity km/s
        v=vs[None]+pc[None]/(t[:,None]*1e3)*977792.2           # pc/yr -> km/s
        g=sum(a*np.exp(-.5*(v**2).sum(1)/s**2)/(2*np.pi*s*s) for a,s in SIG); dens=g*(977792.2/(t*1e3))**2
        if motion: m=v/(K*d)+ROT; dens=dens*np.exp(-.5*(((PM-m)/EPM)**2).sum(1))/(2*np.pi*EPM.prod())
        out[j]=(w*dens).sum()
    return out
def pm_free(D):
    o=0
    for a,s in SIG: V=(s/(K*D))[:,None]**2+EPM[None]**2; o=o+a*np.exp(-.5*(((PM-ROT)[None])**2/V).sum(1))/(2*np.pi*np.sqrt(V.prod(1)))
    return o
KV,FV=.1,.3
def ostar(fb=.003,p=.6e-4,F=3.,fa=None,k=None,motion=False,c=2.50,parts=False,wide=.1):
    A=np.pi*.29**2; fa=.125*np.mean(FC)*.3*FV if fa is None else fa; fb=fb*(KV if k is None else k); m=pm_free(D) if motion else 1.; n=ND(D,c,wide)
    bg=F*p/A*m*np.ones(len(D)); nb=fb/A*n*m; co=fa*placeA(D,motion)*n
    return (bg,nb,co) if parts else bg+nb+co
def q(L,prior=1.):
    P=L*prior; c=np.cumsum(P); c=(c-.5*P)/P.sum(); return np.interp([.025,.16,.5,.84,.975],c,D)
def post(rest,prior=1.,**k):
    b,n,a=ostar(parts=True,**k); w=rest*prior; t=((b+n+a)*w).sum(); return (n*w).sum()/t,(a*w).sum()/t
size=np.exp(-.5*(np.log10(np.pi/180*.25*D*1e3/11)/.17)**2)
if __name__=='__main__':
    s=lambda L,pr=1.:(lambda x:f'{x[2]:.2f} [{x[1]:.2f}-{x[3]:.2f}; {x[0]:.2f}-{x[4]:.2f}]')(q(L,pr)); at=lambda L:'  lnL at 1.8,2.0,2.5,3.2,4.0: '+' '.join(f'{np.log(L[np.argmin(abs(D-d))]/L.max()):.2f}' for d in (1.8,2.,2.5,3.2,4.))
    C,G,S=cloud(),glow(),ostar()
    print('companion fa',.125*np.mean(FC)*.3*FV,'mass share >22 Suns (no / half conservative transfer)',np.round(FC,4),'offset',off.round(2))
    pA=placeA(D,False); j=np.argmin(abs(D-2.5)); A=np.pi*.29**2; print('at 2.5 kpc per pc2: background F rho',3*.6e-4/A,'neighbour',.003*KV/A,'companion fa*place',.125*np.mean(FC)*.3*FV*pA[j],' N peak',ND(D)[j])
    out=dict(main=C*S*G,noOstar=C*G,noCloud=S*G,noGlow=C*S,for_massfit=C*S,for_massfit_noOstar=C,with_motion=C*G*ostar(motion=True),for_massfit_with_motion=C*ostar(motion=True),Ostar_only=S,cloud_only=C,glow_only=G)
    for k,L in out.items(): np.savetxt(O+f'lnL_D_{k}.txt',np.c_[D,np.log(L/L.max())],fmt='%.2f %.5f',header=f'D kpc, lnL-max; {k}'); print(f'{k:26s}',s(L),at(L))
    print('--- posterior same place (neighbour, companion)')
    for nm,r in (('cloud',C),('cloud+glow',C*G),('flat',np.ones(len(D)))):
        print(nm,'main',np.round(post(r),3),'motion',np.round(post(r,motion=True),4))
    R=[]
    for lab,fb,p in (('ALS',.003,.6e-4),('ALS low f_b',.001,.6e-4),('ALS high f_b',.01,.6e-4),('colour class',.005,3.5e-4),('colour class high',.008,3.5e-4)):
        for F in (1,3,10):
            for k in (.02,.1,.3,1.):
                u=dict(fb=fb,p=p,F=F,k=k); R.append((lab,F,k,sum(post(C,**u)),sum(post(C,motion=True,**u)),sum(post(C*G,**u)),*q(C*ostar(**u))[[1,2,3]],*q(C*G*ostar(**u))[[1,2,3]]))
    A=np.array([r[3:] for r in R],float); 
    for r in R: print(f'{r[0]:18s} F {r[1]:2d} k {r[2]:.2f}: same place, cloud only {r[3]:.2f}, with motion {r[4]:.2f}, with glow {r[5]:.2f} | massfit {r[7]:.2f} [{r[6]:.2f}-{r[8]:.2f}] | main {r[10]:.2f} [{r[9]:.2f}-{r[11]:.2f}]')
    c=np.array([r[1] in (1,3) and r[2] in (.1,.3) for r in R]); print('same place all',A[:,0].min().round(2),A[:,0].max().round(2),'; F 1-3, k .1-.3:',A[c,0].min().round(2),A[c,0].max().round(2),'; medians massfit all',A[:,4].min().round(2),A[:,4].max().round(2),'main all',A[:,7].min().round(2),A[:,7].max().round(2))
    print('--- breakers: main | massfit')
    con=np.exp(-.5*((D-1.96)/.09)**2); con/=con.sum(); base=C/C.sum(); CC=.7*base+.3*con
    nh=np.loadtxt('work/final/lnL_D.txt'); NH=np.exp(np.interp(D,nh[:,0],nh[:,1]))
    for nm,c,g,o,pr in (('O star at 2.43',C,G,ostar(c=2.43),1.),('no wide part',C,G,ostar(wide=0),1.),('no former companion',C,G,ostar(fa=0),1.),('as first fixed',C,G,ostar(k=1.,fa=.00358),1.),('no noticing allowance',C,G,ostar(F=1.),1.),('noticing x10',C,G,ostar(F=10.),1.),('cloud darkest half',cloud([(1.83,.105,1.)]),G,S,1.),('cloud NW only',cloud(WALLS[:1]),G,S,1.),('cloud x=2',cloud(X=[(2.,1.)]),G,S,1.),('absorption_map curve',NH,G,S,1.),('contact 30%',CC,G,S,1.),('glow lnL/2',C,G**.5,S,1.),('glow undivided (full)',C,glow('c_flat_full'),S,1.),('prior D^2',C,G,S,D**2),('size',C,G,S,size),('motion',C,G,ostar(motion=True),1.),('contact 30%, no O star',CC,G,np.ones(len(D)),1.)): print(f'{nm:26s}',s(c*g*o,pr),'|',s(c*o,pr),'| same place',np.round(sum(post(c*g,pr)),3))
