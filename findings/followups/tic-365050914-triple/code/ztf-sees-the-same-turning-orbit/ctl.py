"""Controls for the ZTF result"""
import sys,zfit
from zfit import *
which=sys.argv[1]
z,r=prep(ztf());S0=P0+[-.0031]
def rep(n,z,p=S0):
    a=fit(z,'slope',p);print('%-34s'%n,'slope %.4f +- %.4f'%(a.x[6],cov(a)[6]),'cos i 2021.5 %.4f'%abs(a.x[5]),'radii %.4f %.4f'%tuple(a.x[:2]),flush=True);return a
if which=='bands':
    for b in 'gr':rep('only '+b,prep(z[z.b==b])[0])
    for f in(z.oid.value_counts().index[:2]):pass
    q=z.sort_values('t');rep('main eclipses only',prep(z[abs(((z.t-T0)/P)%1-.5)>.25])[0]);rep('second eclipses only',prep(z[abs(((z.t-T0)/P)%1-.5)<.25])[0])
    rep('without 2018',prep(z[z.s!=2018])[0]);rep('without 2025',prep(z[z.s!=2025])[0]);rep('starting from no turn',z,P0+[0.])
if which=='size':
    for q in(.137,.158):
        zfit.prior=lambda p,q=q:[(p[0]+p[1]-q)/.004,(p[0]/p[1]-1.22)/.15,(p[2]-.40)/.08,(p[3]-.42)/.06,(p[4]-.42)/.06];rep('radii sum forced near %.3f'%q,z)
    zfit.prior=lambda p:[(p[0]+p[1]-.1475)/.05,(p[0]/p[1]-1.)/.5,(p[2]-.40)/.3,(p[3]-.42)/.3,(p[4]-.42)/.3];rep('almost no size or light prior',z)
if which=='year':
    g=np.random.default_rng(int(sys.argv[2]));o=[]
    for _ in range(25):
        q=z.copy();u=np.sort(z.s.unique());m=dict(zip(u,g.permutation(u)));q['yr']=z.yr-z.s+z.s.map(m);a=least_squares(res,P0+[0.],args=(q,'slope'),x_scale=np.r_[.005,.005,.03,.03,.03,.005,.005],loss='soft_l1',f_scale=2.5,max_nfev=12,diff_step=1e-4);o.append(a.x[6]*np.sign(a.x[5]))
    print('shuffled years, slopes:',np.round(o,4).tolist())
