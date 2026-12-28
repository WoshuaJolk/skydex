"""The two 2025 second eclipses are only partly covered: look at them and time them with the shape of complete eclipses (2023), depth 2.10+-.05%"""
from times import *
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
fig,a=plt.subplots(1,3,figsize=(16,5))
for ax,(s,n) in zip(a,((93,91),(94,93),(67,55))):
    for rad in(1.6,2.6):
        t,l,_=load(s,rad);c=T0+(n+PH)*P;d=(t-c)*24;k=abs(d)<9;D,V=d[k],l[k]/np.median(l[k]);ax.plot(D,V+(rad-1.6)*.02,'.',ms=2)
        for lab,kk in(('all',np.ones(len(D),bool)),('within 6 h',abs(D+.45)<6)):
            for dp in(.0205,.0215):
                b=min((least_squares(lambda p:np.r_[(sh(D[kk]-p[0],[dp,2.45,.775],.055)*(p[1]+p[2]*D[kk]/10)-V[kk])],[t0,1,0],x_scale=[.1,.01,.01],loss='soft_l1',f_scale=.002) for t0 in(-1,-.5,0,.5)),key=lambda r:r.cost);u=b.fun;sg=1.48*np.median(abs(u));print(s,rad,lab,dp,'late %.1f +- %.1f min scatter %.5f'%(b.x[0]*60,(np.linalg.inv(b.jac.T@b.jac)[0,0])**.5*sg*60,sg),'gaps(h)',[(round(x,1),round(y,1)) for x,y in zip(D[:-1][np.diff(D)>.3],D[1:][np.diff(D)>.3])],round(D.min(),1),round(D.max(),1))
    ax.set_title(f'{s}')
plt.savefig('part.png',dpi=60)
