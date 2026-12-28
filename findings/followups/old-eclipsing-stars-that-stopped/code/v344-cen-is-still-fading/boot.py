"""TESS: errors from resampling whole orbits; share of each half sector"""
from trend import *
from load import data
T=data();P,t0=1.891924,2458601.4606;rng=np.random.default_rng(3)
for k in('TESS 11','TESS 64','TESS 100'):
    t,y,_=T[k];g=(t>np.median(t)).astype(int)
    best=min(np.linspace(-.02,.02,41),key=lambda d:fit(t,y,P,t0+d,groups=g,clip=50)['chi']);tt=t0+best
    c=np.round((t-tt)/P).astype(int);u=np.unique(c);r=fit(t,y,P,tt,groups=g);B=[]
    for _ in range(200):
        i=np.concatenate([np.flatnonzero(c==q) for q in rng.choice(u,len(u))]);z=fit(t[i],y[i],P,tt,groups=g[i]);B.append((z['D'],z['ell'],z['D']/z['ell'],z['D2']))
    B=np.array(B);print('%s own time %+.4f d, orbits %d: main %.4f +- %.4f, wave %.4f +- %.4f, main/wave %.2f +- %.2f, second %.4f +- %.4f'%(k,best,len(u),r['D'],B[:,0].std(),r['ell'],B[:,1].std(),r['D']/r['ell'],B[:,2].std(),r['D2'],B[:,3].std()))
    per=[]
    for q in u:
        j=(c==q)
        a=j&(abs(((t-tt)/P+.5)%1-.5)<.012);b=j&(abs(abs(((t-tt)/P+.5)%1-.5)-.09)<.02)
        if a.sum()>0 and b.sum()>1:per.append(round(float(np.mean(y[a])-np.mean(y[b])),3))
    print('   each eclipse, middle minus shoulder:',per,'mean %.4f +- %.4f'%(np.mean(per),np.std(per)/len(per)**.5))
