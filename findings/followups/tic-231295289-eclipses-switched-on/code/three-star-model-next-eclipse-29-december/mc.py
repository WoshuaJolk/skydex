import sys,pickle,emcee,os,multiprocessing as mp
from fin import *
var,sg,steps=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);f=f'mc_{var}_{"p" if sg>0 else "m"}.npz'
def lp(p):
    if (p<lo).any() or (p>hi).any():return -np.inf
    return -.5*np.sum(vec(p,var)**2)/1.3          # errors widened by the scatter of the best fit
if __name__=='__main__':
    O=[o for o in pickle.load(open('fin.pkl','rb')) if o[1]==var and np.sign(o[2][13])==sg];p,J=O[0][2],O[0][3]
    g=np.random.default_rng(1);nw=48
    if os.path.exists(f):x0=np.load(f)['x'][-1]
    else:
        U,s,Vt=np.linalg.svd(J/SC**-1*1,full_matrices=False) if 0 else np.linalg.svd(J*SC,full_matrices=False)
        x0=p+(g.normal(size=(nw,19))*np.minimum(1.1/s,3)@Vt)*SC*.7;x0=np.clip(x0,lo+1e-6,hi-1e-6)
    T=time.time()
    with mp.Pool(5) as P_:
        S=emcee.EnsembleSampler(nw,19,lp,pool=P_,moves=[(emcee.moves.DEMove(),.8),(emcee.moves.DESnookerMove(),.2)])
        X=[];Lp=[]
        for st in S.sample(x0,iterations=steps):
            X.append(st.coords.copy());Lp.append(st.log_prob.copy())
            if time.time()-T>75:break
    X,Lp=np.array(X),np.array(Lp)
    if os.path.exists(f):z=np.load(f);X=np.concatenate([z['x'],X]);Lp=np.concatenate([z['l'],Lp])
    np.savez(f,x=X,l=Lp);print(f,X.shape,'accepted',S.acceptance_fraction.mean().round(2),'median -2lnL by quarter',[round(-2*np.median(a),1) for a in np.array_split(Lp,4)])
