"""place_check.py : are the errors of which_star.py honest? There the pixel noise is learned from the same 28 phases that test it. Here it is learned from half of the phases and tested on the other half (both ways), with the corrected weight for a small number of images. Also: place without the two short quarters, each season, and the odds of the two stars again."""
import glob,json,numpy as np; from measure_images import base,G,FL,SEP,TG
R=sorted([r for f in sorted(glob.glob('images_part*.npy')) for r in np.load(f,allow_pickle=True)],key=lambda r:r['Q']); NB=int(np.argsort(SEP)[1]); GR=np.arange(-3,3.01,.2); OFF=np.array([(a,b) for b in GR for a in GR]); rng=np.random.default_rng(2)
for r in R:
    q=OFF@r['jac'].T; n=len(r['X']); s={i:(x,y) for i,x,y in r['stars']}; near=np.array(s[NB]); P=np.vstack([q,[0,0],near]); r['g']=(base((r['X'][None]-P[:,:1]).ravel(),(r['Y'][None]-P[:,1:]).ravel())@r['c']*FL[TG]).reshape(-1,n); r['g'][-1]*=1
    J,N=r['fake']; r['C']=[]
    for h in (0,1,2):
        m=N[J%2==h] if h<2 else N; K=np.cov(m.T); f=max(.15,(len(m)-n-2)/(len(m)-1)); K=.9*K+.1*np.diag(np.diag(K)); r['C'].append(np.linalg.inv(K)*f if h<2 else np.linalg.inv(K)*f)
def fit(D,h):
    a=b=0
    for r,(n,d) in zip(R,D):
        if n: k=r['g']@r['C'][h]; a=a+k@d*n; b=b+(k*r['g']).sum(1)*n
    return np.where(a>0,a*a/b,0),a/b,b**-.5
real=[(len(r['real']),np.mean([a for _,a in r['real']],0)) for r in R]
def tell(D,h=2): c,l,e=fit(D,h); i=int(c[:-2].argmax()); return OFF[i],c[i]-c[-2],c[-2]-c[-1],l[-2],e[-2]
p,b,d,l,e=tell(real); print('all: place %.1f E %.1f N, better than this star by chi2 %.1f; this star better than the near star by %.0f; loss %.0f +- %.0f ppm'%(*p,b,d,1e6*l,1e6*e))
z=[]; F=[]
for ph in range(28):
    h=1-ph%2; D=[]; D0=[]
    for r,(n0,_) in zip(R,real):
        J,N=r['fake']; m=N[J==ph]; n=len(m); u=m.mean(0) if n else 0; D0.append((n,u)); D.append((n,u+l*r['g'][-2] if n else 0))
    q=tell(D,h); z.append((*q[0],q[2])); c,x,e_=fit(D0,h); F.append(x[-2]/e_[-2])
z=np.array(z); print('28 trials, noise learned on the other half: dip strength scatter %.2f (1 = honest) | place error %.2f E %.2f N | this star minus near star chi2 from %.0f, median %.0f'%(np.std(F),z[:,0].std(),z[:,1].std(),z[:,2].min(),np.median(z[:,2])))
print('trials with the place at least as far off as seen: %d of 28'%(np.hypot(z[:,0],z[:,1])>=np.hypot(*p)-.01).sum())
for name,ok in (('without quarters 1 and 17',lambda q:q not in(1,17)),('season 1',lambda q:q%4==1),('season 2',lambda q:q%4==2),('season 3',lambda q:q%4==3),('season 0',lambda q:q%4==0),('first half',lambda q:q<=8),('second half',lambda q:q>8)):
    p_,b_,d_,l_,e_=tell([(n if ok(r['Q']) else 0,x) for r,(n,x) in zip(R,real)]); print('%-26s place %.1f E %.1f N (better by %.1f), minus near star %.0f, loss %.0f +- %.0f'%(name,*p_,b_,d_,1e6*l_,1e6*e_))
B=np.array([(lambda q:(*q[0],q[2]))(tell([(n*w,x) for w,(n,x) in zip(np.bincount(rng.integers(0,17,17),minlength=17),real)])) for _ in range(300)]); print('quarters drawn again: E %.2f+-%.2f N %.2f+-%.2f, minus near star: lowest %.0f, 2.5%% %.0f'%(B[:,0].mean(),B[:,0].std(),B[:,1].mean(),B[:,1].std(),B[:,2].min(),np.percentile(B[:,2],2.5)))
