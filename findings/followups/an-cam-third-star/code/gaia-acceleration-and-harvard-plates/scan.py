from an import *;import multiprocessing as mp
from lm import lm
def start(g):
    Po=np.exp(g.uniform(np.log(3000),np.log(11000)));eo=g.uniform(0,.6);w=g.uniform(0,2*np.pi)
    return np.array([20.9985,.4518,.1208,.0147,g.uniform(.3,1.),Po,eo*np.cos(w),eo*np.sin(w),g.uniform(-.5,.5)*Po,np.degrees(np.arccos(g.uniform(-1,1))),g.uniform(0,360),g.uniform(-180,180)])
def go(a):
    sd,wg,cut=a;g=np.random.default_rng(sd)
    B=[];
    for _ in range(12):
        x=start(g);
        try:c,x,_=lm(lambda q:res(q,.15,wg,cut,20.),x,SC,[0,1,2,3],4);B.append((c,x))
        except Exception:pass
    if not B:return 1e9,start(g),sd
    c,x=min(B,key=lambda r:r[0])
    try:
        for s,h,n in((20,.15,12),(4,.1,15),(1,.1,25)):c,x,_=lm(lambda q:res(q,h,wg,cut,s),x,SC,range(12),n)
    except Exception:return 1e9,x,sd
    return c,x,sd
if __name__=='__main__':
    t0=time.time();wg=float(sys.argv[1]);cut=int(sys.argv[2]);o=int(sys.argv[3]);R=[];print('one',end=' ');res(start(np.random.default_rng(1)));t=time.time();res(start(np.random.default_rng(1)));print(time.time()-t)
    with mp.Pool(5) as po:
        for r in po.imap_unordered(go,[(s,wg,cut) for s in range(o,o+400)]):
            R.append(r)
            if time.time()-t0>85:po.terminate();break
    R.sort(key=lambda r:r[0]);print(len(R),[round(r[0],1) for r in R[:15]])
    for r in R[:7]:print(round(r[0],1),dict(zip(N,r[1].round(4).tolist())),mod(r[1],.1)[1].round(3))
    np.savetxt(f'scan_{sys.argv[1]}_{cut}_{o}.txt',np.array([np.r_[r[0],r[1]] for r in R]))
