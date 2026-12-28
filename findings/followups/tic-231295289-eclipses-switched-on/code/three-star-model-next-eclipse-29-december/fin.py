"""Joint fit with the ASAS-SN visits; variants: A = all of Gaia's wide orbit, B = only its period, tilt and size, C = none of it"""
import sys,pickle,glob,time
import fit
from fit import *
from held import light
v=pd.read_csv('visits.csv');AT=np.array([4284.476,4284.7268,4352.6889,4369.556,4369.6928]);AR=np.array([100*v.r[np.argmin(abs(v.t-t))] for t in AT]);AE=np.array([4.,4.,2.5,6.,6.])
USE=dict(A=[1,1,1,1,1,1],B=[1,0,1,0,0,1],C=[0]*6)
def vec(p,var):
    r=parts(p)
    if r is None:return np.full(NR+5,1e4)
    r['wide']=r['wide']*np.array(USE[var]);r['asas']=(light(p,AT)+AR)/AE;o=np.concatenate(list(r.values()));return o if np.isfinite(o).all() else np.full(NR+5,1e4)
def job(a):
    var,p,seed=a;g=np.random.default_rng(seed);p=np.clip(p+SC*g.normal(size=19)*(.3 if seed%3 else 0),lo+1e-6,hi-1e-6)
    for l,n in(('soft_l1',30),('linear',70)):
        q=least_squares(vec,p,args=(var,),bounds=(lo,hi),x_scale='jac',loss=l,max_nfev=n,diff_step=1e-6);p=q.x
    return 2*q.cost,var,p,q.jac
if __name__=='__main__':
    import multiprocessing as mp
    R=sorted(sum([pickle.load(open(f,'rb')) for f in glob.glob('fit_*.pkl')],[]),key=lambda a:a[0]);u=[]
    for a in R:
        if a[0]<200 and light(a[1],AT)[2]>25 and all(abs(a[0]-b[0])>1 for b in u):u.append(a)
    print(len(u));J=[(var,a[1],s) for var in 'ABC' for a in u[:4] for s in(0,1)]
    with mp.Pool(10) as P_:O=P_.map(job,J,chunksize=1)
    O.sort(key=lambda a:(a[1],a[0]));pickle.dump(O,open('fin.pkl','wb'))
    for c,var,p,_ in O:
        r=parts(p);q,_,_=sim(p);k=(abs(q[:,0]-4403.8)<1)&(q[:,3]==1)
        print(var,round(c,1),{a:round(float((b**2).sum()),1) for a,b in r.items()},'asas',light(p,AT).round(1),'next',q[k,0].round(4));print('    ',{a:round(float(b),3) for a,b in zip(N,p)})
