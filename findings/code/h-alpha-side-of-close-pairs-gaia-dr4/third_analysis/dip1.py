import sys; sys.path.insert(0,'scripts')
from common import *; from model import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,ax=plt.subplots(9,3,figsize=(18,30)); rng=np.random.default_rng(1)
for i,s in enumerate(IDS):
    o=clean(load(s)); R=template(o,mask=(12.8,18.9)); D=dipole(o,R); th=np.radians(o['th']); k=np.isfinite(D[:,0]); sn,cs=np.sin(th[k]),np.cos(th[k])
    A=np.stack([np.ones(k.sum()),sn,cs],1); p,C,w,s2=robfit(A,D[k,0],D[k,1])
    amp=np.hypot(p[1],p[2]); q=C[1:,1:]; chi=p[1:]@np.linalg.solve(q,p[1:])
    d=R['d'][k]; pd_,Cd,wd,sd=robfit(A,d,np.full(len(d),.02))
    print(s,'n',k.sum(),'rms',R['rms'].round(2),'| D: E %.4f+-%.4f N %.4f+-%.4f amp %.4f PA %.0f chi2(2) %.1f scat %.4f err %.4f'%(p[1],C[1,1]**.5,p[2],C[2,2]**.5,amp,np.degrees(np.arctan2(p[1],p[2]))%360,chi,s2,np.median(D[k,1])),'| dE sd %.4f'%(1.48*np.median(np.abs(D[k,2]-np.median(D[k,2])))),'| shift d: E %.3f N %.3f +-%.3f sd %.3f'%(pd_[1],pd_[2],Cd[1,1]**.5,np.std(d)),flush=True)
    x=np.linspace(8,56,800); T=spl(R['c'],x); ax[i,0].plot(x,T); ax[i,0].axvline(15.85,color='r',lw=.5); ax[i,0].set_title(s)
    r=(R['Y']/R['G']-spl(R['c'],o['X']-R['d'][:,None]))/spl(R['c'],np.array([15.85])); m=R['W']; xs=o['X']-R['d'][:,None]
    sc=ax[i,1].scatter(xs[m],r[m],c=np.broadcast_to(o['th'][:,None],m.shape)[m],s=3,cmap='hsv'); ax[i,1].set_ylim(-.15,.15); ax[i,1].set_xlim(5,56)
    ax[i,2].errorbar(o['th'][k],D[k,0],D[k,1],fmt='.',ms=4); t=np.linspace(0,360,200); ax[i,2].plot(t,p[0]+p[1]*np.sin(np.radians(t))+p[2]*np.cos(np.radians(t)))
plt.savefig('dip1.png',dpi=50,bbox_inches='tight')
