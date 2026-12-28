"""Sample the uncertainties. mode N: TESS+Gaia only; mode Y: ASAS-SN visits added"""
import emcee,os,multiprocessing as mp
from held import *
mode=sys.argv[1] if len(sys.argv)>1 else 'N';f=f'mc_{mode}.npz'
v=pd.read_csv('visits.csv');v=v[(v.n>=2)&(v.t>1300)&(v.r.abs()<.3)];vt=v.t.values;vr=100*v.r.values;vs_=np.hypot(1.35,100*v.e.values/np.sqrt(v.n.values));rb=lambda x:25*np.arctan(x*x/25);R0=rb(vr/vs_)
def gain(p):
    m=light(p,vt);k=m>0;return float(np.sum(R0[k]-rb((vr[k]+m[k])/vs_[k])))
def lp(p):
    if (p<lo).any() or (p>hi).any():return -np.inf
    r=res(p)
    if r[0]==1e4:return -np.inf
    return -.5*np.sum(r**2)+(.5*gain(p) if mode=='Y' else 0)
def spread(a):
    p=a[1];J=np.array([(res(p+d)-res(p-d))/2 for d in np.diag(SC*1e-3)]).T/1e-3;U,s,Vt=np.linalg.svd(J,full_matrices=False);return np.minimum(1/s,3),Vt
if __name__=='__main__':
    g=np.random.default_rng(5);nw=60
    if os.path.exists(f):x0=np.load(f)['x'][-1]
    else:
        u=uniq(76);x0=[]
        S=[spread(a) for a in u];print(len(u),'modes')
        while len(x0)<nw:
            j=len(x0)%len(u);q=u[j][1]+((g.normal(size=19)*S[j][0]*.7)@S[j][1])*SC
            if np.isfinite(lp(q)) and -2*lp(q)<160:x0.append(q)
        x0=np.array(x0)
    T=time.time();X=[];Lp=[]
    with mp.Pool(5) as P_:
        E_=emcee.EnsembleSampler(nw,19,lp,pool=P_,moves=[(emcee.moves.DEMove(),.5),(emcee.moves.DESnookerMove(),.2),(emcee.moves.StretchMove(),.3)])
        for st in E_.sample(x0,iterations=100000):
            X.append(st.coords.copy());Lp.append(st.log_prob.copy())
            if time.time()-T>float(sys.argv[2]):break
    X,Lp=np.array(X),np.array(Lp)
    if os.path.exists(f):z=np.load(f);X=np.concatenate([z['x'],X]);Lp=np.concatenate([z['l'],Lp])
    np.savez(f,x=X,l=Lp);print(f,X.shape,'acc %.2f'%E_.acceptance_fraction.mean(),'-2lnL quarters',[round(float(-2*np.median(a)),1) for a in np.array_split(Lp,4)],'im?',[round(float(np.median(a)),3) for a in np.array_split(X[:,:,13],4)])
