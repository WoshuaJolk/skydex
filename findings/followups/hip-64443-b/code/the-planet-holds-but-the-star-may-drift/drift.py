# size of the jump under the orbit, piece by piece; then the drift it needs if the instrument jumps as on other stars
import numpy as np, fit as T
sn=np.array([r['snr'] for r in T.o]); d=np.round(T.tv+T.T0); day=lambda t:abs(T.tv+T.T0-t)<1; old=T.era==0
W={'all 24':np.ones(24,bool),'without 2006-02-22':~day(2453788.9),'old spectra with snr>12':(sn>12)|~old,'only 2004 as old':(T.tv+T.T0<2453200)|~old,'only Feb 2006':~old|((T.tv+T.T0>2453700)&(T.tv+T.T0<2453850)),'only July 2006':~old|((T.tv+T.T0>2453900)&(T.tv+T.T0<2454000)),'without lowest (2006-02-07)':~day(2453773.8)}
for sp in('header','ours'):
    for k,m in W.items():
        f=T.F(sp=sp,mask=m); b=f.fit(n=6); L,e=f.parts(b.x,True); J=f.M*1; c=np.linalg.inv(b.jac.T@b.jac+np.eye(7)*1e-9); print('%-7s %-28s jump %.1f +- %.1f (P %.0f, mass %.2f)'%(sp,k,L[1]-L[0],np.hypot(*e),np.exp(b.x[0]),b.x[6]))
print(); 
for sc in(10,14,20):
    for cen in(46,):
        for sp in('header',):
            r=[]
            for tr in(False,True):
                f=T.F(sp=sp,jump=(cen,sc),trend=tr); b=f.fit(n=8); r.append(2*b.cost); L,e=f.parts(b.x,True)
            print('%s jump %d +- %d: no drift chi2 %.1f, with drift %.1f (better by %.1f); drift %.2f +- %.2f m/s/yr; P %.0f e %.2f mass %.2f'%(sp,cen,sc,r[0],r[1],r[0]-r[1],L[2],e[2],np.exp(b.x[0]),b.x[1],b.x[6]))
f=T.F(jump=(46,14)); b=f.fit(n=8); T.show('normal jump, no drift',f,b)
# acceleration across the sky, with the 840-day orbit
yr=T.yr; X=np.c_[T.s_*yr**2/2,T.c_*yr**2/2]; b=T.F().fit(n=6); q=b.x; P=np.exp(q[0]); x,z,E=T.cols(T.tg,P,q[1],q[2]); A=np.c_[T.BG,x*T.s_,x*T.c_,z*T.s_,z*T.c_,X]/T.ey[:,None]; c=np.linalg.inv(A.T@A); p=c@A.T@(T.y/T.ey); k=4740.47/T.PLX
print('acceleration on the sky: east %.4f +- %.4f north %.4f +- %.4f mas/yr2 = %.1f +- %.1f and %.1f +- %.1f m/s per year'%(p[-2],c[-2,-2]**.5,p[-1],c[-1,-1]**.5,p[-2]*k,c[-2,-2]**.5*k,p[-1]*k,c[-1,-1]**.5*k))
