"""Is the Gaia parallax offset real? Orbit size on the sky / from speeds for other binaries: 1 for a faint companion, less if it shines"""
import pandas as pd,numpy as np,glob
D=pd.read_csv('binaries.csv');D=D[(abs(D.po-D.pb1)/D.po<.05)&(D.gof.abs()<5)]
s=np.sin(np.radians(D.inc));a1=D.k1*D.pb1*86400*np.sqrt(1-D.e1**2)/(2*np.pi)/1.495979e8/s;D['a1']=a1
D['rraw']=D.a0/D.parallax/a1;D['rcor']=D.a0/(D.parallax-D.pb)/a1;D['r3']=D.a0/(D.parallax+.03)/a1
D['er']=np.sqrt((D.ea0/D.a0)**2+(D.ek1/D.k1)**2+(D.epar/D.parallax)**2+(np.radians(D.einc)/np.tan(np.radians(D.inc)))**2+(D.e1*D.ee1/(1-D.e1**2))**2)
D['fm']=a1**3/(D.po/365.25)**2;D=D[D.er<.06]
print('binaries',len(D),'median bias',D.pb.median())
def q(m,f):
    out=f/1;x=1.
    for _ in range(80):x=(f*(m+x)**2)**(1/3)
    return x
D['m2']=[q(1.5,f) for f in D.fm]
for nm,z in(('light companions: under 0.7 Suns if the giant has 1.5',D[D.m2<.7]),('all',D)):
    print(nm,len(z))
    for lo,hi in((.15,.5),(.5,.8),(.8,1.2),(1.2,2),(2,3)):
        w=z[(z.parallax>=lo)&(z.parallax<hi)]
        if len(w)>3:
            e=lambda v:1.4826*(v-v.median()).abs().median()/len(v)**.5*1.25;print('  parallax %.2f-%.2f n %d: raw %.3f+-%.3f, offset -0.03 %.3f, Gaia offset %.3f+-%.3f'%(lo,hi,len(w),w.rraw.median(),e(w.rraw),w.r3.median(),w.rcor.median(),e(w.rcor)))
z=D[(D.m2<.7)&(D.er<.05)];from scipy.optimize import minimize_scalar
f=lambda c:np.sum(np.minimum(abs(z.a0/(z.parallax-c)/z.a1-1)/z.er,4));b=minimize_scalar(f,bounds=(-.15,.05),method='bounded').x;g=np.random.default_rng(0);bs=[]
Z=z
for _ in range(200):
    z=Z.sample(len(Z),replace=True,random_state=int(g.integers(1e9)));bs.append(minimize_scalar(f,bounds=(-.15,.05),method='bounded').x)
print('best single offset from the light companions: %.3f +- %.3f mas'%(b,np.std(bs)),len(Z))
z=D[(D.m2<.7)&(D.parallax<.5)]
for n,v in((5597869062894792192,.755),(1979834822280900224,.797)):print(n,'corrected ratio',v,'; light companions at small parallax with a ratio as low:',int((z.rcor<=v).sum()),'of',len(z),'; raw ratio of these: 5%% %.2f, median %.2f'%tuple(np.percentile(z.rraw,[5,50])))
