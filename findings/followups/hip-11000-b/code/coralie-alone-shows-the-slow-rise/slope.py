# speeds only: slope and bend, with the CORALIE zero points free (entry) or tied to quiet stars
import sys,numpy as np,pandas as pd; sys.path.insert(0,'e')
from scipy.optimize import minimize
Z=np.array([0.,47.5,47.3]); SZ=6.5     # usual jumps; 6.5 per period = 9 between two periods
R=pd.read_csv('e/radial_velocities.csv'); C=pd.read_csv('e/coralie.csv'); R=R.merge(C[['did','v']],on='did',how='left'); I=['HARPS_pre','HIRES_post','COR98','COR07','COR14']
def table(R=R):
    y=np.where(R.did.notna(),1000*R.v-26330,R.rv_ms).astype(float); return R.epoch_yr.to_numpy(),y,R.err_ms.to_numpy(),R.inst.to_numpy(),R.s_index.to_numpy()
def design(ins,tied,sz=SZ):
    # columns: HARPS, HIRES, then 3 CORALIE offsets; ties are three extra rows round a common level c (extra column)
    X=np.column_stack([ins==k for k in I]).astype(float); return X
def fit(T,deg=1,tied=False,act=False,sz=SZ,jit=None,x=None):
    t,y,e,ins,s=T; tt=(t-2012)/10; X=design(ins,tied); cols=[X]+[tt[:,None]**k for k in range(1,deg+1)]
    if act: a=np.where(np.isfinite(s),s-np.nanmean(s),0); cols.append(a[:,None])
    A=np.column_stack(cols); used=[i for i in range(5) if X[:,i].any()]; keep=used+list(range(5,A.shape[1])); A=A[:,keep]; n=A.shape[1]
    B=np.zeros((0,n+1)); b=np.zeros(0)
    if tied:
        for k in range(3):
            if 2+k in used: r=np.zeros(n+1); r[used.index(2+k)]=1/sz; r[-1]=-1/sz; B=np.vstack([B,r]); b=np.r_[b,Z[k]/sz]
    def go(p,full=False):
        s2=e**2+np.exp(2*np.where(np.char.startswith(ins.astype(str),'COR'),p[0],p[-1])); w=1/np.sqrt(s2); AA=np.vstack([np.column_stack([A,np.zeros(len(A))])*w[:,None],B]); bb=np.r_[y*w,b]
        if not tied: AA=AA[:,:-1]
        q=np.linalg.lstsq(AA,bb,rcond=None)[0]; r=bb-AA@q; L=.5*((r*r).sum()+np.log(2*np.pi*s2).sum()); return (L,q,np.linalg.pinv(AA.T@AA),len(used)) if full else L
    m=min((minimize(go,p0,method='Nelder-Mead') for p0 in([2.,2.],[2.3,1.])),key=lambda r:r.fun); return (*go(m.x,True),np.exp(m.x))
def show(tag,T,**k):
    L,q,c,n,j=fit(T,**k); d=k.get('deg',1); o='slope %.2f +- %.2f m/s/yr'%(q[n]/10,c[n,n]**.5/10)
    if d>1: o+='  bend %.2f +- %.2f m/s/yr per 10 yr'%(2*q[n+1]/10,2*c[n+1,n+1]**.5/10)
    if k.get('act'): i=n+d; o+='  S term %.0f +- %.0f'%(q[i],c[i,i]**.5)
    print('%-44s lnL %.2f %s  extra noise CORALIE %.1f others %.1f'%(tag,-L,o,*j)); return -L
if __name__=='__main__':
    T=table(); cor=R.did.notna(); cT=table(R[cor]); hT=table(R[~cor]); hi=table(R[R.inst=='HIRES_post'])
    show('all, free zero points',T); show('all, tied',T,tied=True); show('all, free, bend',T,deg=2); show('all, tied, bend',T,deg=2,tied=True); show('all, tied, bend + activity',T,deg=2,tied=True,act=True); show('all, tied + activity',T,tied=True,act=True); show('all, free + activity',T,act=True)
    show('CORALIE only, free',cT); show('CORALIE only, tied',cT,tied=True); show('CORALIE only, tied, bend',cT,deg=2,tied=True); show('HIRES only',hi); show('HIRES only + activity',hi,act=True)
    for sz in(4.5,9,13): show('all, tied, spread %.0f'%(sz*2**.5),T,tied=True,sz=sz)
    print('no change: free %.2f tied %.2f'%(-fit(T,0)[0],-fit(T,0,True)[0]))
