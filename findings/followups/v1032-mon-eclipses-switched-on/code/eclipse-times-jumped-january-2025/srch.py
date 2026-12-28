import multiprocessing as mp,sys
from tri import *
import tri
def go(seed):
    g=np.random.default_rng(seed);tri.sim.__defaults__=(1440.,4400.,.08);t0=time.time()
    try:
        P2=[369.,184.5,123.,738.,246.][seed%5]*g.normal(1,.01) if seed%2 else np.exp(g.uniform(np.log(50),np.log(2500)))
        c=[start(g,P2*g.normal(1,.01),3676+g.normal()*6,g.choice([-1,1])) for _ in range(40)];s=[np.sum(np.arctan(res(p,20,False)**2/30)) for p in c]
        out=None
        for j in np.argsort(s)[:2]:
            p=c[j]
            for soft,n in((20,8),(5,10),(1.5,14)):
                q=least_squares(res,p,args=(soft,False),bounds=(lo,hi),x_scale=SC,loss='soft_l1',max_nfev=n,diff_step=1e-7);p=q.x
            v=np.sum(res(p,1,False)**2)
            if out is None or v<out[0]:out=(v,p,seed)
            if v>40000:continue
        q=least_squares(res,out[1],args=(1,False),bounds=(lo,hi),x_scale='jac',loss='soft_l1',f_scale=3,max_nfev=25 if out[0]<20000 else 3,diff_step=1e-7);return np.sum(res(q.x,1,False)**2),q.x,seed
    except Exception as ex:return 1e9,np.zeros(13),repr(ex)
if __name__=='__main__':
    s0,n=int(sys.argv[1]),int(sys.argv[2]);R=[];tend=time.time()+float(sys.argv[3])
    with mp.Pool(10) as P_:
        for r in P_.imap_unordered(go,range(s0,s0+n)):
            R.append(r);R.sort(key=lambda a:a[0]);pickle.dump(R,open(f's_{s0}.pkl','wb'));print(len(R),round(r[0]),r[2],r[1].round(3)[[7,6,8,9]],'best',round(R[0][0]),flush=True)
            if time.time()>tend:P_.terminate();break
