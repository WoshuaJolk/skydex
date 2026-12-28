"""Made-up data for a true weight, fitted like the real data (star 6108, giant 0.92 Suns). usage: sim.py weight parallax_offset_used_in_fit"""
from fit import *
def job(a):
    q,m,seed,C0,CF,S=a;D=dict(load('6108'));g=np.random.default_rng(seed);_,z,gm=resid(q,.922,m,D,C0,True);T=D['ta']-TR
    D['ya']=model(q,.922,m,D,C0)+np.c_[D['s'],D['c'],D['s']*T,D['c']*T]@z+g.normal(size=len(T))*D['ea'];D['yr']=star(q,.922,m,D['tr'])[2]+gm+g.normal(size=len(D['tr']))*D['er']
    o=[]
    for k in MM:
        b=1e9
        for x in(S[k],q):b=min(b,2*least_squares(resid,x,args=(.922,k,D,CF),x_scale=XS,diff_step=1e-5,max_nfev=60).cost)
        o.append(b)
    return o
MM=[1.2,1.4,1.55,1.77,2.,2.3,2.84,3.5]
if __name__=='__main__':
    m=float(sys.argv[1]);b=float(sys.argv[2]);C0=cfg('6108');CF=cfg('6108',b=b)
    with mp.Pool(4) as po:
        S0={r[1]:r[3] for r in prof(po,'6108',.922,C0,ms=[m,2.13])};R=prof(po,'6108',.922,CF,ms=MM);S={r[1]:r[3] for r in R};c=[r[2] for r in R];O=np.array(po.map(job,[(S0[m],m,i,C0,CF,S) for i in range(120)],chunksize=3))
    j=MM.index(m);d=O[:,j]-O.min(1);rl=c[j]-min(c);best=np.array(MM)[O.argmin(1)]
    print('true %.2f, fitted with offset %.4f: cost of the truth median %.1f, 95%% %.1f; real data %.1f; as large %d of 120; best weight median %.2f, 16-84%% %.2f to %.2f'%(m,b,np.median(d),np.percentile(d,95),rl,(d>=rl).sum(),*np.percentile(best,[50,16,84])))
