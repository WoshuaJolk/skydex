# transit (companion in front) and eclipse (companion behind) search in TESS at the times set by the velocities
import sys,glob,json,numpy as np
from astropy.io import fits
from geo import geo
O=json.load(open('rv.json'))
def data(n):
    T=[]
    for f in sorted(glob.glob(f'sp/{n}_*.fits'),key=lambda f:int(f.split('_')[1][:-5])):
        h=fits.open(f)[1].data; g=(h['QUALITY']==0)&np.isfinite(h['PDCSAP_FLUX'])&np.isfinite(h['TIME']); t,y=h['TIME'][g].astype(float),h['PDCSAP_FLUX'][g].astype(float); y/=np.median(y)
        T.append((int(f.split('_')[1][:-5]),t,y))
    return T
def prof(x,b):  # small dark disc on a limb-darkened red dwarf, 1 = mean depth k^2; x along the path in star radii
    r2=x*x+b*b; mu=np.sqrt(np.clip(1-r2,0,1)); u1,u2=.25,.28; return np.where(r2<1,(1-u1*(1-mu)-u2*(1-mu)**2)/(1-u1/3-u2/6),0.)
def flat(x,b): return (x*x+b*b<1)*1.
def meas(T,P,Tc,D,X,b,shape,inj=0.,deg=3):
    # every orbit: local cubic through +-1.25 durations plus the dip; flares clipped upwards; returns weighted depth
    d,w,s=[],[],[]
    for sec,t,y in T:
        k=np.round((t-Tc)/P); z=t-Tc-k*P; near=abs(z)<1.25*D
        for j in np.unique(k[near]):
            i=near&(k==j); u=z[i]; m=shape(X*np.sin(2*np.pi*u/P),b); q=y[i]-inj*m; c=m>.05*m.max() if m.max()>0 else m>0
            if c.sum()<10 or (~c&(u<0)).sum()<8 or (~c&(u>0)).sum()<8 or i.sum()<.6*2.5*D/np.median(np.diff(t)): continue
            A=np.c_[np.vander(u/D,deg+1),-m]; g=np.ones(len(u),bool)
            for _ in range(4): p=np.linalg.lstsq(A[g],q[g],rcond=None)[0]; r=q-A@p; sd=1.4826*np.median(abs(r[g])); g=(r<3.*sd)&(r>-4*sd)
            C=np.linalg.inv(A[g].T@A[g]); d.append(p[-1]); w.append(1/(C[-1,-1]*sd**2)); s.append(sec)
    d,w,s=map(np.array,(d,w,s)); md=np.median(d); sc=1.4826*np.median(abs(d-md)*w**.5); g=abs(d-md)*w**.5<4*max(sc,1); m=(d*w)[g].sum()/w[g].sum(); return m,max(1,sc)/w[g].sum()**.5,g.sum()
if __name__=='__main__':
    for n in('J0037','J0925'):
        o=O[n]; G=geo(n,o); P=o['P']; T=data(n); D=G['dur']; X=G['a']/G['R']; Tm=np.mean([t.mean() for _,t,_ in T]); eT=[np.sqrt(o['eTa']**2+((t.mean()-o['Ta'])/P*o['eP'])**2)*1440 for _,t,_ in T]
        print(f"{n}: longest dip {D*24:.2f} h, timing error {min(eT):.0f}-{max(eT):.0f} min; expected: silhouette {1e6*G['k2']:.0f} ppm, lensing gives back {1e6*G['lens']:.0f}, net {1e6*G['net']:.0f} ppm")
        for nm,sh,off in(('transit',prof,.25),('eclipse',flat,.75)):
            Tc=o['Ta']+off*P
            for b in(0.,.5,.8):
                m,e,k=meas(T,P,Tc,D,X,b,sh); print('  %s b=%.1f: %.0f +- %.0f ppm from %d orbits'%(nm,b,1e6*m,1e6*e,k),end='')
                if b!=.8:
                    J=[meas(T,P,Tc,D,X,b,sh,inj=x)[0]*1e6-m*1e6 for x in(5e-4,2e-3)]; print(' | injected 500, 2000 ppm: found %.0f, %.0f'%tuple(J),end='')
                if b==0:
                    N=np.array([meas(T,P,o['Ta']+x*P,D,X,b,sh)[0]*1e6 for x in np.arange(0,1,1/24)]); print(' | 24 phases round the orbit: median %.0f, rms %.0f, max %.0f, min %.0f'%(np.median(N),N.std(),N.max(),N.min()),end='')
                print()
