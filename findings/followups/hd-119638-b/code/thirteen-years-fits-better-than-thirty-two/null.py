# fake data made from a long orbit plus noise: how often does a 12-14 yr orbit win by as much as in the real data? run: null.py clean TRUTH_P N
import sys,json,numpy as np, like as K
from multiprocessing import Pool
T=float(sys.argv[2]); N=int(sys.argv[3]); O={(r[0],r[1]):r for r in json.load(open('like_%s.json'%K.MODE))}; q0,j0=np.array(O[T,.95][3]),O[T,.95][4]
w0,h0,rv0=K.w.copy(),K.hy.copy(),K.rv.copy()
def stat():
    b={}
    for nm,PP in(('short',(12.5,13.5)),('long',(32,60,100))):
        for P in PP:
            for k in sorted(O,key=lambda k:abs(np.log(k[0]/P)))[:4]:
                try: r=K.go(list(O[k][3]),dict(O[k][4]),P,.95)
                except Exception: continue
                b[nm]=min(b.get(nm,1e9),r[0])
    return b['long']-b['short']
def one(s):
    if s>=0:
        g=np.random.default_rng(s); a,b=K.raw(q0); K.w=w0-a[:-2]+g.normal(0,np.hypot(K.we,j0['G'])); K.hy=h0-a[-2:]+g.normal(0,K.he); K.rv=rv0-b+g.normal(0,np.hypot(K.re_,[j0[i] for i in K.ins]))
    return float(stat())
if __name__=='__main__':
    with Pool(3) as p: o=p.map(one,range(-1,N),chunksize=1)
    d=np.array(o[1:]); print(K.MODE,'truth %g yr:'%T,'real data: 12.5/13.5 yr beats 32-100 yr by %.1f;'%o[0],'%d fakes: median %.1f, 5%%-95%% %.1f to %.1f, largest %.1f, as large as real: %d'%(N,np.median(d),*np.percentile(d,[5,95]),d.max(),(d>=o[0]).sum())); json.dump(o,open('null_%s_%g.json'%(K.MODE,T),'w'))
