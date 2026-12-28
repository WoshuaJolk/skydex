"""Same period search for the comparison stars; which average periods fit plates and today's edges; forecast"""
import pandas as pd,numpy as np,glob,json
from multiprocessing import Pool
from astropy.time import Time
iso=lambda t:Time(t,format='mjd').iso[:10];J=json.load(open('times.json'));D=J['D'];me=int(pd.read_csv('cat2.csv').iloc[0].ref_number);SER=['a','b','mf','i','bi','ay','ax'];U=pd.read_csv('nights_plates.csv')
def best(t,low,PP=np.arange(1600,2200,4),st=16):
    p0=low.mean();L=lambda n,k,p:k*np.log(np.clip(p,1e-3,.999))+(n-k)*np.log(np.clip(1-p,1e-3,.999));b=(0,)
    for P in PP:
        m=59400+np.arange(0,P,st);k=abs((t[None]-m[:,None]+P/2)%P-P/2)<D/2-12;n=k.sum(1);q=(k&low).sum(1);N=len(t);Q=low.sum();a=q/np.maximum(n,1);c=(Q-q)/np.maximum(N-n,1);G=np.where((n>=5)&(a>c),L(n,q,a)+L(N-n,Q-q,c)-L(N,Q,p0),0);i=G.argmax()
        if G[i]>b[0]:b=(G[i],P,q[i],n[i])
    return b
def star(f):
    y=pd.read_csv(f,low_memory=False);
    if int(f[3:-4])==me or 'magcal_magdep' not in y:return None
    y=y[y.magcal_magdep.notna()&y.series.isin(SER)];md=y.magcal_magdep.median()
    if len(y)<60 or not 15.5<md<16.3:return None
    g=y.groupby((y.date_jd-2400000.5).round()).magcal_magdep.median().reindex(U.t.round().values);low=(g.isna()|(g>md+.7)).values;return best(U.t.values,low)+(int(low.sum()),)
if __name__=='__main__':
    x=best(U.t.values,U.low.values.astype(bool));print('our star: gain %.1f at %d d, %d of %d nights inside low, low nights in all %d of %d'%(*x,U.low.sum(),len(U)))
    with Pool(8) as p:R=[r for r in p.map(star,sorted(glob.glob('dl/*.csv'))) if r]
    G=np.array([r[0] for r in R]);print('%d comparison stars: middle %.1f, highest five'%(len(R),np.median(G)),np.sort(G)[-5:].round(1));print('low nights per comparison star: middle %d'%np.median([r[-1] for r in R]))
    rng=np.random.default_rng(1);g=[best(U.t.values,rng.permutation(U.low.values.astype(bool)),np.arange(1600,2200,8),24)[0] for _ in range(500)];print('low nights shuffled among all nights, 500 times: middle %.1f, highest %.1f'%(np.median(g),max(g)))
    e=lambda y:U[(U.t>y)];print('START 1928 between %s and %s'%(iso(U.t[(U.t<25450)&~U.low.astype(bool)].max()),iso(U.t[(U.t>25450)&U.low.astype(bool)].min())))
    s1,s2=U.t[(U.t<25430)&~U.low.astype(bool)].max(),25465.;e1,e2=29408,29463
    for n,t,a,b,k in(('start 2021',J['a'],s1,s2,18),('start 2026',J['b'],s1,s2,19),('end 2016',J['c'],e1,e2,15)):print('  %s: average period %.1f to %.1f d over %d turns'%(n,(t-b)/k,(t-a)/k,k))
    for P in(1880,1881.5):print('  average period %.1f: end of this eclipse, counted from the end of 2016:'%P,iso(J['c']+2*P))
    print('  counted from the start in 2026 with a length of %.0f d:'%D,iso(J['b']+D))
    ok=[(P,best(U.t.values,U.low.values.astype(bool),[P],5)) for P in range(1000,3001,4)];q=[(P,round(float(b[0]),1),int(b[2]),int(b[3])) for P,b in ok if b[0]>x[0]-3];print('plates alone, periods 1000 to 3000 d within 3 of the best gain:',q)
