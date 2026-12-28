"""Global scan with the pair's masses held at 0.85 and 0.47 Msun: outer period, phase, third mass."""
from lm import *
def w(q,s,h):r=res(q,h).copy();r[:84]/=s;return r
def go(a):
    Po,ph,m3,dom,d=a;x=np.array([.85,.47,m3,5.6500,-.0055,d,-2.697,88.2,Po,.01,.01,ph*Po,87.9,dom,.80,.55,.2,.16,0.])
    try:
        for s,fr,n,h in((40,[3,6],8,.04),(15,[3,4,5,6,7,12,13],10,.04),(6,[3,4,5,6,7,8,11,12,13],10,.04),(4,[2,3,4,5,6,7,8,9,10,11,12,13],14,.04)):
            c,x,_=lm(lambda q:w(q,s,h),x,SC,fr,n)
    except Exception:return 1e9,x
    z=res(x,.04);return z@z,x
def fin(x):
    try:
        for s,fr,n in((4,[3,6],8),(2,range(2,18),15),(1,range(2,18),30)):c,x,_=lm(lambda q:w(q,s,.02),x,SC,list(fr),n)
    except Exception:return 1e9,x
    return c,x
if __name__=='__main__':
    import multiprocessing as mp
    t0=time.time();G=[(Po,ph,m3,dm,d) for Po in np.arange(66.6,68.8,.2) for ph in np.arange(0,1,.125) for m3 in(.33,) for dm in(2.8,-2.8) for d in(0.,)];G=[G[i] for i in np.random.default_rng(1).permutation(len(G))];R=[]
    with mp.Pool(10) as po:
        for r in po.imap_unordered(go,G):
            R.append(r)
            if time.time()-t0>60:print('cut',len(R),len(G),flush=True);break
        R.sort(key=lambda r:r[0])
        for r in R[:12]:print(round(r[0]),r[1][[2,4,5,7,8,11,12,13]].round(3).tolist())
        np.savetxt('glob0.txt',np.array([np.r_[r[0],r[1]] for r in R]));C=[];print(round(time.time()-t0),flush=True)
        for c in po.imap_unordered(fin,[r[1] for r in R[:10]]):
            C.append(c);print('fin',round(c[0],1),round(time.time()-t0),flush=True)
            if time.time()-t0>95:break
        po.terminate()
    C.sort(key=lambda r:r[0])
    for r in C[:6]:print('C',round(r[0],1),r[1].round(4).tolist())
    np.savetxt('glob.txt',np.array([np.r_[r[0],r[1]] for r in C]));print(round(time.time()-t0))
