"""Second star: drop outlying passes one at a time (worst first, while beyond 3.5 sigma) and refit."""
from small import *
k='small';z=.0607;d=load(k,True);t0=d['t'].copy();st=[[1450/365.25,e,f*3.97] for e in(.2,.45,.7) for f in np.arange(0,1,.125)]
def tune(d,q):
    ja=0.
    while lin(q,d,ja)[0]>len(d['y'])-12:ja+=.01
    return ja
if __name__=='__main__':
    c,q=fit(d,.6,st);nd=0
    print('median formal error of a pass %.3f mas'%np.median(d['s']))
    while True:
        ja=tune(d,q);c,q=fit(d,ja,[q]);ja=tune(d,q);r=lin(q,d,ja)[2];j=abs(r).argmax()
        if nd in(0,1,2,3,5,8,12) or abs(r[j])<3.5:
            _,p,_=lin(q,d,ja);a0,_=size(p);f=(a0/(p[4]+z))**3/q[0]**2;print('dropped %d noise %.3f worst %.1f sigma | P %.0f e %.2f size %.2f parallax %.3f companion %.2f (star .49), %.2f (star .615)'%(nd,ja,r[j],q[0]*365.25,q[1],a0,p[4],m2(f,.49),m2(f,.615)))
        if abs(r[j])<3.5:break
        print('dropped pass number',int(np.where(t0==d['t'][j])[0][0]));d={x:np.delete(v,j) for x,v in d.items()};nd+=1
    c,q=fit(d,ja,[q]+st);n=len(d['y']);S0=[]
    def bt(s):
        g=np.random.default_rng(s);i=g.integers(0,n,n);e={x:v[i] for x,v in d.items()};c,x=fit(e,ja,[q,[q[0]*1.08,q[1],q[2]],[q[0]*.93,q[1],q[2]]],40);_,p,_=lin(x,e,ja);a0,_=size(p);f=(a0/(p[4]+z))**3/x[0]**2;return m2(f,.49),m2(f,.615),p[4],f
    B=np.array([bt(s) for s in range(150)]);print('redrawn passes: parallax %.3f +- %.3f'%(B[:,2].mean(),B[:,2].std()))
    for j,l in((0,.49),(1,.615)):print('  star %.3f: companion %.2f (68%% %.2f to %.2f, 95%% %.2f to %.2f), below 1.38 in %.0f%%'%((l,)+tuple(np.percentile(B[:,j],[50,16,84,2.5,97.5]))+(100*np.mean(B[:,j]<1.38),)))
    # joint with Gaia parallax as listed
    a0=2.8592;P=1455.63/365.25
    for w,l in((1.3164,'no correction'),(1.3164+z,'table correction'),(1.3164+.055,'measured correction')):print('Gaia orbit table, %s: companion %.2f (star .49), %.2f (star .615)'%(l,m2((a0/w)**3/P**2,.49),m2((a0/w)**3/P**2,.615)))
    print('two, three, four normal stars at most .16 mass function; share of redrawn fits below: %.1f%%'%(100*np.mean(B[:,3]<.16)))
