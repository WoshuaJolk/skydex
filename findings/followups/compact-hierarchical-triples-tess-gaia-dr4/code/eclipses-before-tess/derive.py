"""Numbers from the refit. usage: derive.py nburn(saved steps)"""
import sys;from model import *;from concurrent.futures import ThreadPoolExecutor
nb=int(sys.argv[1]);z_=np.load(H+'/chain_PRO.npz');c=z_['c'][nb:];l=z_['l'][nb:];n=list(S['PRO_gt90']['fitted_params'])
import emcee
tau=emcee.autocorr.integrated_time(c,quiet=True,tol=0)*5;print('chain',c.shape,'autocorrelation steps max %.0f'%tau.max(),'first/second half median logp',np.median(l[:len(l)//2]),np.median(l[len(l)//2:]))
C=c.reshape(-1,24);q=lambda x:np.percentile(x,[50,16,84])
for k,a in enumerate(n):
    v=S['PRO_gt90']['fitted_params'][a];print('%-12s entry %.4f +- %.4f   with ASAS %.4f +- %.4f'%(a,v['med'],(v['lo']+v['hi'])/2,np.median(C[:,k]),C[:,k].std()))
R=np.random.default_rng(2);D_=C[R.choice(len(C),48,False)]
T=lib.sample_eclipse_timeline_v2;T.restype=None;T.argtypes=[dp]+[ctypes.c_double]*5+[ctypes.c_int,dp]
def tl(th,t0=-20000.,dt=30.,N=3000,h=.11):          # nodal drift does not need the fine step
    o=np.zeros((N,11));th=D(th);T(p(th),TR,TG,h,t0,dt,N,p(o));return o
with ThreadPoolExecutor(3) as ex:O=list(ex.map(tl,D_))
yr=lambda x:2000+(x+TR-2451544.5)/365.25
def ep(o):                                            # seasons; short gaps (wobbles at the edge) are joined
    y=yr(o[:,0]);k=np.flatnonzero((o[:,8]>.001)|(o[:,9]>.001));g=np.split(k,np.flatnonzero(np.diff(y[k])>10)+1)
    j=[i for i,x in enumerate(g) if y[x[0]]<2010<y[x[-1]]][0];return y[g[j][0]],y[g[j][-1]],y[g[j+1][0]] if j+1<len(g) else np.nan
E=np.array([ep(o) for o in O]);print('turn-on, turn-off, next turn-on (yr)',[np.round(np.nanpercentile(E[:,k],[50,2.5,16,84,97.5]),1).tolist() for k in range(3)])
im=np.array([np.interp(TG-TR,o[:,0],o[:,6]) for o in O]);print('mutual tilt',np.round(q(im),2))
for y in (1990,2001,2005,2010,2015,2018):
    a=np.array([[np.interp(y,yr(o[:,0]),o[:,k]) for k in(3,8,9)] for o in O]);print(y,'inclination, G depth 1, 2:',np.round(np.median(a,0),3))
pk=np.array([yr(o[:,0])[np.argmin(abs(o[(o[:,0]>-14000)&(o[:,0]<0)][:,3]-90))+np.flatnonzero(o[:,0]>-14000)[0]] for o in O]);print('edge-on (90 deg) in',np.round(q(pk),1))
o1,o2=tl(D_[0]),tl(D_[0],h=.055);print('step size check: inclination differs by at most %.3f deg over 1964-2200'%abs(o1[:,3]-o2[:,3]).max())
print('largest log-probability: with ASAS, prograde %.1f, retrograde %.1f'%(np.load(H+'/chain_PRO.npz')['l'].max(),np.load(H+'/chain_RET.npz')['l'].max()))
